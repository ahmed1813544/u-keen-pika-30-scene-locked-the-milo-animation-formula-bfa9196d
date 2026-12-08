#!/usr/bin/env python3
"""Write the Milo Scene-Lock Formula to /output/entry.txt.

Python 3.13 stdlib only, no network. Deterministic: same bytes every run.
"""
import os

FORMULA = (
    "MILO SCENE-LOCK FORMULA: every shot = [LOCK]+[SCENE]+[CAMERA]+[LIGHT]+[SOUND].\n"
    "LOCK (paste verbatim in every prompt): Milo, small ginger tabby kitten, round head, "
    "big amber eyes, pink nose, white chest patch, cream belly, short tail, 3D Pixar style, "
    "soft fur, kitten proportions.\n"
    "WORKFLOW: Midjourney v6.1 keyframes (seed 42, --ar 16:9 --style raw) > Runway Gen-4 "
    "(seed 42, 24fps, 5s clips, motion 5) > Topaz 4K > DaVinci Resolve 19, -14 LUFS.\n"
    "PALETTE: cold teal-blue rain vs warm amber lantern in every shot.\n"
    "SOUND LOCK: rain loop -18dB every scene; lantern hum 220Hz sine -24dB; piano C major "
    "72bpm; warm narrator, slow.\n"
    "S1 RAINY STREET: Milo under awning, slow push-in, blue-grey dusk, wet cobbles reflect.\n"
    "S2 ALLEY: Milo finds the lantern, dolly-in, warm glow vs cold rain.\n"
    "S3 LANTERN LIT: Milo lifts it, low angle, amber light floods his face, hum swells.\n"
    "S4 HOME: Milo carries the lantern, tracking shot, windows glow gold.\n"
    "CHECK: reject any frame where eyes, nose or patch differ from LOCK."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA.rstrip("\n"))


if __name__ == "__main__":
    main()
