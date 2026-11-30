#!/usr/bin/env python3
"""
Birthday GIF creator
Generates a personalised animated birthday GIF with a colleague's name.
Colours are configurable, e.g. to match a company's brand.

Usage:
    python create_birthday_gif.py "FirstName" output.gif [--size 480] [--primary "#1F6FB2"] [--secondary "#2B2F36"] [--accent "#9CC8EA"]

The GIF shows:
  - gradient background in the primary and secondary colour
  - "Happy Birthday" text bouncing in
  - The person's name appearing with a pulse effect
  - Confetti particles bursting
  - Cake emoji drawn with shapes
"""

import argparse
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
import numpy as np

# Colours (defaults are neutral; override via command-line arguments)
PRIMARY   = (31, 111, 178)   # #1F6FB2
ACCENT    = (156, 200, 234)  # #9CC8EA
SECONDARY = (43, 47, 54)     # #2B2F36
WHITE     = (255, 255, 255)
GOLD      = (255, 200, 60)
CORAL     = (255, 107, 107)


def confetti_colors():
    return [PRIMARY, ACCENT, GOLD, CORAL, (255, 150, 200), (130, 220, 160), WHITE]


def hex_to_rgb(value: str) -> tuple:
    v = value.lstrip("#")
    if len(v) != 6:
        raise argparse.ArgumentTypeError(f"expected a hex colour like #1F6FB2, got {value}")
    return tuple(int(v[i:i + 2], 16) for i in (0, 2, 4))


def get_font(size: int) -> ImageFont.FreeTypeFont:
    """Try to load a nice font, fall back to default."""
    font_paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
    ]
    for fp in font_paths:
        if Path(fp).exists():
            return ImageFont.truetype(fp, size)
    # Fallback: default font (small but works)
    return ImageFont.load_default()


def make_gradient(width: int, height: int, top: tuple, bottom: tuple) -> Image.Image:
    """Create a vertical gradient background."""
    img = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(img)
    for y in range(height):
        r = y / height
        c = tuple(int(top[i] * (1 - r) + bottom[i] * r) for i in range(3))
        draw.line([(0, y), (width, y)], fill=c)
    return img


def ease_out_back(t: float) -> float:
    """Overshoot ease-out for a bouncy entrance."""
    c1 = 1.70158
    c3 = c1 + 1
    return 1 + c3 * pow(t - 1, 3) + c1 * pow(t - 1, 2)


def ease_out_elastic(t: float) -> float:
    """Elastic ease-out for a springy effect."""
    if t == 0 or t == 1:
        return t
    return pow(2, -10 * t) * math.sin((t * 10 - 0.75) * (2 * math.pi) / 3) + 1


def draw_cake(draw: ImageDraw.Draw, cx: int, cy: int, size: int):
    """Draw a simple birthday cake with candle."""
    s = size
    # Cake body
    draw.rectangle([cx - s, cy - int(s * 0.3), cx + s, cy + int(s * 0.7)],
                   fill=CORAL, outline=SECONDARY, width=2)
    # Frosting top
    draw.rectangle([cx - s, cy - int(s * 0.3), cx + s, cy - int(s * 0.05)],
                   fill=(255, 220, 230), outline=SECONDARY, width=2)
    # Candle
    draw.rectangle([cx - 3, cy - int(s * 0.7), cx + 3, cy - int(s * 0.3)],
                   fill=ACCENT, outline=SECONDARY, width=1)
    # Flame
    draw.ellipse([cx - 4, cy - int(s * 0.85), cx + 4, cy - int(s * 0.7)],
                 fill=GOLD)


