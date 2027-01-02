#!/bin/sh
# Installs everything the video tools need, all inside .video/ and all gitignored. Safe to run again:
# finished downloads are kept. Needs node >= 22, python 3.12+, ffmpeg and about 11 GB of disk.
set -e
cd "$(dirname "$0")"
command -v ffmpeg >/dev/null || { echo "ffmpeg is missing: install it with the system package manager"; exit 1; }

# The commit guard that keeps videos out of git lives in .githooks.
git config core.hooksPath .githooks

npm ci --no-fund --no-audit

[ -x .venv/bin/python ] || python3 -m venv .venv
.venv/bin/pip install -q --disable-pip-version-check -r requirements.txt \
  --index-url https://download.pytorch.org/whl/cpu --extra-index-url https://pypi.org/simple

# Plain curl with pinned revisions: the Hugging Face client fails behind some proxies.
fetch() { # repo revision folder files...
  repo=$1 rev=$2 dir=.models/$3; shift 3
  for f in "$@"; do
    [ -s "$dir/$f" ] && continue
    mkdir -p "$(dirname "$dir/$f")"
    echo "downloading $repo $f"
    curl -fsSL --retry 8 -o "$dir/$f.part" "https://huggingface.co/$repo/resolve/$rev/$f"
    mv "$dir/$f.part" "$dir/$f"
  done
}
fetch Systran/faster-whisper-small.en d1d751a5f8271d482d14ca55d9e2deeebbae577f whisper \
  config.json tokenizer.json vocabulary.txt model.bin
qwen() { # repo revision folder
  fetch "$1" "$2" "$3" \
    config.json generation_config.json merges.txt vocab.json tokenizer_config.json preprocessor_config.json \
    speech_tokenizer/config.json speech_tokenizer/configuration.json speech_tokenizer/preprocessor_config.json \
    speech_tokenizer/model.safetensors model.safetensors
}
qwen Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice 0c0e3051f131929182e2c023b9537f8b1c68adfe qwen-tts   # Aiden
qwen Qwen/Qwen3-TTS-12Hz-1.7B-Base fd4b254389122332181a7c3db7f27e918eec64e3 qwen-base          # the voices in voices/
# Only for making a new voice: ./setup.sh design
[ "$1" != design ] || qwen Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign 5ecdb67327fd37bb2e042aab12ff7391903235d3 qwen-design
echo "ready: open .claude/skills/make-video/SKILL.md for the steps"
