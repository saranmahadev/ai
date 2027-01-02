"""Narration for one topic: script.json -> build/<topic>/narration.wav + timing.json.

    .venv/bin/python scripts/voice.py fundamentals/what-counts-as-ai [--voice Serena] [--lines four,which]

Lines are synthesised together, which is about six times faster than one by one (a long batch runs faster than
real time on a 4-core machine with AMX), and cached by text, voice and direction, so editing one line costs one
line. Every take is transcribed and compared with the script: the lines that drop a word or rush are recorded
again together, slower, two takes each. The same transcription gives the word times the scenes are animated to.
"""
import argparse, atexit, hashlib, json, pathlib, re, signal, subprocess, sys, time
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
PACE_DESIGNED, TEMPO_DESIGNED = (105, 180), (0.92, 1.08)  # stretched speech sounds less human: keep her own rhythm
ROUNDS = 3
BATCH = 16
BATCH_DESIGNED = 9  # a designed voice carries its recording along with every line: 16 at once runs out of 16 GB
SLOWER = " Speak slowly and deliberately, leaving a clear pause after every sentence."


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


def half_precision():
    """Half precision is the fast path on a GPU and on processors with matrix units, and a slow one elsewhere."""
    import torch
    cpu = pathlib.Path("/proc/cpuinfo")
    flags = cpu.read_text() if cpu.exists() else ""
    return torch.bfloat16 if torch.cuda.is_available() or "amx_bf16" in flags or "avx512_bf16" in flags else torch.float32


def designed(speaker):
    """A voice made by design_voice.py, or None for one of the model's own (Aiden, Serena ...)."""
    path = ROOT / "voices" / f"{speaker}.json"
    return path if path.exists() else None


class Voice:
    def __init__(self):
        self.tts = self.asr = None

    def speak(self, jobs, speaker, seed):
        """jobs: [(text, direction)] -> one recording each, made in a single batch."""
        import torch
        own = designed(speaker)
        if self.tts is None:
            from qwen_tts import Qwen3TTSModel
            self.tts = Qwen3TTSModel.from_pretrained(str(ROOT / ".models" / ("qwen-base" if own else "qwen-tts")),
                                                     device_map="cuda:0" if torch.cuda.is_available() else "cpu", dtype=half_precision())
        torch.manual_seed(seed)
        # Now and then a line never stops talking and would hold its whole batch for minutes: cap it at a slow
        # reading of the longest line (the model makes 12.5 steps a second). The transcript check then rejects it.
        longest = int((max(len(t.split()) for t, _ in jobs) / 1.5 + 5) * 12.5)
        if own:
            # A designed voice follows its own recording, so the written direction does not apply to it.
            from qwen_tts.inference.qwen3_tts_model import VoiceClonePromptItem
            v = json.loads(own.read_text())
            item = VoiceClonePromptItem(ref_code=torch.tensor(v["codes"]).to(self.tts.device), ref_text=v["text"], x_vector_only_mode=False, icl_mode=True,
                                        ref_spk_embedding=torch.tensor(v["speaker"], dtype=half_precision()).to(self.tts.device))
            wavs, rate = self.tts.generate_voice_clone(text=[t for t, _ in jobs], language="English", voice_clone_prompt=[item] * len(jobs), max_new_tokens=longest)
        else:
            wavs, rate = self.tts.generate_custom_voice(text=[t for t, _ in jobs], language="English", speaker=speaker, instruct=[d for _, d in jobs], max_new_tokens=longest)
        assert rate == RATE, rate
        return [trim(np.asarray(w, dtype=np.float32)) for w in wavs]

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