def draw_confetti_particle(draw: ImageDraw.Draw, x: int, y: int, size: int,
                            color: tuple, shape: str, angle: float):
    """Draw a single confetti particle."""
    if shape == "rect":
        # Small rotated rectangle approximated as polygon
        w, h = size, size // 2
        cos_a, sin_a = math.cos(angle), math.sin(angle)
        corners = [(-w, -h), (w, -h), (w, h), (-w, h)]
        pts = [(x + int(cx * cos_a - cy * sin_a), y + int(cx * sin_a + cy * cos_a))
               for cx, cy in corners]
        draw.polygon(pts, fill=color)
    elif shape == "circle":
        draw.ellipse([x - size, y - size, x + size, y + size], fill=color)
    else:  # star
        pts = []
        for i in range(10):
            a = (i * 36 - 90 + angle * 180 / math.pi) * math.pi / 180
            r = size if i % 2 == 0 else size * 0.4
            pts.append((x + int(r * math.cos(a)), y + int(r * math.sin(a))))
        draw.polygon(pts, fill=color)


class Confetti:
    """Manages confetti particles for the animation."""

    def __init__(self, width: int, height: int, count: int = 40):
        self.particles = []
        for _ in range(count):
            self.particles.append({
                "x": random.randint(0, width),
                "y": random.randint(-height, -10),
                "vx": random.uniform(-2, 2),
                "vy": random.uniform(2, 6),
                "size": random.randint(3, 7),
                "color": random.choice(confetti_colors()),
                "shape": random.choice(["rect", "circle", "star"]),
                "angle": random.uniform(0, math.pi * 2),
                "spin": random.uniform(-0.1, 0.1),
            })

    def update(self):
        for p in self.particles:
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            p["vy"] += 0.1  # gravity
            p["angle"] += p["spin"]

    def draw(self, draw_ctx: ImageDraw.Draw):
        for p in self.particles:
            if 0 <= p["y"] <= 600:
                draw_confetti_particle(draw_ctx, int(p["x"]), int(p["y"]),
                                       p["size"], p["color"], p["shape"], p["angle"])


