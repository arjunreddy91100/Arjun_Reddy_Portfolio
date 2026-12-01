"""Make the 1200x630 share images shown in LinkedIn, Slack and X link previews.

Run from the repo root after adding or editing a project or post:

    python scripts/make-og.py

It writes public/og.png (the homepage), public/og/projects/<slug>.png and
public/og/writing/<slug>.png. Pages use their own image when one exists and
fall back to public/og.png otherwise. Commit the PNGs; GitHub doesn't run this.

Needs Python 3 with Pillow and PyYAML (pip install pillow pyyaml). Uses the
Segoe UI and Consolas fonts that ship with Windows, with DejaVu as a fallback.
"""
from __future__ import annotations

import re
from datetime import date, datetime
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
W, H, PAD = 1200, 630, 80
CONTENT_W = W - 2 * PAD

INK = (11, 13, 18)
BODY = (61, 67, 79)
MUTED = (91, 97, 110)
BORDER = (230, 232, 236)
ACCENT = (47, 91, 234)
LIVE_INK = (31, 122, 77)
LIVE_BG = (232, 245, 238)
# (fill, outline, text) per flow step kind, matching the site's diagram colors.
KIND = {
    "ai": ((238, 242, 253), (201, 214, 251), (35, 66, 184)),
    "data": ((232, 245, 238), (191, 227, 207), (31, 107, 69)),
    "code": ((243, 244, 246), (225, 228, 232), (61, 67, 79)),
    "user": ((255, 255, 255), (196, 201, 210), (11, 13, 18)),
}

FONT_DIRS = [Path("C:/Windows/Fonts"), Path("/usr/share/fonts/truetype/dejavu"), Path("/Library/Fonts")]
FONTS = {
    "semibold": ["seguisb.ttf", "DejaVuSans-Bold.ttf"],
    "regular": ["segoeui.ttf", "DejaVuSans.ttf"],
    "mono": ["consola.ttf", "DejaVuSansMono.ttf"],
}


def font(kind: str, size: int) -> ImageFont.FreeTypeFont:
    for d in FONT_DIRS:
        for name in FONTS[kind]:
            if (d / name).exists():
                return ImageFont.truetype(str(d / name), size)
    return ImageFont.load_default(size)


def text_w(draw: ImageDraw.ImageDraw, text: str, f: ImageFont.FreeTypeFont) -> float:
    return draw.textlength(text, font=f)


def wrap(draw, text: str, f, max_w: int) -> list[str]:
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if text_w(draw, trial, f) <= max_w or not line:
            line = trial
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def fit_title(draw, text: str, max_lines: int, sizes=(72, 66, 60, 56, 52, 48, 44)):
    for size in sizes:
        f = font("semibold", size)
        lines = wrap(draw, text, f, CONTENT_W)
        if len(lines) <= max_lines:
            return f, size, lines
    f = font("semibold", sizes[-1])
    return f, sizes[-1], wrap(draw, text, f, CONTENT_W)[:max_lines]


def read_frontmatter(path: Path) -> dict:
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---", raw, flags=re.S)
    return yaml.safe_load(m.group(1)) if m else {}


def availability() -> str:
    config = (ROOT / "src" / "config.ts").read_text(encoding="utf-8")
    m = re.search(r"availability:\s*'([^']*)'", config)
    return m.group(1) if m else ""


def base_card(eyebrow: str) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    # Brand mark and name
    d.rounded_rectangle((PAD, 80, PAD + 64, 144), radius=14, fill=INK)
    d.text((PAD + 32, 112), "AR", font=font("regular", 24), fill="white", anchor="mm")
    d.text((PAD + 88, 112), "Arjun Reddy", font=font("semibold", 34), fill=INK, anchor="lm")
    # Eyebrow
    d.text((PAD, 228), eyebrow.upper(), font=font("mono", 22), fill=MUTED, anchor="lm")
    # Footer
    d.line((PAD, 500, W - PAD, 500), fill=BORDER, width=2)
    d.text((PAD, 548), "arjunreddy.dev", font=font("mono", 26), fill=ACCENT, anchor="lm")
    note = availability()
    if note:
        f = font("regular", 22)
        tw = text_w(d, note, f)
        x1 = W - PAD
        x0 = x1 - tw - 58
        d.rounded_rectangle((x0, 528, x1, 568), radius=20, fill=LIVE_BG)
        d.ellipse((x0 + 18, 544, x0 + 26, 552), fill=LIVE_INK)
        d.text((x0 + 40, 548), note, font=f, fill=LIVE_INK, anchor="lm")
    else:
        d.text((W - PAD, 548), "Projects · Writing · About", font=font("regular", 26), fill=BODY, anchor="rm")
    return img, d


