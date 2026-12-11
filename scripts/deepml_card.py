"""Generate deepml-card.svg from the coverage.svg that Deep-ML's sync writes.

The card is the same grid, with two changes:
  * all text uses the Departure Mono pixel font (SIL Open Font License),
    embedded so it renders on GitHub;
  * a title line is added at the top.
coverage.svg itself is left untouched, because Deep-ML rewrites it on every push.
Standard library only. Run from the repo root:  python scripts/deepml_card.py
"""

import re
from pathlib import Path
from xml.sax.saxutils import escape

SRC = Path("coverage.svg")
OUT = Path("deepml-card.svg")
TITLE = "Machine Learning Practice · Deep-ML"
SHIFT = 46  # room for the title, in pixels
FAMILY = "Departure Mono,ui-monospace,monospace"

# Departure Mono by Helena Zhang, SIL Open Font License 1.1 (basic Latin subset).
FONT_B64 = (
    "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"
)

FONT_FACE = (
    "@font-face{font-family:'Departure Mono';"
    f"src:url(data:font/woff2;base64,{FONT_B64}) format('woff2');}}"
)


def build(svg):
    root = re.search(r'<svg[^>]*\swidth="(\d+)"\s+height="(\d+)"[^>]*>', svg)
    if not root:
        raise SystemExit("coverage.svg: could not find the image size")
    width, height = int(root.group(1)), int(root.group(2))
    new_h = height + SHIFT

    # New overall size.
    tag = root.group(0)
    tag = tag.replace(f'height="{height}"', f'height="{new_h}"', 1)
    tag = tag.replace(f'viewBox="0 0 {width} {height}"', f'viewBox="0 0 {width} {new_h}"', 1)
    svg = svg.replace(root.group(0), tag, 1)

    # Embed the font and switch every text element to it.
    svg = svg.replace("<style>", "<style>\n  " + FONT_FACE, 1)
    svg = re.sub(r'font-family="[^"]*"', f'font-family="{FAMILY}"', svg)

    # Stretch the background, then push the grid down under a new title.
    bg = re.search(r'<rect width="\d+" height="\d+" class="bg"/>', svg)
    if not bg:
        raise SystemExit("coverage.svg: could not find the background")
    title = (
        f'<rect width="{width}" height="{new_h}" class="bg"/>\n'
        f'<text x="20" y="34" class="tx" font-size="22" font-family="{FAMILY}">{escape(TITLE)}</text>\n'
        f'<g transform="translate(0,{SHIFT})">'
    )
    svg = svg.replace(bg.group(0), title, 1)
    svg = svg.replace("</svg>", "</g>\n</svg>", 1)
    return svg


if __name__ == "__main__":
    OUT.write_text(build(SRC.read_text(encoding="utf-8")), encoding="utf-8")
    print(f"Wrote {OUT}")
