#!/usr/bin/env python3
"""Lock the Character, Lock the Look entry.

Writes one reusable AI video formula (998 of at most 1000 characters)
to /output/entry.txt. Deterministic: same bytes every run.
Stdlib only, no network, no input.
"""

import os

ENTRY = (
    "PIP LOCK: Pip,9,lighthouse kid: round face,copper bob,3 left-cheek freckles,"
    "teal oilskin #0E6B6E,mustard scarf,brass lantern,4-head body. "
    "Anchors verbatim always.\n"
    "1 ComfyUI0.3+DreamShaper8 seed4242 1024\u00b2 28steps CFG7 5500K: "
    "front/side/back/\u00be+6 expressions -> pip_ref.png\n"
    "2 LoRA(20imgs,1500steps,lr1e-4,rank16,w.8)+IP-Adapter Plus Face.85"
    "+ControlNet OpenPose.6; seed424200+shot#\n"
    "3 [anchors]+[action]+[place]+[35mm dolly]+[3800K rim]"
    "+[flat gouache,bold outline]; NEG extra fingers/morphing scarf/text/new outfit. "
    "576x1024 96f@24fps motion.6 img2img denoise.55\n"
    "4 1 bg plate/place reused; palette+lantern locked; cut on action; "
    "last-to-next img2img.35\n"
    "5 ElevenLabs voice stability.65/similarity.85/style.2; 2.2words/s max,"
    ".3s pauses; SyncLabs lip-sync(check p/b/m); VO-16LUFS music-28 "
    "ambience-24 SFX-18dBFS duck-6dB\n"
    "6 Real-ESRGAN x2 ->1152x2048; RIFE x2=48fps(pans); deflicker.3; "
    "H.264 CRF16 AAC320k\n"
    "FIX drift->IP-A.9 denoise.45; hands->OpenPose.75 waist-up; "
    "flicker->denoise down; lip lag->audio-80ms"
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry is blank"
    print(f"wrote {path} ({len(ENTRY)} chars, {len(ENTRY.encode())} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
