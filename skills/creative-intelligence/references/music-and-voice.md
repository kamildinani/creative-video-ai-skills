# Music and voice direction

## Distinguish what the analysis measures

- **Onset** is a detected acoustic event. **Beat** is a pulse position, which can exist without an audible kick. **Downbeat** begins a bar. **Musical section** identifies an arrangement change such as build, drop or release. Label which one a cue uses and where it came from. A fixed modulo of the first detected beat is only a candidate bar grid.
- Audition the relevant phrase and annotate the most actionable moments first. Use local FFT/transient detection, librosa or existing beat scripts to nominate cues. Compare estimated bar phase with listening and the visible arrangement. Screenshot the actual waveform or label any instructional graphic as such.
- Store source-domain seconds, media in-point, edit-domain seconds, nearest frame, rounding error, and manually checked bar/section status. Recheck the exported waveform against cut and peak. If a cue cannot be confirmed, keep it provisional.
- Decide where sound gets priority. Hear or verify the music separately and as part of the mix. Keep room for the key words and leave a real gap for the payoff. Measure relative levels and true peak, but reserve affect, musical punch and masking judgments for headphone or speaker playback.

## Decide whether to add a tracker

The current SciPy/library path is good for clean, steady transients. Use a manual bar anchor if tempo is steady and the track is short. If edits regularly use syncopation, missing kicks, ambiguous pickup or tempo changes, compare a second tracker against independently labeled beats and bar starts on public or owned audio. Match one-to-one and record time error at one half output frame and 50 ms. Count downbeat misses, tempo errors and false positives separately. Tag structural changes by listening even if a tracker improves downbeats. Evaluate modest CPU load first to leave the GPU available for AE.

The zero-cost candidate is Beat This! from the pinned source in [sources](sources.md). Its inference requires a compatible local stack and weights. It supplements an onset detector, and the musical structure still needs interpretation. Use no hosted demo, cloud notebook, bulk training download or automatic checkpoint fetch if an isolated test has not been authorized. The audit's controlled results are in the local Phase 2 music assessment.

## Local instrumental score generation (ACE-Step 1.5)

- Original instrumental beds can be generated locally using `E:/AI_Tools/ACE-Step-1.5/.venv/Scripts/python.exe E:/AI_Tools/ACE-Step-1.5/generate_local_instrumental.py` (MIT license, commercial-ready weights, `acestep-v15-turbo` + `acestep-5Hz-lm-0.6B` with `offload_to_cpu=True`, ~5.93 GB peak VRAM on RTX 4060).
- Always normalize/conform generated WAVs with FFmpeg (`pcm_s24le`, `48000 Hz`, target `-18 LUFS` / `-1.5 dBTP` for music beds) before importing into After Effects, and audition the track on headphones and phone speakers before locking the edit.
- Do not use `hkchengrex/MMAudio` weights for commercial reels: official checkpoints carry a `CC BY-NC 4.0` non-commercial license.

## Voice

Work from the user's own clean original speech and reuse the existing local conditioning tools. Mark the action word, vowel or stress to hear for each difficult take. Compare source, previous approved and candidate at matched levels with no picture first. Then test breath length and cadence against the picture. If only ASR and speaker embeddings are available, verify the words and report that accent and performance are awaiting listening. Keep the original recordings local and separate from delivery assets.
