# Contributing

Contributions that make local-first video editing, color grading, audio post-production, and motion workflows faster, more reliable, and easier for AI agents are welcome!

## Adding or Improving a Skill

1. Create a folder under `skills/<skill-name>/` with a `SKILL.md` file containing valid YAML frontmatter:
   ```yaml
   ---
   name: your-skill-name
   description: Clear trigger-focused description of when an agent should load this skill.
   ---
   ```
2. Keep instructions **concise, deterministic, and local-first** — prefer verifiable checks (FFprobe, EBU R128 loudness, real frame inspection, native editable timelines) over guesswork.
3. Never hardcode personal paths, usernames, API keys, or client footage names. Use portable placeholders like `<DEV_DIR>` or environment variables.
4. Add your skill to the catalog table in `README.md` and open a Pull Request.
