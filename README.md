# Voice Cloning (XTTS v2)

Dockerized XTTS v2 voice cloning: feed a reference wav file and text, get synthesized speech back.

## Setup

- Build once: `docker compose build`
- Prepare folders (host): `mkdir -p input output`

## Usage (docker compose)

```bash
docker compose run --rm voice_clone python xtts_v2.py input.wav "Your text here" output.wav
```

- `input.wav` is looked up in `./input` on the host → `/app/input` in the container
- `output.wav` is written to `./output` on the host → `/app/output` in the container
- Output name is optional; default is timestamped `output_YYYYMMDD_HHMMSS.wav`

## Usage (direct docker)

```bash
docker run --rm \
  -v "$(pwd)/input:/app/input" \
  -v "$(pwd)/output:/app/output" \
  -v tts-models-cache:/root/.local/share/tts \
  voice-clone-tts python xtts_v2.py input.wav "Your text here" output.wav
```

## Notes

- First run downloads the XTTS v2 model (~1.7 GB); it is cached in `tts-models-cache`
- Keep reference audio 5–15 seconds for best quality
- Always place inputs in `./input` and read outputs from `./output`

## Cache management

- Inspect volume size: `docker volume inspect tts-models-cache`
- Remove cache if you need a fresh download: `docker volume rm tts-models-cache`
