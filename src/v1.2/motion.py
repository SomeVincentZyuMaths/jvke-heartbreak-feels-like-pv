"""Build a clean plate and moving matte from the painted snake detail."""
import math
from pathlib import Path

from PIL import Image, ImageFilter
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "cover/v1.1"
PLATE = ROOT / "cover/v1.2/clean-branch.png"
CROP = (412, 550, 924, 1062)
# Peak of the first lift coincides with the first sung "snake".
FIRST_LIFT = 24.06


def layers():
    with Image.open(ART / "restored.png") as original:
        if original.size != (1254, 1254):
            raise ValueError("The snake mask is registered to the 1254px V1.1 painting")
        source = original.crop(CROP).convert("RGB")
    with Image.open(PLATE) as plate:
        clean = plate.convert("RGB").resize(source.size, Image.Resampling.LANCZOS)
    r, g, b = np.asarray(source, dtype=np.float32).transpose(2, 0, 1)
    green = np.minimum(g - .91*r, g - b)
    y, x = np.ogrid[:512, :512]
    head = (x >= 148) & (x < 282) & (y >= 80) & (y < 185)
    body = (x >= 137) & (x < 329) & (y >= 171) & (y < 436)
    mask = Image.fromarray(np.uint8((green > 30) & (g > 77) & (head | body)) * 255)
    # Close the small dark rings on the scales but retain the gaps between coils.
    mask = mask.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))
    mask = mask.filter(ImageFilter.MedianFilter(5))
    mask = mask.filter(ImageFilter.GaussianBlur(.65))
    rim = mask.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(1.2))
    base = Image.composite(clean, source, rim)
    base.putalpha(mask)
    return base


def bind_layers(ctx, program):
    plate = layers()
    texture = ctx.texture(plate.size, 4, plate.tobytes(), alignment=1)
    texture.repeat_x = texture.repeat_y = False
    texture.build_mipmaps()
    program["plate"].value = 3
    return texture


def cycle(t, beat):
    # One eased forward pass and one reverse pass per two bars, no duplicated ends.
    return math.tau * ((t - FIRST_LIFT) / (beat * 8.) % 1.)
