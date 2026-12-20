---
name: nle-project-automation
description: Automate editable projects and verify exports through local DaVinci Resolve and Adobe scripting APIs.
---
# Nle Project Automation

Identify the installed application build and use its supported interface. For Resolve, inspect the installed `Support/Developer/Scripting/README.txt` under ProgramData and probe `scriptapp('Resolve')` and `GetVersion()` before touching project state. Use the built-in MCP if present and explicitly configured. Prefer local transport and inspect listed capabilities. If access is disabled, use an in-app script or an interchange artifact supported by that build. For Premiere use the versioned UXP API. For After Effects prefer documented JSX and `aerender`. For Photoshop use UXP where supported, and use Illustrator’s documented JSX scripting for vector objects.

Check timeline rate, drop-frame convention, starting timecode, channel map, media relinking and what the interchange format can retain. Test on a disposable project and route writes to new copies. Capture IDs and verify existing objects before reruns. Prefer supported native editable formats or OTIO/XML when applicable. Provide a companion interchange summary for unsupported effects, grade, fonts and plugins.

Reopen the saved project from its delivery location. Verify relinks, duration, track count, cut boundaries and editable elements. Run a short export and validate the file with FFprobe. When the app or harness is unavailable, deliver scripts or interchange only if useful and label runtime verification pending.

[Premiere UXP](https://developer.adobe.com/premiere-pro/uxp/) · [Photoshop UXP](https://developer.adobe.com/photoshop/uxp/scripting/) · [Adobe scripting guides](https://developer.adobe.com/)
