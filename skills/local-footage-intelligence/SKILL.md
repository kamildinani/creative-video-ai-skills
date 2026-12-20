---
name: local-footage-intelligence
description: Build a timestamped local footage index for scene boundaries, shot classification, camera movement, multicamera sync and event chronology.
---
# Local Footage Intelligence

Index only the approved source set. Store relative media identity, file fingerprint, probe metadata, stream start and time base in a project-owned SQLite database. Keep observations in a shots table with start/end in source PTS or integer microseconds, evidence-frame timestamps, classification, confidence and manual overrides. Key reruns by file fingerprint plus analysis-settings version. Add FTS5 over human tags and transcripts when available, with a plain query fallback.

Run PySceneDetect against short samples before a batch. Review false positives on flashes and whip pans and missed dissolves. Extract ordered frames with source timestamps. Use OpenCV feature tracks and robust global fitting for pan, tilt and zoom candidates. Flag weak inlier support, subject movement and rolling shutter. Where a local Ollama Qwen vision model is available, use bounded chronological image batches and request observations tied to supplied timestamps. Verify uncertain or consequential labels visually. Use the existing creative-intelligence skill for shot selection and storytelling.

Use shared timecode where reliable. Otherwise correlate common audio and verify offsets on distinct transients near the start and end of each camera span. A changing offset suggests drift. Cross-check with visible events and record uncertainty and missing periods. Verify cuts in sequence, confirm timestamps against the source, and report sync residuals with a target of one delivery frame where evidence permits. Keep separate chronological and editorial orders.


## Incremental coverage and sampling

- Give every in-scope file an inventory row and a coverage state such as pending, sampled, verified, or unreadable. Include analyzed time ranges, gaps and errors. Record the actual coverage when reporting findings and revisit gaps that affect chronology or selection.
- Reuse the project's SQLite index and cached probe results, transcripts, and prior analysis across sessions and assistants. Fast-path known stable sources using size and modification time. Resolve moves, ambiguous matches, and suspected changes with a content hash. Include the analysis schema, tool, model and parameters in cache provenance. Invalidate only affected results and retain manual overrides. Commit completed batches and resume pending or invalidated work.
- Start with a decode check on representative codecs. Use working hardware decode where supported and a lightweight, timestamp-aligned proxy or resized frames for analysis. Combine temporal coverage across the clip with cut, motion and audio cues. Sample more densely around expressions, movement, transitions, candidate moments and low-confidence labels. A single thumbnail is insufficient. Verify consequential selections against higher-quality source ranges, and cross-check original audio independently when needed.
- Keep proxy-to-source time mappings, verify alignment at boundaries, and return source IDs and in/out points. Relink and confirm original-resolution sources before final timeline assembly or rendering.

