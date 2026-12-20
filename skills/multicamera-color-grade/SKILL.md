---
name: multicamera-color-grade
description: Identify source color profiles, manage log transforms, match cameras and verify grades and LUTs in Resolve with scopes.
---
# Multicamera Color Grade

Read camera sidecars, reliable capture metadata and source clips. Inspect color primaries, transfer, matrix and data-range tags with FFprobe. Treat absent or contradictory tags as unresolved and ask for camera settings when the transform would be consequential. Choose Resolve color management or explicit color-space transforms consistently. Record camera gamut and gamma, working space, display transform, LUT name and its expected input and output. Avoid applying a baked transform twice.

Match comparable neutral and skin references under shared lighting. Use waveform for exposure and clipping, RGB parade for neutral balance, vectorscope for hue and saturation, and visual review across intercuts. Correct technical balance before establishing a look. When lighting changes, balance by scene and preserve motivated color. Label camera-specific assumptions and compare suspect LUTs with a known target.

Review handles and the darkest and brightest frames for clipping and range errors. Verify the destination transfer and matrix tags, then re-import a test export and compare scopes and appearance under the same display transform. Document unsupported HDR or monitor conditions before making a color accuracy claim.
