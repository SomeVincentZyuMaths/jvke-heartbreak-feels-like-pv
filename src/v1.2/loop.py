# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["moderngl==5.12.0", "numpy>=2,<3", "Pillow>=11.2,<13"]
# ///
"""Export the same GPU motion used by the video as a small seamless GIF."""
from pathlib import Path
import sys

import moderngl as gl
import numpy as np
from PIL import Image

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "v1"))
from cinema import painting_texture, sections
from motion import ART, FIRST_LIFT, ROOT, bind_layers, cycle


def main():
    ctx = gl.create_standalone_context(require=330)
    target = ctx.simple_framebuffer((512,512), components=4)
    target.use()
    scene = ctx.program(
        vertex_shader="#version 330 core\n" + sections(HERE.parent / "v1/score.glsl")["screen.vert"],
        fragment_shader="#version 330 core\n" + sections(HERE / "night.glsl")["night.frag"],
    )
    cover = painting_texture(ctx, ART / "restored.png")
    layers = bind_layers(ctx, scene)
    cover.use(0)
    layers.use(3)
    scene["coverArt"].value = 0
    scene["snakeOnly"].value = True
    quad = ctx.vertex_array(scene, [])
    with np.load(ROOT / "score/arrangement.npz") as score:
        beat = float(score["beat"])
    count = round(beat * 8 * 25)
    frames = []
    for index in range(count):
        scene["arc"].value = cycle(FIRST_LIFT + (index/count-.5)*beat*8, beat)
        quad.render(vertices=3)
        frame = Image.frombytes("RGB", target.size, target.read(components=3, alignment=1))
        if not frames:
            palette = frame.quantize(colors=256)
        frames.append(frame.quantize(palette=palette, dither=Image.Dither.NONE))
    output = ROOT / "cover/v1.2/snake-loop.gif"
    frames[0].save(output, save_all=True, append_images=frames[1:], duration=40,
                   loop=0, disposal=1, optimize=False)
    print(output)


if __name__ == "__main__":
    main()
