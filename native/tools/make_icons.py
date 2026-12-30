#!/usr/bin/env python3
"""Build the ActionSTORE Switch app icon + top-bar brand mark from the store art.

Source: assets/ActionSTORE-Switch.png (the store artwork, square PNG).

Outputs:
  src/brand_am.h                       embedded 96x96 PNG (top bar mark, drawn by main.c)
  sce_sys/icon0.png                    512x512 PS5 title icon
  package/PPSA99422/sce_sys/icon0.png  copy of the icon
  ../../docs/icon.png                  README icon
  ../../web/logo.png                   web storefront header logo
  ../../web/favicon.png                128x128 favicon
Run from native/: python3 tools/make_icons.py
"""
from __future__ import annotations

import io
import os
import sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(ROOT)
SRC = os.path.join(ROOT, "assets", "ActionSTORE-Switch.png")
BRAND_H = os.path.join(ROOT, "src", "brand_am.h")
ICON = os.path.join(ROOT, "sce_sys", "icon0.png")
PKG_ICON = os.path.join(ROOT, "package", "PPSA99422", "sce_sys", "icon0.png")
DOCS_ICON = os.path.join(REPO, "docs", "icon.png")
WEB_LOGO = os.path.join(REPO, "web", "logo.png")
WEB_FAVICON = os.path.join(REPO, "web", "favicon.png")


def load_art() -> Image.Image:
    if not os.path.isfile(SRC):
        raise SystemExit(f"missing source artwork: {SRC}")
    img = Image.open(SRC).convert("RGB")
    w, h = img.size
    side = min(w, h)
    if w != h:
        left = (w - side) // 2
        top = (h - side) // 2
        img = img.crop((left, top, left + side, top + side))
    return img


def embed_png(path: str, png_bytes: bytes) -> None:
    name = "brand_am_png"
    out = ["// ActionSTORE Switch brand mark (embedded 96x96 PNG from assets/ActionSTORE-Switch.png).",
           "// Drawn in the native app top bar; loaded once with ui_img_load().",
           "#pragma once",
           f"static const unsigned char {name}[] = {{"]
    step = 24
    for i in range(0, len(png_bytes), step):
        out.append(",".join(f"0x{b:02x}" for b in png_bytes[i:i + step]) + ",")
    out.append("};")
    out.append(f"static const unsigned int {name}_len = {len(png_bytes)}u;")
    with open(path, "w", newline="\n") as fh:
        fh.write("\n".join(out) + "\n")


def save(img: Image.Image, size: int, path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.resize((size, size), Image.LANCZOS).save(path, "PNG", optimize=True)


def main() -> int:
    art = load_art()

    icon = art.resize((512, 512), Image.LANCZOS)
    os.makedirs(os.path.dirname(ICON), exist_ok=True)
    icon.save(ICON, "PNG", optimize=True)
    os.makedirs(os.path.dirname(PKG_ICON), exist_ok=True)
    icon.save(PKG_ICON, "PNG", optimize=True)

    brand = art.resize((96, 96), Image.LANCZOS)
    buf = io.BytesIO()
    brand.save(buf, "PNG", optimize=True)
    embed_png(BRAND_H, buf.getvalue())

    save(art, 512, DOCS_ICON)
    save(art, 512, WEB_LOGO)
    save(art, 128, WEB_FAVICON)

    print(f"icon0.png {icon.size} -> {ICON}")
    print(f"brand_am.h {len(buf.getvalue())} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
