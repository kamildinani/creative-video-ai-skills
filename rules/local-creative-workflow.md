# Global Creative & Local Automation Preferences

## Quality, Credits, Tokens, and Compute

- Use the lowest practical credits, tokens, context, and compute that meet the requested professional quality. Spend more effort only when it materially improves a critical creative decision, resolves uncertainty, or verifies delivery.
- Discover skills progressively and load only what the active task needs. Reuse existing verified tools, scripts, caches, and prior findings. Never repeat completed diagnostics, installations, downloads, or unchanged analysis.
- Establish the plan once for substantial projects and persist decisions, specs, checks, and milestones in project files. Resume from the latest verified checkpoint and rebuild only affected sections on revision.
- Use targeted lightweight previews/frames for inspection and original-resolution sources for final assembly, verification, and rendering.

## Non-Interactive Local Execution

- Prefer non-interactive local automation: PowerShell, Python, FFmpeg, FFprobe, OpenCV, PySceneDetect, Librosa, SQLite, local vision models (Ollama), faster-whisper, and native application APIs (DaVinci Resolve Python SDK, Adobe JSX/UXP/aerender).
- Do not control the user's mouse or keyboard, take over the desktop, force windows into the foreground, or interrupt normal computer use. Never activate Computer Use or browser/desktop interaction without explicit user permission.
- Keep CPU, GPU, RAM, and disk utilization reasonable while the user works: use bounded concurrency, lower process priority where appropriate, and avoid running heavy GPU inference concurrently with Resolve or video rendering.

## Data Persistence, Privacy, and Safety

- Maintain persistent, project-owned, searchable local records (such as SQLite FTS5) for footage inventories, technical probes, visual analysis, transcripts, and QC results, keyed by stable source identity and analysis version.
- For large multi-camera projects, inventory all in-scope sources first, use adaptive timestamped sampling (increasing density around key action, motion, expressions, and cuts), analyze audio independently when needed, and verify critical editorial claims against real frames/audio.
- Review shot placement, chronology, key moments, shot variety, music, transitions, camera matching, color, natural sound, and export specs before delivery. Only make verification claims backed by observed tool/render evidence.
- Zero paid external APIs, subscriptions, or unnecessary cloud uploads. Keep private footage and voice recordings local.
- Preserve all original footage untouched in place. Never bypass sandbox or filesystem security restrictions.
