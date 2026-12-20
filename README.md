# Creative & Video AI Skills

[![Skills](https://img.shields.io/badge/Agent_Skills-12-4A7DCB?style=flat-square)](#skills-catalog)
[![Local First](https://img.shields.io/badge/Privacy-100%25_Local--First-2EA043?style=flat-square)](#why-local-first)
[![NLE](https://img.shields.io/badge/NLE-DaVinci_Resolve_%26_Adobe-E05D44?style=flat-square)](#skills-catalog)
[![License: MIT](https://img.shields.io/badge/License-MIT-F5A623?style=flat-square)](./LICENSE)

**Turn any AI coding agent (Claude Code, Codex, Antigravity, Cursor) into a local-first commercial video editor, colorist, sound designer, and motion director.**

Stop uploading gigabytes of raw client footage to cloud wrappers or getting locked into uneditable AI renders. These production-tested `SKILL.md` playbooks teach your agent how to index local rushes, build **native editable DaVinci Resolve & Adobe timelines**, match **Sony S-Log3 / multicam color grades**, align **WhisperX word-accurate captions**, mix **Librosa beat-matched music & SFX**, and verify real exported frames and **EBU R128 loudness** before calling a cut done.

---

## Why People Star This Repo

- **100% Local & Private** — Client footage, camera originals, and voice tracks stay on your local drives untouched. Zero paid cloud APIs required.
- **Native Editable Outputs** — Drives DaVinci Resolve Studio (Python SDK / MCP), Adobe JSX/UXP, and Remotion directly so you keep real editable clips, Fusion `Text+` titles, grades, and audio stems.
- **Evidence Before Assertions** — Every skill enforces real frame inspection, cut-boundary checks, XML camera-profile verification, and FFmpeg `ebur128` / true-peak QC.
- **Zero Bloat, Drop-In Standard** — Pure open `SKILL.md` format compatible with Antigravity, Claude Code, OpenAI Codex, Cursor, and `npx skills`.

---

## End-to-End Local Production Pipeline

```mermaid
flowchart LR
    A["Raw Camera Footage\n(S-Log3 / Multicam)"] --> B["local-footage-intelligence\nSQLite FTS5 Index + Cuts"]
    B --> C["professional-creative-director\n& creative-intelligence"]
    C --> D["nle-project-automation\nNative DaVinci Resolve / Adobe"]
    D --> E["multicamera-color-grade\nLog LUTs + CDL Matching"]
    D --> F["local-post-audio & whisperx\nBeat Sync + Word Captions"]
    D --> G["remotion-local-motion\nEditable Motion Graphics"]
    E --> H["ffmpeg-media-qc\nFrame Checks + LUFS / dBTP"]
    F --> H
    G --> H
```

---

## Skills Catalog

| Skill | Focus | What Your Agent Can Do |
| :--- | :--- | :--- |
| **[`professional-creative-director`](./skills/professional-creative-director/SKILL.md)** | Direction & Handoff | Coordinates multi-stage edits from reference analysis and selects through native NLE assembly and finishing. |
| **[`creative-intelligence`](./skills/creative-intelligence/SKILL.md)** | Creative Critique | Directs and critiques edits with timestamped visual & audio evidence from reference clips and real exports. |
| **[`nle-project-automation`](./skills/nle-project-automation/SKILL.md)** | DaVinci Resolve & Adobe | Automates native timelines, tracks, Fusion `Text+` titles, backups, and verified renders via official local APIs. |
| **[`multicamera-color-grade`](./skills/multicamera-color-grade/SKILL.md)** | Color Grading | Reads camera XML sidecars (S-Log3, C-Log, V-Log), applies LUTs/CDLs without double-transforming, and matches shots. |
| **[`local-post-audio`](./skills/local-post-audio/SKILL.md)** | Sound & Music | Local `faster-whisper` transcripts, Librosa beat grids, dialogue ducking, room tone, and EBU R128 loudness QC. |
| **[`whisperx`](./skills/whisperx/SKILL.md)** | Word Captions | CUDA-accelerated WhisperX wav2vec2 forced alignment and speaker diarization in an isolated Python venv. |
| **[`local-footage-intelligence`](./skills/local-footage-intelligence/SKILL.md)** | Footage Indexing | Builds persistent SQLite FTS5 footage indexes for scene boundaries, shot types, camera motion, and chronology. |
| **[`ffmpeg-media-qc`](./skills/ffmpeg-media-qc/SKILL.md)** | Encoding & QC | Fast local proxies, lossless trims, stream repair, delivery encodes, and FFprobe verification. |
| **[`reference-motion-lab`](./skills/reference-motion-lab/SKILL.md)** | Motion Analysis | Quantifies exact reference cut frames, optical displacement, and rhythmic onsets for short-form pacing. |
| **[`remotion-local-motion`](./skills/remotion-local-motion/SKILL.md)** | Motion Graphics | Builds and verifies editable frame-driven motion graphics in local Remotion projects. |
| **[`motion-web-design`](./skills/motion-web-design/SKILL.md)** | Web & Scroll Motion | Responsive sites with scroll choreography, kinetic typography, and optional Three.js scenes. |
| **[`brand-and-print-design`](./skills/brand-and-print-design/SKILL.md)** | Identity & Print | Brand typography matching, logos, posters, flyers, and print/digital preflight. |

Plus **[`rules/local-creative-workflow.md`](./rules/local-creative-workflow.md)** — drop-in global agent rules for non-interactive local execution, GPU/VRAM friendliness alongside DaVinci Resolve, and strict client-footage privacy.

---

## Real Prompts You Can Run Immediately

Once installed, try prompts like:

> *"Audit every video clip on my active DaVinci Resolve timeline, find which clips are still ungraded S-Log3 from their Sony XML sidecars, apply the matching Rec.709 LUT + CDL grade, and verify with rendered stills."*

> *"Transcribe the English dialogue on A1, add editable Netflix-style Fusion Text+ subtitles directly inside DaVinci Resolve (no external SRT), sync dramatic music crescendos to my slow-mo cuts, and check integrated LUFS and true peak."*

> *"Index all 40 raw clips in `./footage` into a local SQLite database with scene boundaries, speech transcripts, and exposure/sharpness scores so we can pick the best takes."*

---

## Quick Install

### Option 1 — Universal Skills CLI (Antigravity, Claude Code, Codex, Cursor)

```bash
npx skills add kamildinani/creative-video-ai-skills
```

### Option 2 — Clone & Copy Manually

```bash
git clone https://github.com/kamildinani/creative-video-ai-skills.git
```

**Windows (PowerShell):**
```powershell
Copy-Item -Recurse -Force ".\creative-video-ai-skills\skills\*" "$HOME\.agents\skills\"
```

**macOS / Linux:**
```bash
mkdir -p ~/.agents/skills
cp -r ./creative-video-ai-skills/skills/* ~/.agents/skills/
```

### Verify Your Local Production Stack

Run the included zero-dependency check script to see which local tools are ready on your machine:

```bash
python scripts/check_setup.py
```

---

## Companion Open-Source Tools & Upstream Skills

These skills work best alongside these awesome open-source projects:

- **NLE & Media**: [DaVinci Resolve Studio](https://www.blackmagicdesign.com/products/davinciresolve) · [FFmpeg](https://ffmpeg.org/)
- **Local Audio & Captions**: [faster-whisper](https://github.com/SYSTRAN/faster-whisper) · [WhisperX](https://github.com/m-bain/whisperX) · [Librosa](https://librosa.org/)
- **Code-Driven Video**: [Remotion Official Skills](https://github.com/remotion-dev/skills) · [HyperFrames](https://github.com/heygen-com/hyperframes)

---

## Contributing & License

Pull requests for new local-first creative, NLE, color, audio, and motion skills are welcome — see [CONTRIBUTING.md](./CONTRIBUTING.md).

Released under the [MIT License](./LICENSE). If these skills save you hours in the edit suite, consider giving the repo a star!
