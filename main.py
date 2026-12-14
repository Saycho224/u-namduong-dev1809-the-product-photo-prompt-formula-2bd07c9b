#!/usr/bin/env python3
"""Write the product-photo prompt formula entry deterministically."""
import os
from pathlib import Path

ENTRY = (
    "FORMULA: [product] on [seamless background color], [angle] view, "
    "[lens]mm, [lighting: softbox left + rim right], [surface/reflection], "
    "[props: none/one scale cue], ultra-sharp label, true color, "
    "no hands/text/watermark. EXAMPLE: matte black ceramic mug on warm beige "
    "seamless, 45-degree three-quarter view, 85mm, softbox left + rim right, "
    "faint reflection on stone, one coffee bean for scale, ultra-sharp logo, "
    "true color, no hands/text/watermark."
)

def main() -> None:
    if not 1 <= len(ENTRY) <= 780:
        raise ValueError("entry length outside 1-780 character gate")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if len(ENTRY.split()) >= 120:
        raise ValueError("entry must be under 120 words")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))

if __name__ == "__main__":
    main()
