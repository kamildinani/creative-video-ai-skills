---
name: whisperx
description: Word-accurate local speech transcription, wav2vec2 forced alignment, and optional speaker diarization using the isolated WhisperX CUDA environment at <DEV_DIR>/whisperx/.venv. Use for tight word-by-word captions, animated Reels subtitles, and multi-speaker interviews.
---

# WhisperX (Local Isolated Venv)

Use the isolated virtual environment at `<DEV_DIR>/whisperx/.venv` (do not install WhisperX into global Python, to avoid conflicts with `faster-whisper` / `scipy`).

## Invocation

```powershell
& "<DEV_DIR>/whisperx/.venv\Scripts\whisperx.exe" "<audio_or_video>" --model small --language en --output_dir "<out_dir>" --output_format json
```

## Hardware & Concurrency Rules

- GPU: NVIDIA CUDA GPU (`--device cuda --compute_type float16`) when DaVinci Resolve is **not** actively rendering or heavy on VRAM.
- Safe fallback while Resolve is active: `--device cpu --compute_type int8 --threads 4`.
- Keep all source footage and voice recordings strictly local.

## Common Workflows

1. **Word-level forced alignment (Reels / tight subtitles)**:
   - Default WhisperX pipeline runs `faster-whisper` + wav2vec2 forced alignment automatically, producing exact per-word `start`/`end` timestamps in JSON/SRT/VTT.
2. **Multi-speaker diarization** (requires a local Hugging Face token `HF_TOKEN` accepted on `pyannote/speaker-diarization-3.1`):
   - Pass `--diarize --hf_token $env:HF_TOKEN` (never hardcode tokens).
3. **Spot-check names, Hinglish/Telugu code-switching, and brand spellings** against the actual audio before burning captions into a master timeline.
