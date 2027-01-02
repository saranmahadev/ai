"""Make or try a narrator's voice. A voice is a small text file in voices/, never a recording.

    design_voice.py make <name> "<description of the person and how they speak>"   a new, invented voice
    design_voice.py keep <name> <recording.wav>      save an auditioned recording of PASSAGE as a voice

`make` needs the voice-design model: ./setup.sh design. It writes build/.audition/<name>.wav to listen to. Describe an
invented person (age, native accent, pitch, pace, manner); never ask for a real one. Ask for a *native* speaker of the
language: a voice from another language sounds unnatural even when every word is right.
"""
import json, pathlib, sys
import numpy as np
import soundfile as sf

ROOT = pathlib.Path(__file__).resolve().parents[1]
PASSAGE = ("Here is a chatbot. Some people call it AI. Some say machine learning. So, which word is right? All of them. "
           "But they are not four names for the same thing. And once you see how they fit together, the whole subject gets much simpler.")


def model(folder):
    import torch
    from qwen_tts import Qwen3TTSModel
    from voice import half_precision
    gpu = torch.cuda.is_available()
    return Qwen3TTSModel.from_pretrained(str(ROOT / ".models" / folder), device_map="cuda:0" if gpu else "cpu", dtype=half_precision())


def main():
    what, name, given = sys.argv[1:4]
    heard = ROOT / "build/.audition" / f"{name}.wav"
    about = given if what == "make" else ""
    if what == "make":
        import torch
        from voice import trim
        heard.parent.mkdir(parents=True, exist_ok=True)
        torch.manual_seed(11)
        wavs, rate = model("qwen-design").generate_voice_design(text=PASSAGE, instruct=given, language="English", max_new_tokens=420)
        sf.write(heard, trim(np.asarray(wavs[0], dtype=np.float32)), rate)
    else:
        heard = pathlib.Path(given)
        notes = heard.parent / "design.json"
        about = json.loads(notes.read_text())["voices"].get(name, "") if notes.exists() else ""
    item = model("qwen-base").create_voice_clone_prompt(ref_audio=str(heard), ref_text=PASSAGE)[0]
    (ROOT / "voices").mkdir(exist_ok=True)
    (ROOT / "voices" / f"{name}.json").write_text(json.dumps({
        "about": about, "text": PASSAGE, "codes": item.ref_code.cpu().tolist(),
        "speaker": [round(x, 5) for x in item.ref_spk_embedding.float().cpu().flatten().tolist()]}))
    print(f"voices/{name}.json saved")


if __name__ == "__main__":
    main()
