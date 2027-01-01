"""Narration for one topic: script.json -> build/<topic>/narration.wav + timing.json.

    .venv/bin/python scripts/voice.py fundamentals/what-counts-as-ai [--voice Serena] [--lines four,which]

Each line is synthesised alone and cached by its text, voice and direction, so editing one line costs one line.
Every take is transcribed and compared with the script: a take that drops or changes words is retried with a
new seed. The same transcription gives the word times the scenes are animated to.
"""
import argparse, hashlib, json, pathlib, re, subprocess, sys
from difflib import SequenceMatcher
import numpy as np
import soundfile as sf

ROOT = pathlib.Path(__file__).resolve().parents[1]
RATE = 24000
LEAD = 0.6  # silence before the first word
DIRECTION = ("A warm, curious documentary narrator explaining an idea to one friend. Unhurried, conversational, "
             "with natural pauses between sentences. Never a sales voice.")
MATCH = 0.93
FAST = 180  # words a minute above which a take is rushed and recorded again
PACE = (122, 160)  # the range every line is brought towards, by at most the limits in TEMPO
TEMPO = (0.84, 1.12)
TAKES = 4


def words(text):
    return re.findall(r"[a-z0-9']+", text.lower().replace("’", "'"))


def similarity(script, heard):
    # Whisper may write "50" for "fifty" or split a compound; compare letters so those cost little.
    return SequenceMatcher(None, "".join(words(script)), "".join(words(heard)), autojunk=False).ratio()


def trim(audio):
    """Cut silence from both ends, keeping 40 ms so consonants are not clipped."""
    loud = np.flatnonzero(np.abs(audio) > 0.008)
    if not len(loud):
        raise RuntimeError("silent take")
    keep = int(0.04 * RATE)
    return audio[max(0, loud[0] - keep):loud[-1] + keep * 3]


def pace(text, audio):
    return len(text.split()) / (len(audio) / RATE) * 60


def retime(audio, factor):
    """Change speed without changing pitch."""
    done = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(RATE), "-ac", "1", "-i", "-", "-af", f"atempo={factor:.4f}",
                           "-f", "f32le", "-"], input=audio.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(done.stdout, np.float32)


class Voice:
    def __init__(self):
        self.tts = self.asr = None

    def speak(self, text, speaker, direction, seed):
        import torch
        if self.tts is None:
            from qwen_tts import Qwen3TTSModel
            gpu = torch.cuda.is_available()
            self.tts = Qwen3TTSModel.from_pretrained(str(ROOT / ".models/qwen-tts"), device_map="cuda:0" if gpu else "cpu",
                                                     dtype=torch.bfloat16 if gpu else torch.float32)
        torch.manual_seed(seed)
        wavs, rate = self.tts.generate_custom_voice(text=text, language="English", speaker=speaker, instruct=direction)
        assert rate == RATE, rate
        return trim(np.asarray(wavs[0], dtype=np.float32))

    def hear(self, path):
        if self.asr is None:
            from faster_whisper import WhisperModel
            self.asr = WhisperModel(str(ROOT / ".models/whisper"), device="cpu", compute_type="int8")
        segments, _ = self.asr.transcribe(str(path), language="en", word_timestamps=True, beam_size=5)
        return [{"w": w.word.strip(), "t": round(w.start, 3), "e": round(w.end, 3)} for s in segments for w in s.words]