def draw_title(d, lines, f, size, top=262) -> int:
    lh = round(size * 1.12)
    for i, line in enumerate(lines):
        d.text((PAD, top + i * lh), line, font=f, fill=INK)
    return top + len(lines) * lh


def draw_flow(d, steps: list[dict], y: int) -> None:
    """One row of colored step pills with arrows, shrinking the text until it fits."""
    gap = 40
    for size in range(20, 13, -1):
        f = font("mono", size)
        widths = [text_w(d, s["label"], f) + 28 for s in steps]
        total = sum(widths) + gap * (len(steps) - 1)
        if total <= CONTENT_W:
            break
    h = size + 22
    x = PAD
    for i, (s, w) in enumerate(zip(steps, widths)):
        fill, outline, ink = KIND.get(s.get("kind", "code"), KIND["code"])
        d.rounded_rectangle((x, y, x + w, y + h), radius=9, fill=fill, outline=outline, width=2)
        d.text((x + w / 2, y + h / 2), s["label"], font=f, fill=ink, anchor="mm")
        x += w
        if i < len(steps) - 1:
            d.text((x + gap / 2, y + h / 2), "→", font=font("regular", size + 4), fill=MUTED, anchor="mm")
            x += gap


def make_home(out: Path) -> None:
    img, d = base_card("Software engineer · Milwaukee, WI")
    f, size, lines = fit_title(d, "I build data pipelines and AI tools you can trust.", 2)
    draw_title(d, lines, f, size)
    img.save(out, optimize=True)


def make_project(path: Path, out: Path) -> None:
    fm = read_frontmatter(path)
    img, d = base_card(f"Project · {fm.get('category', '')}")
    steps = fm.get("flow") or []
    title = fm.get("headline") or fm["title"]
    # With a flow strip the title gets two lines at most and a smaller size, so it
    # always ends above the strip.
    sizes = (60, 56, 52, 48, 44) if steps else (72, 66, 60, 56, 52, 48, 44)
    f, size, lines = fit_title(d, title, 2 if steps else 3, sizes)
    bottom = draw_title(d, lines, f, size)
    if not fm.get("headline") and len(lines) == 1:
        # Short line under a plain project name: the first sentence of the summary.
        first = re.split(r"(?<=[.!?])\s", fm.get("summary", ""))[0]
        max_lines = 1 if steps else 2
        sub_font = font("regular", 28)
        if len(wrap(d, first, sub_font, CONTENT_W)) > max_lines:
            # Too long: keep as many whole clauses as fit, so it never stops mid-phrase.
            clauses = first.rstrip(".").split(", ")
            fitting = [", ".join(clauses[:n]) for n in range(len(clauses), 0, -1)]
            first = next((c for c in fitting if len(wrap(d, c, sub_font, CONTENT_W)) <= max_lines), clauses[0])
        sub = wrap(d, first, sub_font, CONTENT_W)[:max_lines]
        for i, line in enumerate(sub):
            d.text((PAD, bottom + 16 + i * 38), line, font=font("regular", 28), fill=BODY)
    if steps:
        draw_flow(d, steps, 426)
    img.save(out, optimize=True)


def make_post(path: Path, out: Path) -> None:
    fm = read_frontmatter(path)
    if fm.get("draft"):
        return
    tags = " · ".join(fm.get("tags", []))
    img, d = base_card(f"Writing · {tags}" if tags else "Writing")
    f, size, lines = fit_title(d, fm["title"], 3)
    bottom = draw_title(d, lines, f, size)
    when = fm.get("date")
    if isinstance(when, (date, datetime)):
        d.text((PAD, bottom + 22), f"{when:%b} {when.day}, {when.year}", font=font("regular", 26), fill=MUTED)
    img.save(out, optimize=True)


def main() -> None:
    public = ROOT / "public"
    (public / "og" / "projects").mkdir(parents=True, exist_ok=True)
    (public / "og" / "writing").mkdir(parents=True, exist_ok=True)

    make_home(public / "og.png")
    print("public/og.png")
    for path in sorted((ROOT / "src" / "content" / "projects").glob("*.md")):
        out = public / "og" / "projects" / f"{path.stem}.png"
        make_project(path, out)
        print(out.relative_to(ROOT).as_posix())
    for path in sorted((ROOT / "src" / "content" / "writing").glob("*.md")):
        out = public / "og" / "writing" / f"{path.stem}.png"
        make_post(path, out)
        if out.exists():
            print(out.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    main()
