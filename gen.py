#!/usr/bin/env python3
"""Generate entry.png for news-image-20261127: one day of world news,
Friday 27 November 2026, as a single 1024x1024 image.
Deterministic: fixed seed, no timestamps, no randomness in output.
Drawn with PIL + DejaVu Sans Bold only.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def star(d, cx, cy, r, color, rot=-math.pi / 2):
    pts = []
    for i in range(10):
        ang = rot + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=color)


def burst(d, cx, cy, r1, r2, n, color):
    pts = []
    for i in range(n * 2):
        ang = i * math.pi / n
        rr = r1 if i % 2 == 0 else r2
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=color)


def panel(d, x, y, w, h, bg, headline, caption, art, fg="white", cap_fg=None):
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=bg)
    art_h = int(h * 0.52)
    art(d, x, y, w, art_h)
    cap_fg = cap_fg or fg
    # headline, wrapped, bold
    hf = font(25)
    lines = wrap(d, headline, hf, w - 24)
    ty = y + art_h + 8
    for ln in lines[:2]:
        d.text((x + 12, ty), ln, font=hf, fill=fg)
        ty += 30
    # caption, wrapped, regular
    cf = font(19, bold=False)
    for ln in wrap(d, caption, cf, w - 24)[:3]:
        d.text((x + 12, ty + 2), ln, font=cf, fill=cap_fg)
        ty += 24


# ---- artwork functions (each draws inside its panel's top area) ----
def art_eu(d, x, y, w, h):
    cx, cy = x + w // 2, y + h // 2 + 6
    d.ellipse([cx - 62, cy - 62, cx + 62, cy + 62], fill="#1d4e89",
              outline="#f2b705", width=4)
    for i in range(12):
        ang = -math.pi / 2 + i * math.pi / 6
        star(d, cx + 44 * math.cos(ang), cy + 44 * math.sin(ang), 9,
             "#f2b705")
    # crack through the circle: no deal
    d.line([cx - 62, cy - 20, cx - 10, cy + 5, cx + 8, cy - 12, cx + 62,
            cy + 18], fill="#f2b705", width=5)


def art_drones(d, x, y, w, h):
    cx, cy = x + w // 2, y + h // 2
    burst(d, cx + 70, cy - 18, 34, 16, 8, "#ff8c1a")
    burst(d, cx + 70, cy - 18, 18, 9, 8, "#ffd23f")
    for dx, dy in [(-70, -25), (-20, 18), (15, -38)]:
        px, py = cx + dx, cy + dy
        d.ellipse([px - 18, py - 7, px + 18, py + 7], fill="#4a5568",
                  outline="#c9d1d9", width=2)
        d.ellipse([px + 10, py - 3, px + 16, py + 3], fill="#ff4d4d")
        d.line([px - 24, py - 12, px + 24, py - 12], fill="#8b95a1", width=3)
        d.line([px - 24, py + 12, px + 24, py + 12], fill="#8b95a1", width=3)


def art_blackout(d, x, y, w, h):
    cx, cy = x + w // 2, y + h // 2
    # house silhouette, windows dark
    d.polygon([(cx - 62, cy + 10), (cx, cy - 38), (cx + 62, cy + 10)],
              fill="#0d0d0d")
    d.rectangle([cx - 52, cy + 10, cx + 52, cy + 52], fill="#0d0d0d")
    d.rectangle([cx - 34, cy + 18, cx - 12, cy + 36], fill="#2b2b2b")
    d.rectangle([cx + 12, cy + 18, cx + 34, cy + 36], fill="#2b2b2b")
    # lightning bolt
    bolt = [(cx + 66, cy - 52), (cx + 40, cy + 2), (cx + 54, cy + 2),
            (cx + 34, cy + 52), (cx + 62, cy - 4), (cx + 48, cy - 4)]
    d.polygon(bolt, fill="#ffd23f")


def art_refinery(d, x, y, w, h):
    cx, cy = x + w // 2, y + h // 2
    # towers
    for tx, th in [(cx - 78, 62), (cx - 40, 84), (cx + 6, 70),
                   (cx + 48, 52)]:
        d.rectangle([tx, cy + 52 - th, tx + 30, cy + 52], fill="#3d3d3d")
        d.rectangle([tx + 10, cy + 52 - th - 16, tx + 20, cy + 52 - th],
                    fill="#3d3d3d")
    # flame
    flame = [(cx + 63, cy - 52), (cx + 84, cy - 6), (cx + 74, cy - 18),
             (cx + 92, cy + 20), (cx + 63, cy + 34), (cx + 44, cy + 6)]
    d.polygon(flame, fill="#ffd23f")
    d.polygon([(cx + 66, cy - 20), (cx + 78, cy + 6), (cx + 70, cy - 2),
               (cx + 80, cy + 22), (cx + 62, cy + 26), (cx + 56, cy + 4)],
              fill="#ff6b1a")


def art_nz(d, x, y, w, h):
    cx, cy = x + w // 2, y + h // 2
    # parliament building
    d.rectangle([cx - 70, cy - 34, cx + 70, cy + 52], fill="#f5f0e6")
    d.polygon([(cx - 80, cy - 34), (cx, cy - 58), (cx + 80, cy - 34)],
              fill="#f5f0e6")
    for i in range(5):
        px = cx - 56 + i * 28
        d.rectangle([px, cy - 24, px + 12, cy + 52], fill="#0b3d2e")
    d.rectangle([cx - 70, cy + 40, cx + 70, cy + 52], fill="#0b3d2e")
    # a tied house: two equal gold seat blocks under the roof line
    d.rectangle([cx - 46, cy - 30, cx - 8, cy - 18], fill="#f2b705")
    d.rectangle([cx + 8, cy - 30, cx + 46, cy - 18], fill="#f2b705")


def art_cloud(d, x, y, w, h):
    cx, cy = x + w // 2, y + h // 2
    d.ellipse([cx - 78, cy - 22, cx - 18, cy + 38], fill="#7d8aa0")
    d.ellipse([cx - 44, cy - 48, cx + 28, cy + 38], fill="#7d8aa0")
    d.ellipse([cx + 6, cy - 22, cx + 78, cy + 38], fill="#7d8aa0")
    d.rectangle([cx - 78, cy + 8, cx + 78, cy + 38], fill="#7d8aa0")
    # broken padlock
    d.rectangle([cx - 16, cy + 2, cx + 16, cy + 30], fill="#d90429")
    d.arc([cx - 12, cy - 16, cx + 12, cy + 8], 180, 330, fill="#d90429",
          width=5)
    d.rectangle([cx - 2, cy + 10, cx + 2, cy + 22], fill="white")


def art_ebola(d, x, y, w, h):
    cx, cy = x + w // 2, y + h // 2
    for i in range(12):
        ang = i * math.pi / 6
        x1 = cx + 34 * math.cos(ang)
        y1 = cy + 34 * math.sin(ang)
        x2 = cx + 52 * math.cos(ang)
        y2 = cy + 52 * math.sin(ang)
        d.line([x1, y1, x2, y2], fill="#c1121f", width=5)
        d.ellipse([x2 - 6, y2 - 6, x2 + 6, y2 + 6], fill="#c1121f")
    d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill="#c1121f")
    d.ellipse([cx - 20, cy - 14, cx - 6, cy + 0], fill="#e5383b")
    d.ellipse([cx + 4, cy + 6, cx + 18, cy + 20], fill="#e5383b")


def main():
    img = Image.new("RGB", (W, H), "#f7f3ea")
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 148], fill="#12284b")
    d.rectangle([0, 148, W, 156], fill="#f2b705")
    title = "THE WORLD IN ONE DAY"
    tf = font(56)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 18), title, font=tf, fill="white")
    date = "FRIDAY, 27 NOVEMBER 2026"
    df = font(38)
    dw = d.textlength(date, font=df)
    d.text(((W - dw) / 2, 88), date, font=df, fill="#f2b705")

    # ---- lead panel: EU summit ----
    lx, ly, lw, lh = 20, 172, 984, 236
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=14, fill="#1d4e89")
    # art on the left
    art_eu(d, lx, ly, 240, lh)
    d.line([lx + 250, ly + 20, lx + 250, ly + lh - 20], fill="#f2b705",
           width=3)
    tx = lx + 272
    hf = font(40)
    for i, ln in enumerate(wrap(d, "EU SUMMIT ENDS IN DEADLOCK", hf, lw - 300)):
        d.text((tx, ly + 26 + i * 48), ln, font=hf, fill="white")
    cf = font(25, bold=False)
    ty = ly + 132
    for ln in wrap(d, "No budget deal. No €45bn loan for Ukraine "
                      "after 12+ hours of talks in Brussels.",
                   cf, lw - 300):
        d.text((tx, ty), ln, font=cf, fill="#dbe7f5")
        ty += 32

    # ---- six smaller panels, 3 x 2 ----
    pw, ph, gap = 318, 268, 15
    y0 = 424
    panels = [
        ("#1a1a2e", "155 DRONES OVER UKRAINE",
         "Russia launches 155 drones; Ukraine downs 110. 1 killed.",
         art_drones, "white"),
        ("#232323", "THANKSGIVING BLACKOUT",
         "Storm cuts power to nearly 1 million people in the US.",
         art_blackout, "white"),
        ("#b3401f", "STRIKE ON SAUDI REFINERY",
         "Houthi missile hits Aramco's Jazan plant; 1 worker killed.",
         art_refinery, "white"),
        ("#0b3d2e", "NEW ZEALAND HUNG PARLIAMENT",
         "Coalition holds 65 of 130 seats; 7-seat party decides.",
         art_nz, "white"),
        ("#e8eef5", "US AIR FORCE CLOUD HACKED",
         "Hackers breach the Air Force's Cloud One service.",
         art_cloud, "#12284b"),
        ("#fdecea", "EBOLA PASSES 12,000",
         "Congo outbreak: 12,021 cases, 5,904 deaths.",
         art_ebola, "#7f1d1d"),
    ]
    for i, (bg, head, cap, art, fg) in enumerate(panels):
        row, col = divmod(i, 3)
        x = 20 + col * (pw + gap)
        y = y0 + row * (ph + gap)
        panel(d, x, y, pw, ph, bg, head, cap, art, fg=fg)

    # ---- footer ----
    ff = font(17, bold=False)
    foot = "All stories as reported on 27 November 2026  •  Brent crude about $97.71 a barrel"
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, 990), foot, font=ff, fill="#5a5348")

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
