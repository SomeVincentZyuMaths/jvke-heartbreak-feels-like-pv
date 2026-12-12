# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["numpy>=2,<3", "Pillow>=11.2,<13"]
# ///
"""Build three 16:9 Bilibili covers using the original painting and the V1 recording."""
from io import BytesIO
import os
from pathlib import Path
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "output/v1/covers"
MASTER = OUTPUT.parent / "JVKE - this is what heartbreak feels like (V1 1080p60).mp4"
FONTS = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
SIZE = W, H = (1920, 1080)
PAPER = "#fff1d4"
GOLD = "#ffbc85"
RED = "#b42119"
WINE = "#471216"
SERIF = "georgia.ttf"
ITALIC = "georgiai.ttf"
CHINESE = "NotoSerifSC-VF.ttf"
Y, X = np.ogrid[:H, :W]


def title(canvas, xy, text, size, color=PAPER, face=SERIF, anchor="lt"):
    font = ImageFont.truetype(str(FONTS / face), size)
    if face == CHINESE:
        font.set_variation_by_axes([705])
    ImageDraw.Draw(canvas).text(xy, text, fill=color, font=font, anchor=anchor)


def image(values):
    return Image.fromarray(np.clip(values, 0, 255).astype("uint8"))


def painting(art, area):
    return art.crop(area).resize(SIZE, Image.Resampling.LANCZOS)


def branches(art):
    canvas = painting(art, (0, 1100, 1952, 2198))
    shade = .06+.94*np.clip((X-965)/565, 0, 1)
    shade = np.maximum(shade, .7*np.clip((225-Y)/190, 0, 1))
    canvas = image(np.asarray(canvas)*shade[..., None] + (1-shade[..., None])*[66, 9, 12])
    title(canvas, (101, 136), "J V K E", 76, GOLD)
    title(canvas, (100, 323), "this is what", 101)
    title(canvas, (88, 450), "heartbreak", 236, PAPER, ITALIC)
    title(canvas, (103, 687), "feels like", 103)
    ImageDraw.Draw(canvas).line((106, 880, 313, 880), fill=GOLD, width=4)
    title(canvas, (103, 925), "绯红编曲谱", 56, GOLD, CHINESE)
    return canvas


def refrain(art, master=MASTER, branch=None):
    data = subprocess.check_output([
        "ffmpeg", "-nostdin", "-v", "error", "-ss", "58.9", "-threads", "1", "-i", str(master),
        "-frames:v", "1", "-filter_threads", "1", "-threads", "1", "-f", "image2pipe", "-vcodec", "png", "-",
    ])
    frame = Image.open(BytesIO(data)).convert("RGB")
    if branch is None:
        left = painting(art, (686, 32, 2846, 1247))
    else:
        left = Image.new("RGB", SIZE, WINE)
        left.paste(branch.resize((1140, 1140), Image.Resampling.LANCZOS), (0, -28))
    right = painting(art, (0, 1340, 1816, 2362))
    blend_width = 580 if branch is not None else 900
    mask = image(np.broadcast_to(np.clip((X-540)/blend_width, 0, 1), (H,W))*255)
    canvas = Image.composite(right, left, mask)
    shade = np.clip((np.abs(X-960)-388)/342, 0, 1)*np.clip((680-Y)/190, 0, 1)
    canvas = image(np.asarray(canvas)*(.10+.85*shade[..., None])+[48, 3, 6])
    title(canvas, (960, 64), "J V K E", 68, GOLD, anchor="mt")
    title(canvas, (960, 180), "Guess my lover was a", 81, anchor="mt")
    word = Image.new("L", SIZE)
    title(word, (960, 280), "snake", 333, 255, ITALIC, "mt")
    glow = word.filter(ImageFilter.GaussianBlur(36)).point(lambda a: int(a*.43))
    canvas.paste("#4dff39", (0,0,W,H), glow)
    canvas.paste("#82ff63", (0,0,W,H), word)
    title(canvas, (960, 604), "this is what heartbreak feels like", 57, anchor="mt")
    piano = frame.crop((276, 489, 1316, 645)).resize((W, 288), Image.Resampling.LANCZOS)
    bars = frame.crop((272, 804, 1824, 982)).resize((W, 226), Image.Resampling.LANCZOS)
    pixels = np.asarray(canvas, dtype="f").copy()
    fade = np.clip(np.minimum(Y-695, 933-Y)/56, 0, 1)
    pixels[703:991] += np.maximum(np.asarray(piano, dtype="f")-[51,16,13],0)*fade[703:991,:,None]
    pixels[-226:] += np.maximum(np.asarray(bars, dtype="f")-[44,12,12],0)*1.19
    return image(pixels)


