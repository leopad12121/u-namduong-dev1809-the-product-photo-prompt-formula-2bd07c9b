"""The Product Photo Prompt Formula — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = 'FORMULA: "Studio product photo of [PRODUCT: material, colour, size], centred on [BACKGROUND: seamless colour/surface], [ANGLE: 45-degree hero / flat-lay / eye-level], shot on [LENS: 85mm, f/8], [LIGHTING: softbox left, fill right, rim light], [STYLE: minimal e-commerce, true colour, sharp label], [REFLECTION: none / soft mirror], no hands, no text, no props."\nEXAMPLE: "Studio product photo of a matte-black ceramic mug, 350ml, centred on seamless warm-grey, 45-degree hero angle, shot on 85mm at f/8, softbox left with fill right and a thin rim light, minimal e-commerce style, true colour, sharp label, no reflection, no hands, no text, no props."'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
