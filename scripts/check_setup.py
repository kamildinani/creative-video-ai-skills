#!/usr/bin/env python3
"""Quick local environment verifier for Creative & Video AI Skills.

Checks FFmpeg/FFprobe, Python ML audio tools, GPU acceleration, and DaVinci Resolve SDK
without modifying any files or uploading anything.
"""

from __future__ import annotations

import pathlib
import platform
import shutil
import subprocess
import sys


def check_cmd(name: str, args: list[str]) -> tuple[bool, str]:
    path = shutil.which(name)
    if not path:
        return False, "not found in PATH"
    try:
        out = subprocess.check_output([path, *args], stderr=subprocess.STDOUT, text=True, timeout=5)
        first = out.strip().splitlines()[0] if out.strip() else "available"
        return True, first[:80]
    except Exception as exc:
        return True, f"found ({exc})"


def check_module(mod: str) -> tuple[bool, str]:
    try:
        m = __import__(mod)
        ver = getattr(m, "__version__", "installed")
        if mod == "torch":
            cuda = getattr(m, "cuda", None)
            if cuda and cuda.is_available():
                ver = f"{ver} (CUDA: {cuda.get_device_name(0)})"
            else:
                ver = f"{ver} (CPU)"
        return True, str(ver)
    except Exception:
        return False, "not installed"


def check_resolve_sdk() -> tuple[bool, str]:
    candidates = [
        pathlib.Path(r"C:\ProgramData\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting\Modules"),
        pathlib.Path("/Library/Application Support/Blackmagic Design/DaVinci Resolve/Developer/Scripting/Modules"),
        pathlib.Path("/opt/resolve/Developer/Scripting/Modules"),
    ]
    for c in candidates:
        if c.exists():
            return True, str(c)
    return False, "Resolve Scripting Modules folder not found"


def main() -> int:
    print(f"Creative & Video AI Skills — Local Stack Check ({platform.system()} / Python {sys.version.split()[0]})\n")
    rows = [
        ("FFmpeg", *check_cmd("ffmpeg", ["-version"])),
        ("FFprobe", *check_cmd("ffprobe", ["-version"])),
        ("yt-dlp", *check_cmd("yt-dlp", ["--version"])),
        ("Node.js / npx", *check_cmd("npx", ["--version"])),
        ("NVIDIA GPU", *check_cmd("nvidia-smi", ["--query-gpu=name,memory.total", "--format=csv,noheader"])),
        ("DaVinci Resolve SDK", *check_resolve_sdk()),
        ("faster-whisper", *check_module("faster_whisper")),
        ("whisperx", *check_module("whisperx")),
        ("librosa", *check_module("librosa")),
        ("soundfile", *check_module("soundfile")),
        ("opencv (cv2)", *check_module("cv2")),
        ("torch", *check_module("torch")),
    ]
    for label, ok, detail in rows:
        badge = "[OK]  " if ok else "[MISS]"
        print(f"  {badge} {label:22s} {detail}")
    print("\nTip: Install WhisperX in an isolated venv (uv venv) so it never conflicts with global Python packages.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
