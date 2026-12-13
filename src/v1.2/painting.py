"""Shared painting layers and the anchored piano roll."""
from pathlib import Path

import numpy as np

from arrangement import Arrangement, FULL_HEIGHTS, Layout, SCORE_BOTTOM
from cinema import Renderer, sections
from motion import bind_layers, cycle

HERE = Path(__file__).resolve().parent


class PinnedPiano(Arrangement):
    bottom = SCORE_BOTTOM

    def at(self, t):
        # Both piano registers carry music through the song. Fold the vocal
        # lane upward, and distribute the lower space only among backing parts.
        visible = self.visibility_at(t)
        visible[[1, 2, 4]] = 1.
        heights = FULL_HEIGHTS * visible
        lower_room = FULL_HEIGHTS[3:].sum() + self.bottom - SCORE_BOTTOM
        heights[3:] *= lower_room / heights[3:].sum()
        tops = self.bottom - np.cumsum(heights[::-1])[::-1]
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
