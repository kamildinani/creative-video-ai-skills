---
name: ffmpeg-media-qc
description: Probe, transform, and verify local media with FFmpeg and FFprobe for proxies, stream repair, delivery encodes and technical QC.
---
# Ffmpeg Media Qc

Before changing media, record streams, dispositions, time base, start time, duration, frame rate, channel layout, sample rate, rotation and color tags with `ffprobe -v error -show_format -show_streams -of json`. Use packet/frame timestamps for variable-rate sources and preserve original timecode in a sidecar if the target container drops it.

Map video, audio, subtitle and data streams explicitly against the delivery spec. Use stream copy only when keyframe boundaries and container support satisfy the edit. For exact cuts, decode and compare boundary frames. Leave sources untouched and write to a fresh staged output. Keep separate recipes for proxies and masters. For NVENC, test a short representative range and compare decoded output and quality. Fall back to a supported software encoder if initialization fails or quality is insufficient.

Validate deliverable streams, tags, frame size, channel order and duration against the spec. For a requested CFR master, investigate discrepancies beyond one frame and check decoded frames at edit points. Run `ffmpeg -v error -xerror -i OUTPUT -map 0:v? -map 0:a? -f null -` and inspect endpoints plus spot checks across the timeline for black frames, freezes and A/V drift. Flag intentional black or silence separately. Publish only after verification.


## Targeted verification for revisions

Reuse cached probe and QC results for identical inputs and settings. After a change, inspect the affected ranges and their entry and exit boundaries with short previews. Check adjacent timing and shared continuity, including audio and color, when a change can affect them. Relink to original-resolution media and verify that the final master meets the requested output specification. Record what ran on the master, what was sampled and what still needs verification.

