"""Render a phone-friendly PNG card with questions (e.g. Aron's 36 questions subset).

Edit TITLE/SUBTITLE/RULES/SECTIONS, run: python3 question_card.py [out.png]
Default out: ~/.hermes/cache/scratch/voprosy_blizhe.png

Font note: DejaVu Serif has no glyphs for decorative symbols like ✦ or ❤ (render as boxes);
use plain text or DejaVuSans for ♥. Always check the result with vision before sending.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

TITLE = "Вопросы, чтобы стать ближе"
SUBTITLE = "Останкино · 337 метров над Москвой"
RULES = [
    "Отвечаем по очереди: первым отвечает тот, кого спросили",
    "Любой вопрос можно пропустить",
    "Слушаем, не спорим, не перебиваем",
]
SECTIONS = [
    ("ЛЁГКИЕ", [
        "Если бы ты могла позвать на ужин любого человека в мире — живого или уже ушедшего, — кого бы позвала?",
        "Хочешь ли ты стать известной? В чём?",
        "Опиши свой идеальный день.",
        "Когда ты последний раз пела одна? А для кого-то?",
        "Назови три черты, которые, по-твоему, есть и у тебя, и у меня.",
        "За что в жизни ты больше всего благодарна?",
        "Какое качество ты хотела бы получить, проснувшись завтра?",
    ]),
    ("ЕСЛИ СТАЛО ТЕПЛО", [
        "О чём ты давно мечтаешь? Почему до сих пор этого не сделала?",
        "Какое твоё самое дорогое воспоминание?",
        "По очереди называем пять хороших качеств друг друга.",
    ]),
]
FOOTER = "По мотивам «36 вопросов» Артура Арона (1997)"

W, PAD = 1080, 80
F = "/usr/share/fonts/truetype/dejavu/"
FT = {
    "title": ImageFont.truetype(F + "DejaVuSerif-Bold.ttf", 54),
    "sub": ImageFont.truetype(F + "DejaVuSerif.ttf", 30),
    "h2": ImageFont.truetype(F + "DejaVuSans-Bold.ttf", 30),
    "body": ImageFont.truetype(F + "DejaVuSerif.ttf", 34),
    "num": ImageFont.truetype(F + "DejaVuSerif-Bold.ttf", 34),
    "small": ImageFont.truetype(F + "DejaVuSans.ttf", 24),
    "heart": ImageFont.truetype(F + "DejaVuSans.ttf", 40),
}
BG, INK, GOLD, MUTED = (250, 246, 240), (43, 43, 43), (168, 124, 80), (138, 129, 120)


def wrap(d, text, font, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def render(d):
    y = PAD
    d.text((W / 2, y), TITLE, font=FT["title"], fill=INK, anchor="ma")
    y += 78
    d.text((W / 2, y), SUBTITLE, font=FT["sub"], fill=GOLD, anchor="ma")
    y += 70
    d.line((PAD + 200, y, W - PAD - 200, y), fill=GOLD, width=2)
    y += 40
    for r in RULES:
        for ln in wrap(d, "•  " + r, FT["small"], W - 2 * PAD):
            d.text((PAD, y), ln, font=FT["small"], fill=MUTED)
            y += 34
    y += 30
    n = 1
    for head, items in SECTIONS:
        d.text((PAD, y), head, font=FT["h2"], fill=GOLD)
        y += 56
        for q in items:
            d.text((PAD, y), f"{n}.", font=FT["num"], fill=GOLD)
            for ln in wrap(d, q, FT["body"], W - 2 * PAD - 70):
                d.text((PAD + 70, y), ln, font=FT["body"], fill=INK)
                y += 48
            y += 22
            n += 1
        y += 24
    d.text((W / 2, y + 10), FOOTER, font=FT["small"], fill=MUTED, anchor="ma")
    d.text((W / 2, y + 50), "♥", font=FT["heart"], fill=GOLD, anchor="ma")
    return y + 50 + PAD


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser(
        "~/.hermes/cache/scratch/voprosy_blizhe.png")
    h = render(ImageDraw.Draw(Image.new("RGB", (W, 6000), BG)))
    img = Image.new("RGB", (W, h), BG)
    render(ImageDraw.Draw(img))
    img.save(out)
    print(out, W, h)


if __name__ == "__main__":
    main()
