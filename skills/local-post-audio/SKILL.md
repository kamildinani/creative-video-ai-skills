---
name: local-post-audio
description: Transcribe, clean up, synchronize, score and verify post-production audio with local Whisper, Librosa, FFmpeg and listening checks.
---
# Local Post Audio

Extract source-aligned analysis audio and preserve source offset and the multichannel originals. Use cached faster-whisper models with `local_files_only=True`; start with CPU int8 on uncertain CUDA setups and load one model at a time. OpenAI Whisper can use an explicit local checkpoint path. Spot-check names, language, code-switching and subtitle timing against the recording. Record any guessed text or timings.

Build beat and onset candidates in Librosa from a downmix and audition them against the original. Align strong editorial moments to audible musical events and retain phrasing. Record track provenance, terms and a usable local file before cutting to a cue. Preserve natural event audio and use room tone, short crossfades and clip gain before strong cleanup. Compare bypassed and processed dialogue to catch warble, breaths and damaged transients. Keep dialogue, score and effects stems when requested.

Use the delivery loudness and true-peak targets from the brief. Use FFmpeg `ebur128` or measured two-pass `loudnorm` and check the decoded delivery file. Review dialogue intelligibility on speakers or headphones, mono compatibility, sync and fades. Report integrated LUFS, true peak, sample rate and stems. If listening access is missing, report technical measurements and leave the listening verdict open.
