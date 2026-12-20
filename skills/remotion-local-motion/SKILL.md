---
name: remotion-local-motion
description: Build and verify editable frame-driven motion graphics in existing Remotion projects and local renders.
---
# Remotion Local Motion

Check the project lockfile and use its installed Remotion version. Keep React/remotion package versions compatible. Preserve the composition ID, fps and duration contract for existing callers. Derive motion from `useCurrentFrame` and `useVideoConfig`, clamp interpolations at boundaries where appropriate, and seed any randomness. Use `Sequence` offsets and local assets with `staticFile`. Keep text, timing and theme changeable through props.

Choose typography and motion by hierarchy and reading time. Build transitions from scene relationships and reserve effects for specific visual intent. Avoid network-dependent fonts and assets for offline renders. Verify the applicable Remotion license for the intended use. Render representative stills at the first frame, transition boundaries, maximum-motion moments and end. For the RTX 4060, start at low concurrency and scale after checking memory. If Chromium or the project runtime is missing, verify code and report render status separately.

Check final frames and audio sync, probe delivery dimensions, duration and rate, and confirm the editable project resolves local assets. See [official Remotion documentation](https://www.remotion.dev/docs/).