def align(script, heard):
    """Give every script word a time, using the words Whisper agrees on and spacing the rest between them."""
    want = script.split()
    a, b = ["".join(words(w)) for w in want], ["".join(words(h["w"])) for h in heard]
    times = [None] * len(want)
    for block in SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for i in range(block.size):
            times[block.a + i] = heard[block.b + i]["t"]
    known = [(-1, 0.0)] + [(i, t) for i, t in enumerate(times) if t is not None] + [(len(want), heard[-1]["e"])]
    for (i, t), (j, u) in zip(known, known[1:]):
        for k in range(i + 1, j):
            times[k] = t + (u - t) * (k - i) / (j - i)
    return [{"w": w, "t": round(t, 3)} for w, t in zip(want, times)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("topic")
    ap.add_argument("--voice", help="override the script's voice; output goes to build/<topic>@<voice>")
    ap.add_argument("--draft", action="store_true", help="no speech: estimated word times and silence, to build/<topic>@draft")
    ap.add_argument("--lines", help="comma-separated line ids, for a short sample")
    args = ap.parse_args()
    script = json.loads((ROOT / "topics" / args.topic / "script.json").read_text("utf8"))
    speaker = args.voice or script["voice"]
    lines = script["lines"]
    if args.lines:
        lines = [l for l in lines if l["id"] in args.lines.split(",")]
    suffix = "@draft" if args.draft else f"@{args.voice}" if args.voice else ""
    out = ROOT / "build" / (args.topic + suffix)
    cache = ROOT / "build" / ".voice"
    out.mkdir(parents=True, exist_ok=True)
    cache.mkdir(parents=True, exist_ok=True)

    voice, t, parts, timing, bad = Voice(), LEAD, [np.zeros(int(LEAD * RATE), np.float32)], [], []
    for line in lines:
        said, direction = line.get("say", line["text"]), line.get("direction", DIRECTION)
        if args.draft:
            want = said.split()
            length = len(want) / 130 * 60
            timing.append({"id": line["id"], "scene": line["scene"], "text": line["text"], "start": round(t, 3), "end": round(t + length, 3),
                           "words": [{"w": w, "t": round(t + i * length / len(want), 3)} for i, w in enumerate(want)]})
            parts.append(np.full(int((length + line.get("pause", 0.5)) * RATE), 0.03, np.float32))
            t += length + line.get("pause", 0.5)
            continue
        key = hashlib.sha256(json.dumps([said, speaker, direction]).encode()).hexdigest()[:16]
        wav, meta = cache / f"{key}.wav", cache / f"{key}.json"
        kept = json.loads(meta.read_text()) if meta.exists() else None
        if kept is None or (kept.get("takes", 1) < TAKES and pace(said, sf.read(wav)[0]) > FAST):
            best = None  # (rushed, -similarity) orders takes: an accurate unhurried one wins
            for seed in range(1, TAKES + 1):
                slow = " Speak slowly and deliberately, leaving a clear pause after every sentence." if seed > 1 else ""
                audio = voice.speak(said, speaker, direction + slow, seed)
                take = cache / f"{key}.take.wav"
                sf.write(take, audio, RATE)
                heard = voice.hear(take)
                take.unlink()
                if not heard:
                    continue
                score = similarity(said, " ".join(h["w"] for h in heard))
                rank = (score < MATCH, max(0, pace(said, audio) - FAST), -score)
                if best is None or rank < best[0]:
                    best = (rank, score, audio, heard)
                if best[0][0] is False and best[0][1] == 0:
                    break
            if best is None:
                sys.exit(f"{line['id']}: no usable take")
            sf.write(wav, best[2], RATE)
            meta.write_text(json.dumps({"score": round(best[1], 3), "takes": TAKES, "words": align(said, best[3])}))
        info, (audio, _) = json.loads(meta.read_text()), sf.read(wav, dtype="float32")
        spoken = pace(said, audio)
        tempo = float(np.clip(np.clip(spoken, *PACE) / spoken, *TEMPO))
        if abs(tempo - 1) > 0.01:
            audio = retime(audio, tempo)
        length = len(audio) / RATE
        timing.append({"id": line["id"], "scene": line["scene"], "text": line["text"], "start": round(t, 3), "end": round(t + length, 3),
                       "words": [{"w": w["w"], "t": round(t + w["t"] / tempo, 3)} for w in info["words"]]})
        if info["score"] < MATCH:
            bad.append(line["id"])
        print(f"{line['id']:10} {t:7.2f}s  {length:5.1f}s  {spoken:4.0f} -> {spoken * tempo:3.0f} wpm  match {info['score']}", flush=True)
        gap = line.get("pause", 0.5)
        parts += [audio, np.zeros(int(gap * RATE), np.float32)]
        t += length + gap
    sf.write(out / "narration.wav", np.concatenate(parts), RATE)
    (out / "timing.json").write_text(json.dumps({"voice": speaker, "duration": round(t, 3), "lines": timing}, indent=1))
    print(f"{out}: {t:.1f}s")
    if bad:
        sys.exit(f"check by ear, the transcript differs from the script: {', '.join(bad)}")


if __name__ == "__main__":
    main()