def record(voice, wanted, speaker, cache):
    """wanted: {key: (text, direction)}. Writes <key>.wav and <key>.json for each, trying rushed or wrong lines again."""
    best, left = {}, dict(wanted)
    for turn in range(ROUNDS):
        # Similar lengths together: a batch lasts as long as its longest line.
        jobs = sorted([(k, t, d + (SLOWER if turn else "")) for k, (t, d) in left.items() for _ in range(2 if turn else 1)], key=lambda j: len(j[1]))
        size = BATCH_DESIGNED if designed(speaker) else BATCH
        for i in range(0, len(jobs), size):
            group, began = jobs[i:i + size], time.time()
            takes = voice.speak([(t, d) for _, t, d in group], speaker, 1 + turn * 100 + i)
            print(f"  recorded {len(group)} lines, {sum(map(len, takes)) / RATE:.0f}s of speech in {time.time() - began:.0f}s", flush=True)
            for (key, text, _), audio in zip(group, takes):
                sf.write(cache / "take.wav", audio, RATE)
                heard = voice.hear(cache / "take.wav")
                if not heard:
                    continue
                score = similarity(text, " ".join(h["w"] for h in heard))
                rank = (score < MATCH, max(0, pace(text, audio) - FAST), -score)
                if key not in best or rank < best[key][0]:
                    best[key] = (rank, score, audio, heard)
                    sf.write(cache / f"{key}.wav", audio, RATE)
                    (cache / f"{key}.json").write_text(json.dumps({"score": round(score, 3), "words": align(text, heard)}))
        left = {k: v for k, v in left.items() if k not in best or best[k][0][0] or best[k][0][1]}
        if not left:
            return
    missing = [wanted[k][0] for k in left if k not in best]
    if missing:
        sys.exit(f"no usable take of: {missing}")


def log_time(topic):
    began = time.time()
    path = ROOT / "build" / topic / "times.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))  # an interrupted recording counts too
    atexit.register(lambda: path.open("a").write(json.dumps({"step": "voice", "at": int(began * 1000), "s": round(time.time() - began, 1), "ok": True}) + "\n"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("topic")
    ap.add_argument("--voice", help="override the script's voice; output goes to build/<topic>@<voice>")
    ap.add_argument("--draft", action="store_true", help="no speech: estimated word times and silence, to build/<topic>@draft")
    ap.add_argument("--lines", help="comma-separated line ids, for a short sample")
    args = ap.parse_args()
    script = json.loads((ROOT / "topics" / args.topic / "script.json").read_text("utf8"))
    speaker = args.voice or script["voice"]
    if not args.draft:
        log_time(args.topic)
    lines = script["lines"]
    if args.lines:
        lines = [l for l in lines if l["id"] in args.lines.split(",")]
    suffix = "@draft" if args.draft else f"@{args.voice}" if args.voice else ""
    out = ROOT / "build" / (args.topic + suffix)
    cache = ROOT / "build" / ".voice"
    out.mkdir(parents=True, exist_ok=True)
    cache.mkdir(parents=True, exist_ok=True)

    named = [(l, l.get("say", l["text"]), l.get("direction", DIRECTION)) for l in lines]
    (near, limits) = (PACE_DESIGNED, TEMPO_DESIGNED) if designed(speaker) else (PACE, TEMPO)
    keys = [hashlib.sha256(json.dumps([said, speaker, direction]).encode()).hexdigest()[:16] for _, said, direction in named]
    if not args.draft:
        new = {k: (said, d) for k, (_, said, d) in zip(keys, named) if not (cache / f"{k}.json").exists()}
        print(f"{len(lines)} lines, {len(new)} to record as {speaker}", flush=True)
        if new:
            record(Voice(), new, speaker, cache)
    t, parts, timing, bad = LEAD, [np.zeros(int(LEAD * RATE), np.float32)], [], []
    for key, (line, said, _) in zip(keys, named):
        if args.draft:
            want = said.split()
            length = len(want) / 130 * 60
            timing.append({"id": line["id"], "scene": line["scene"], "text": line["text"], "start": round(t, 3), "end": round(t + length, 3),
                           "words": [{"w": w, "t": round(t + i * length / len(want), 3)} for i, w in enumerate(want)]})
            parts.append(np.full(int((length + line.get("pause", 0.5)) * RATE), 0.03, np.float32))
            t += length + line.get("pause", 0.5)
            continue
        wav, meta = cache / f"{key}.wav", cache / f"{key}.json"
        info, (audio, _) = json.loads(meta.read_text()), sf.read(wav, dtype="float32")
        spoken = pace(said, audio)
        tempo = float(np.clip(np.clip(spoken, *near) / spoken, *limits))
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
