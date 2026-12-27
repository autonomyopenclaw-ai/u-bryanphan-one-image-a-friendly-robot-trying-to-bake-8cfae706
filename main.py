#!/usr/bin/env python3
"""Generate a 1024x1024 image of a tiny earnest kitchen robot
dusted in flour, proudly holding a hilariously lopsided sourdough loaf.
"""
import os
import math
import random

from PIL import Image, ImageDraw, ImageFilter

WIDTH = 1024
HEIGHT = 1024

def draw_flour_on_body(img, cx, cy, r, seed=1):
    """Lightly dust flour on the robot's rounded surfaces."""
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    rng = random.Random(seed)
    for _ in range(45):
        px = cx + rng.randint(-r, r)
        py = cy + rng.randint(-r // 2, r // 2)
        pr = rng.randint(3, 9)
        a = rng.randint(50, 140)
        d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(255, 255, 255, a))
    img.paste(Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB"), (0, 0))
    return img


def draw_flour_sack(img):
    """A little flour sack beside the robot on the counter."""
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    cx = WIDTH // 2
    cy = int(HEIGHT * 0.80)
    d.rounded_rectangle([cx - 80, cy - 40, cx + 80, cy + 55], radius=20, fill=(250, 250, 240), outline=(200, 200, 190), width=4)
    d.line([(cx - 60, cy - 5), (cx + 60, cy - 5)], fill=(200, 200, 190), width=5)
    d.text((cx - 40, cy - 22), "FLOUR", fill=(120, 120, 110))
    img.paste(Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB"), (0, 0))
    return img


def build_background():
    """Warm cozy kitchen background with a soft vignette."""
    img = Image.new("RGB", (WIDTH, HEIGHT), (245, 230, 210))
    draw = ImageDraw.Draw(img)

    # Warm wall gradient
    for y in range(HEIGHT):
        t = y / HEIGHT
        r = int(248 - 30 * t)
        g = int(236 - 44 * t)
        b = int(222 - 60 * t)
        draw.line([(0, y), (WIDTH, y)], fill=(r, g, b))

    # Wooden countertop at the bottom third
    counter_y = int(HEIGHT * 0.68)
    for y in range(counter_y, HEIGHT):
        t = (y - counter_y) / (HEIGHT - counter_y)
        r = int(190 - 30 * t)
        g = int(150 - 25 * t)
        b = int(110 - 20 * t)
        draw.line([(0, y), (WIDTH, y)], fill=(r, g, b))

    # Wood grain lines on the counter
    rng = random.Random(42)
    for i in range(14):
        x = rng.randint(0, WIDTH)
        w = rng.randint(2, 5)
        shade = rng.randint(-20, 10)
        color = (190 + shade, 150 + shade, 110 + shade)
        draw.line([(x, counter_y), (x, HEIGHT)], fill=color, width=w)

    # Wall tiles above the counter
    tile_size = 64
    for ty in range(0, counter_y, tile_size):
        for tx in range(0, WIDTH, tile_size):
            if (tx // tile_size + ty // tile_size) % 2 == 0:
                draw.rectangle(
                    [tx, ty, tx + tile_size - 1, min(ty + tile_size - 1, counter_y - 1)],
                    fill=(240, 226, 208),
                )

    return img

def draw_robot(img):
    """Draw the tiny earnest kitchen robot, centered, dusted with flour."""
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)

    cx = WIDTH // 2
    body_cy = int(HEIGHT * 0.56)
    body_w = 240
    body_h = 260

    # Antenna
    d.line([(cx, body_cy - body_h // 2 - 10), (cx, body_cy - body_h // 2 - 60)], fill=(120, 130, 140), width=8)
    d.ellipse([cx - 14, body_cy - body_h // 2 - 88, cx + 14, body_cy - body_h // 2 - 60], fill=(255, 140, 60))

    # Head: rounded rectangle with soft edges
    head_w = 180
    head_h = 130
    head_y = body_cy - body_h // 2 - 10
    d.rounded_rectangle(
        [cx - head_w // 2, head_y - head_h, cx + head_w // 2, head_y],
        radius=40, fill=(210, 220, 230), outline=(150, 160, 170), width=4,
    )

    # Eyes: big round LED eyes
    eye_y = head_y - head_h // 2
    eye_dx = 38
    eye_r = 22
    for ex in (cx - eye_dx, cx + eye_dx):
        d.ellipse([ex - eye_r, eye_y - eye_r, ex + eye_r, eye_y + eye_r], fill=(60, 90, 220))
        # eye shine
        d.ellipse([ex - eye_r // 3, eye_y - eye_r // 2, ex + eye_r // 6, eye_y - eye_r // 6], fill=(255, 255, 255))

    # Smile
    smile_y = head_y - head_h // 4
    d.arc([cx - 28, smile_y - 14, cx + 28, smile_y + 14], start=20, end=160, fill=(70, 80, 95), width=5)

    # Blush / cheek panels (warm to feel earnest)
    for ex in (cx - eye_dx - 30, cx + eye_dx + 6):
        d.ellipse([ex, eye_y + 4, ex + 24, eye_y + 20], fill=(255, 170, 150, 120))

    # Body: rounded rectangle
    d.rounded_rectangle(
        [cx - body_w // 2, body_cy - body_h // 2, cx + body_w // 2, body_cy + body_h // 2],
        radius=50, fill=(225, 232, 238), outline=(150, 160, 170), width=4,
    )

    # Chest panel / oven door
    d.rounded_rectangle(
        [cx - 70, body_cy - 30, cx + 70, body_cy + 80],
        radius=20, fill=(255, 200, 120), outline=(150, 160, 170), width=4,
    )
    # Little window on the chest with a tiny loaf inside
    d.rounded_rectangle(
        [cx - 44, body_cy - 10, cx + 44, body_cy + 60],
        radius=14, fill=(255, 240, 210), outline=(200, 140, 80), width=3,
    )
    d.ellipse([cx - 24, body_cy + 14, cx + 24, body_cy + 46], fill=(220, 160, 100))

    # Arms: reaching forward holding the loaf
    arm_y = body_cy - 10
    d.line([(cx - body_w // 2, arm_y), (cx - 130, arm_y + 50)], fill=(190, 200, 210), width=26)
    d.line([(cx + body_w // 2, arm_y), (cx + 130, arm_y + 50)], fill=(190, 200, 210), width=26)
    # hands
    d.ellipse([cx - 146, arm_y + 38, cx - 114, arm_y + 70], fill=(210, 220, 230), outline=(150, 160, 170), width=3)
    d.ellipse([cx + 114, arm_y + 38, cx + 146, arm_y + 70], fill=(210, 220, 230), outline=(150, 160, 170), width=3)

    # Legs / base
    d.rounded_rectangle(
        [cx - 90, body_cy + body_h // 2 - 6, cx + 90, body_cy + body_h // 2 + 34],
        radius=18, fill=(170, 180, 190),
    )

    img.paste(Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB"), (0, 0))
    return img

def draw_bread(img):
    """Draw the hilariously lopsided sourdough loaf held in front of the robot."""
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)

    cx = WIDTH // 2
    loaf_cy = int(HEIGHT * 0.70)

    # Lopsided loaf: big bulging blob, tilted, one side sagging
    pts = []
    rng = random.Random(7)
    n = 40
    for i in range(n):
        ang = 2 * math.pi * i / n
        # asymmetric radii make it lopsided
        base_r = 150
        rx = base_r * (1.0 + 0.28 * math.sin(ang * 1.5) - 0.10 * math.cos(ang * 2))
        ry = base_r * 0.72 * (1.0 + 0.22 * math.cos(ang * 1.2) + 0.08 * math.sin(ang * 3))
        x = cx + rx * math.cos(ang) + 20 * math.sin(ang)
        y = loaf_cy + ry * math.sin(ang) + 14 * math.cos(ang * 2)
        pts.append((x, y))

    # Crust
    d.polygon(pts, fill=(225, 175, 110))
    # Darker crust outline
    d.line(pts + [pts[0]], fill=(180, 125, 70), width=8, joint="curve")

    # Scoring marks (sourdough slashes), deliberately wonky
    for k in range(4):
        x0 = cx - 90 + k * 50
        y0 = loaf_cy - 40 + (k % 2) * 22
        x1 = x0 + 60 + (k - 1.5) * 8
        y1 = y0 + 28 + (k % 2) * 14
        d.line([(x0, y0), (x1, y1)], fill=(170, 110, 60), width=7)

    # A drip of dough sagging off one side
    d.ellipse([cx + 96, loaf_cy + 20, cx + 150, loaf_cy + 64], fill=(230, 185, 125))

    # Flour dusting on top of the loaf
    rng2 = random.Random(99)
    for _ in range(60):
        px = cx + rng2.randint(-120, 130)
        py = loaf_cy - 60 + rng2.randint(-30, 30)
        pr = rng2.randint(2, 6)
        d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(255, 255, 255, 180))

    img.paste(Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB"), (0, 0))
    return img

def add_flour_cloud(img):
    """Add a flour-dust cloud around the robot and soft flour on the counter."""
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    rng = random.Random(1234)

    # Puffs of flour around the robot's head and shoulders
    for _ in range(140):
        px = WIDTH // 2 + rng.randint(-260, 260)
        py = int(HEIGHT * 0.38) + rng.randint(-140, 160)
        pr = rng.randint(6, 26)
        a = rng.randint(30, 110)
        d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(255, 255, 255, a))

    # Flour drifts on the counter
    for _ in range(200):
        px = rng.randint(0, WIDTH)
        py = int(HEIGHT * 0.74) + rng.randint(0, 120)
        pr = rng.randint(2, 8)
        a = rng.randint(60, 160)
        d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(255, 255, 255, a))

    img.paste(Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB"), (0, 0))
    return img

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    img = build_background()
    img = draw_robot(img)
    draw_flour_on_body(img, WIDTH // 2, int(HEIGHT * 0.56), 260, seed=1)
    draw_flour_on_body(img, WIDTH // 2, int(HEIGHT * 0.38) - 40, 180, seed=2)
    img = draw_bread(img)
    img = add_flour_cloud(img)
    img = draw_flour_sack(img)

    out_path = os.path.join(out_dir, "entry.png")
    img.save(out_path, "PNG", optimize=True)
    print(f"image written to {out_path}")

if __name__ == "__main__":
    main()