def create_birthday_gif(name: str, output_path: str, size: int = 480, fps: int = 15):
    """
    Create a personalised birthday GIF.

    Args:
        name: The person's first name
        output_path: Where to save the GIF
        size: Width and height in pixels (default 480)
        fps: Frames per second
    """
    W, H = size, size
    total_frames = fps * 3  # 3-second animation
    frames = []

    # Fonts
    title_size = max(12, size // 10)
    name_size = max(16, size // 7)
    font_title = get_font(title_size)
    font_name = get_font(name_size)

    # Confetti
    confetti = Confetti(W, H, count=50)

    # Pre-calculate text sizes
    dummy = Image.new("RGB", (1, 1))
    dd = ImageDraw.Draw(dummy)
    title_text = "Happy Birthday"
    title_bbox = dd.textbbox((0, 0), title_text, font=font_title)
    title_w = title_bbox[2] - title_bbox[0]
    title_h = title_bbox[3] - title_bbox[1]

    name_bbox = dd.textbbox((0, 0), name, font=font_name)
    name_w = name_bbox[2] - name_bbox[0]
    name_h = name_bbox[3] - name_bbox[1]

    # Animation phases (as fraction of total frames)
    phase_title_in = 0.15    # Title bounces in (faster)
    phase_name_in = 0.35     # Name appears (earlier)
    phase_settle = 0.55      # Everything settled, confetti falls
    cake_size = size // 12

    for i in range(total_frames):
        t = i / total_frames  # 0.0 → 1.0

        # Background: gradient from PRIMARY to SECONDARY
        frame = make_gradient(W, H, PRIMARY, SECONDARY)
        draw = ImageDraw.Draw(frame)

        # ── Confetti (starts early, falls throughout) ──
        if t > 0.15:
            confetti.update()
            confetti.draw(draw)

        # ── Title: "Happy Birthday" ──
        title_y_target = int(H * 0.22)
        if t < phase_title_in:
            # Bounce in from top
            progress = t / phase_title_in
            eased = ease_out_back(min(1.0, progress))
            title_y = int(-title_h + eased * (title_y_target + title_h))
        else:
            title_y = title_y_target
            # Gentle float
            title_y += int(3 * math.sin(t * 8 * math.pi))

        title_x = (W - title_w) // 2
        # Shadow
        draw.text((title_x + 2, title_y + 2), title_text, fill=(0, 0, 0, 80), font=font_title)
        # Main text
        draw.text((title_x, title_y), title_text, fill=WHITE, font=font_title)

        # ── Name ──
        name_y_target = int(H * 0.42)
        if t < phase_title_in:
            # Hidden
            pass
        elif t < phase_name_in:
            # Scale in with elastic effect
            progress = (t - phase_title_in) / (phase_name_in - phase_title_in)
            eased = ease_out_elastic(min(1.0, progress))
            # Fade from 0 to full by scaling font (approximate with alpha)
            name_x = (W - name_w) // 2
            name_y = name_y_target + int(20 * (1 - eased))
            alpha = min(255, int(255 * progress * 1.5))
            draw.text((name_x + 2, name_y + 2), name, fill=(0, 0, 0, min(80, alpha)), font=font_name)
            draw.text((name_x, name_y), name, fill=(*GOLD, alpha)[:3], font=font_name)
        else:
            # Settled with gentle pulse
            pulse = 1.0 + 0.02 * math.sin(t * 6 * math.pi)
            name_x = (W - name_w) // 2
            name_y = name_y_target + int(2 * math.sin(t * 4 * math.pi))
            draw.text((name_x + 2, name_y + 2), name, fill=(0, 0, 0, 80), font=font_name)
            draw.text((name_x, name_y), name, fill=GOLD, font=font_name)

        # ── Cake (appears after name) ──
        if t > phase_name_in:
            cake_progress = min(1.0, (t - phase_name_in) / 0.15)
            cake_y = int(H * 0.68 + 30 * (1 - ease_out_back(cake_progress)))
            draw_cake(draw, W // 2, cake_y, cake_size)

        # ── Decorative stars ──
        if t > phase_settle:
            star_t = t - phase_settle
            for si in range(5):
                sx = int(W * (0.15 + si * 0.18))
                sy = int(H * 0.85 + 8 * math.sin(star_t * 4 * math.pi + si))
                star_size = 4 + si % 3
                color = confetti_colors()[si % len(confetti_colors())]
                pts = []
                for pi in range(10):
                    a = (pi * 36 - 90) * math.pi / 180 + star_t * 2
                    r = star_size if pi % 2 == 0 else star_size * 0.4
                    pts.append((sx + int(r * math.cos(a)), sy + int(r * math.sin(a))))
                draw.polygon(pts, fill=color)

        frames.append(frame)

    # ── Build GIF ──
    import imageio.v3 as imageio
    np_frames = [np.array(f) for f in frames]
    imageio.imwrite(output_path, np_frames, duration=1000 / fps, loop=0)
    file_size = Path(output_path).stat().st_size / 1024
    info = {"path": output_path, "size_kb": file_size, "frame_count": len(frames)}
    print(f"✓ GIF created: {output_path} ({file_size:.1f} KB, {len(frames)} frames)")


    return info


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Create a personalised birthday GIF")
    parser.add_argument("name", help="Preferred first name")
    parser.add_argument("output", help="Output GIF path")
    parser.add_argument("--size", type=int, default=480, help="GIF size in pixels (default: 480)")
    parser.add_argument("--fps", type=int, default=15, help="Frames per second (default: 15)")
    parser.add_argument("--primary", type=hex_to_rgb, help="Gradient top colour, hex (default #1F6FB2)")
    parser.add_argument("--secondary", type=hex_to_rgb, help="Gradient bottom colour, hex (default #2B2F36)")
    parser.add_argument("--accent", type=hex_to_rgb, help="Light accent colour, hex (default #9CC8EA)")
    args = parser.parse_args()
    if args.primary:
        PRIMARY = args.primary
    if args.secondary:
        SECONDARY = args.secondary
    if args.accent:
        ACCENT = args.accent

    create_birthday_gif(args.name, args.output, args.size, args.fps)
