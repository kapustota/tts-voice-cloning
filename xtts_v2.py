#!/usr/bin/env python3
"""
Voice Cloning with XTTS v2.

Usage:
  python xtts_v2.py <input.wav> "<text>" [output.wav]
  - input.wav: reference voice file (relative resolves from /app/input or ./input)
  - text: text to synthesize (English)
  - output.wav (optional): output name (saved to /app/output or ./output), default: output.wav
"""

import os
import sys
import warnings
from datetime import datetime

warnings.filterwarnings("ignore", category=FutureWarning)

from TTS.api import TTS
import torch


def resolve_path(path: str, base_dir: str) -> str:
    if os.path.isabs(path):
        return path
    return os.path.abspath(os.path.join(base_dir, path))


def main():
    if len(sys.argv) < 3:
        print("Usage: python xtts_v2.py <input.wav> \"<text>\" [output.wav]")
        sys.exit(1)

    input_arg = sys.argv[1]
    text = sys.argv[2]
    output_arg = sys.argv[3] if len(sys.argv) > 3 else datetime.now().strftime("output_%Y%m%d_%H%M%S.wav")

    base_input = "/app/input" if os.path.exists("/app/input") else "./input"
    base_output = "/app/output" if os.path.exists("/app/output") else "./output"

    voice_file = resolve_path(input_arg, base_input)
    output_file = resolve_path(output_arg, base_output)
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    if not os.path.exists(voice_file):
        print(f"❌ Input file not found: {voice_file}")
        sys.exit(1)

    print(f"Input  : {voice_file}")
    print(f"Text   : {text}")
    print(f"Output : {output_file}")

    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Device : {device}")

    tts = TTS(
        model_name="tts_models/multilingual/multi-dataset/xtts_v2",
        progress_bar=False,
    ).to(device)

    tts.tts_to_file(
        text=text,
        speaker_wav=voice_file,
        language="en",
        file_path=output_file
    )

    print(f"✅ Done. Saved to: {output_file}")


if __name__ == "__main__":
    main()

