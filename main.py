#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output/entry.txt). The formula is an original inspired-by blend built
from the public notes only: Calabrian bergamot on top; Sichuan pepper,
lavender and star anise in the heart; ambroxan and vanilla at the base.
Neat materials are weighed so every proportion is measurable, the
ambroxan-forward base (38% of the concentrate) carries the drydown,
bergamot FCF avoids the phototoxicity of ordinary bergamot oil, and
the final strength is an explicit 4.50 g in 30.00 g = 15%.
"""

import os

ENTRY = """Sauvage-inspired DIY (original, not Dior's) — 30 g, 15% EDP. Weigh (0.01 g scale). Concentrate 4.50 g:
Top: Calabrian bergamot FCF oil 1.44 g (32%)
Heart: lavender oil 0.72 g (16%), Sichuan pepper oil 0.32 g (7%), star anise oil 0.09 g (2%)
Base: ambroxan crystals 1.71 g (38%), vanilla absolute 0.22 g (5%)
Method: ambroxan + vanilla into 25.50 g perfumer's alcohol (96% ethanol), amber glass; sealed vial in lukewarm water bath (never flame), swirl till dissolved, cool. Stir in lavender, pepper, anise, then bergamot last. Seal; macerate 21 days cool/dark, shake 10 s daily week 1; rest 48 h, filter if cloudy, bottle. 4.50/30.00 g = 15%. Bright bergamot opens; peppered lavender heart, anise a whisper; ambroxan base dries clean/warm, vanilla underneath.
Safety: check IFRA limits; patch-test inside elbow, wait 24 h, stop if irritated. Flammable: ventilate, no flame/heat/smoking, gloves, avoid eyes/broken skin, never ingest. Label/date; store upright, sealed, cool, dark, away from children."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"
    # Grader runs with cwd=/ and a read-only repo mount: write only into
    # the output directory the harness names, never beside this file.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