def torn_heart(art, crop=(68, 1190, 2020, 2288)):
    canvas = Image.new("RGB", SIZE, "#f6e8cc")
    # Cut an asymmetric lightning tear through two halves of the floral heart.
    theta = np.linspace(0, 2*np.pi, 1300)
    x = 1392 + 440*np.sin(theta)**3
    y = 473 - 28*(13*np.cos(theta)-5*np.cos(2*theta)-2*np.cos(3*theta)-np.cos(4*theta))
    shape = Image.new("L", SIZE)
    ImageDraw.Draw(shape).polygon(list(zip(x,y)), fill=255)
    edge = np.interp(Y, [0, 290, 414, 519, 625, 716, 959, 1080],
                     [1372, 1362, 1262, 1348, 1214, 1300, 1392, 1440])
    rough = np.random.default_rng(110).normal(0, 3.5, (H,1))
    gap = np.abs(X-edge-rough) < (8 + .032*np.abs(Y-880))
    mask = image(np.where(gap, 0, np.asarray(shape))).filter(ImageFilter.GaussianBlur(.68))
    floral = painting(art, crop)
    shadow = mask.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v*.35))
    canvas.paste(WINE, (6,15,W+6,H+15), shadow)
    canvas.paste(floral, mask=mask)
    title(canvas, (100, 104), "J V K E", 81, RED)
    title(canvas, (906, 141), "110 BPM    /    4/4", 34, WINE, anchor="rt")
    pen = ImageDraw.Draw(canvas)
    pen.line((100,221,908,221), WINE, width=3)
    title(canvas, (99, 316), "this is what", 123, WINE)
    title(canvas, (84, 479), "heartbreak", 160, RED, ITALIC)
    title(canvas, (102, 674), "feels like", 130, WINE)
    pen.line((100,850,908,850), WINE, width=3)
    title(canvas, (102, 902), "绯红编曲谱", 59, RED, CHINESE)
    return canvas


def main(artwork=ROOT/"cover/heartbreak.jpg", master=MASTER, branch_path=None):
    # Artwork crops use coordinates on the 3000px original cover.
    art = Image.open(artwork).convert("RGB")
    if art.size != (3000, 3000):
        art = art.resize((3000, 3000), Image.Resampling.LANCZOS)
    branch = Image.open(branch_path).convert("RGB") if branch_path else None
    output = master.parent / "covers"
    previews = ROOT / "docs/covers"
    output.mkdir(parents=True, exist_ok=True)
    previews.mkdir(parents=True, exist_ok=True)
    # Place the snake's entire head on the right of the torn edge.
    heart = torn_heart(art, (0, 1180, 1856, 2224)) if branch is not None else torn_heart(art)
    designs = [("01-vermilion", branches(art)), ("02-snake", refrain(art, master, branch)),
               ("03-torn-heart", heart)]
    for name, design in designs:
        noise = np.random.default_rng(110).normal(0, 2.2, (H,W,1))
        canvas = image(np.asarray(design)+noise)
        canvas.save(output / f"{name}.jpg", quality=94, subsampling=0, optimize=True)
        preview = canvas.resize((720,405), Image.Resampling.LANCZOS)
        preview.save(previews / f"{name}.jpg", quality=90, optimize=True)


if __name__ == "__main__":
    main()
