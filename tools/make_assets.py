#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Mirrors the real UI: dark glass dashboard, lime accent #d4f542, hero of
clickable road stripes (flow saturation bar + dashed centre line) and an
alerts panel.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = (212, 245, 66)
SEGMENTS = [  # name, km range, saturation, status colour (demo data)
    ("North Gate", "km 0-18", 0.56, ACCENT),
    ("River Bridge", "km 18-34", 0.76, (250, 204, 21)),
    ("Central Interchange", "km 34-47", 1.08, (248, 113, 113)),
    ("Hill Climb", "km 47-72", 0.81, (251, 146, 60)),
    ("Coastal Straight", "km 72-105", 0.50, ACCENT),
    ("Port Access", "km 105-121", 1.20, (248, 113, 113)),
]
ALERTS = [("Incidents · Port Access", "critical", (248, 113, 113)),
          ("Congestion · Port Access", "high", (251, 146, 60)),
          ("Poor pavement · Hill Climb", "high", (251, 146, 60)),
          ("Very low speed · Port Access", "high", (251, 146, 60)),
          ("Congestion · Central Interchange", "high", (251, 146, 60))]


def font(size, bold=False):
    path = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    return ImageFont.truetype(path, size) if os.path.exists(path) else ImageFont.load_default()


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (8, 13, 7))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(8 + int(6 * y / H), 13 + int(10 * y / H), 7 + int(4 * y / H)))
    d.ellipse([760, -260, 1340, 300], fill=ACCENT + (46,))
    d.ellipse([-240, 460, 320, 920], fill=(45, 90, 40, 90))
    # top bar + language pills
    d.rounded_rectangle([48, 32, 520, 88], 28, fill=(255, 255, 255, 18), outline=(255, 255, 255, 45))
    d.text((72, 46), "ARA 1070 · Road Monitor", font=font(25, True), fill=(242, 248, 228))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 32, x + 60, 88], 28, fill=ACCENT if i == 0 else (255, 255, 255, 20))
        d.text((x + 15, 48), lab, font=font(20, True), fill=(22, 36, 10) if i == 0 else (230, 245, 200))
    d.text((52, 108), "Road segments · alerts", font=font(31, True), fill=(244, 255, 214))
    # KPI chips
    for i, (lab, val) in enumerate([("SEGMENTS", "6"), ("TOTAL KM", "121"), ("SATURATION", "0.76"),
                                     ("WORST", "Port Access"), ("ALERTS", "12")]):
        x = 48 + i * 224
        d.rounded_rectangle([x, 158, x + 208, 238], 22, fill=(255, 255, 255, 16), outline=(255, 255, 255, 42))
        d.text((x + 18, 170), lab, font=font(15, True), fill=ACCENT)
        d.text((x + 18, 194), val, font=font(25, True), fill=(255, 255, 255))
    # hero: road stripes
    d.rounded_rectangle([48, 262, 740, 706], 30, fill=(255, 255, 255, 14), outline=(255, 255, 255, 46), width=2)
    for i, (name, km, sat, col) in enumerate(SEGMENTS):
        y = 286 + i * 70
        sel = i == 5
        d.rounded_rectangle([72, y, 716, y + 58], 15, fill=(24, 32, 21, 235),
                            outline=ACCENT if sel else (255, 255, 255, 40), width=3 if sel else 1)
        d.rectangle([72, y + 6, 80, y + 52], fill=col)
        d.text((96, y + 8), name, font=font(19, True), fill=(242, 248, 228))
        d.text((470, y + 10), f"{km} · sat {sat:.2f}", font=font(16), fill=(196, 216, 168))
        d.rounded_rectangle([96, y + 38, 560, y + 48], 5, fill=(255, 255, 255, 32))
        d.rounded_rectangle([96, y + 38, 96 + 464 * min(1.0, sat / 1.4) * (0.9 + 0.1 * t), y + 48], 5, fill=col)
        for x in range(580, 700, 42):  # dashed centre line
            d.rectangle([x, y + 40, x + 24, y + 45], fill=(248, 255, 216, 200))
    # moving car dot along the selected stripe
    cx = 110 + int(560 * t)
    d.ellipse([cx - 11, 286 + 5 * 70 + 8, cx + 11, 286 + 5 * 70 + 30], fill=ACCENT, outline=(255, 255, 255), width=3)
    # alerts panel
    d.rounded_rectangle([764, 262, 1152, 706], 30, fill=(255, 255, 255, 14), outline=(255, 255, 255, 46), width=2)
    d.text((792, 284), "Alerts panel", font=font(24, True), fill=(244, 255, 214))
    for i, (lab, sev, col) in enumerate(ALERTS):
        y = 332 + i * 72
        d.rounded_rectangle([788, y, 1128, y + 58], 15, fill=(255, 255, 255, 16))
        d.text((806, y + 8), lab, font=font(15, True), fill=(242, 248, 228))
        d.rounded_rectangle([806, y + 32, 806 + 14 + len(sev) * 10, y + 52], 10, fill=col)
        d.text((814, y + 34), sev, font=font(14, True), fill=(22, 36, 10))
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
