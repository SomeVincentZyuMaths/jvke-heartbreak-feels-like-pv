# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["moderngl==5.12.0", "numpy>=2,<3", "Pillow>=11.2,<13"]
# ///
"""V1.2: a continuous painted snake and a pinned piano roll."""
from pathlib import Path
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "v1"))
from arrangement import Arrangement, FULL_HEIGHTS, Layout, SCORE_BOTTOM
from cinema import Renderer, sections
from motion import ART, bind_layers, cycle
from render import main


class PinnedPiano(Arrangement):
    def at(self, t):
        # Both piano registers carry music through the song. Fold the vocal
        # lane upward, and distribute the lower space only among backing parts.
        visible = self.visibility_at(t)
        visible[[1, 2, 4]] = 1.
        heights = FULL_HEIGHTS * visible
        heights[3:] *= FULL_HEIGHTS[3:].sum() / heights[3:].sum()
        tops = SCORE_BOTTOM - np.cumsum(heights[::-1])[::-1]
        return Layout(tops, heights, visible)


class PaintedSnake(Renderer):
    # Three whole pixels per 60 Hz frame for notes, words and beat lines.
    scroll_speed = 180.
    arrangement_type = PinnedPiano
    event_shaders = sections(HERE / "events.glsl")

    def __init__(self, width, height, data, source, artwork, background, branch):
        super().__init__(width, height, data, source, artwork, background, branch)
        self.plate = bind_layers(self.ctx, self.sky)
        self.beat = float(data["beat"])

    def render(self, t):
        self.plate.use(3)
        self.sky["arc"].value = cycle(t, self.beat)
        return super().render(t)


if __name__ == "__main__":
    main("v1.2", ART / "restored.png", ART / "branch.png", PaintedSnake)
