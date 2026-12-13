# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["moderngl==5.12.0", "numpy>=2,<3", "Pillow>=11.2,<13"]
# ///
"""Heartbreak V2.0 — stereo listening score and animated record sleeve."""
from pathlib import Path
import sys

import moderngl as gl
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "v1"), str(HERE.parent / "v1.2")]
from arrangement import EDGES, HEIGHTS
from cinema import sections
from folio import BRASS, FONT_DIR, INK, lettering
from instruments import InstrumentDesk
from listening import Listening, POINTS
from motion import ART
from painting import PaintedSnake, PinnedPiano
from render import main
from typography import Typography, smooth


def window(t, rise, start, stop, fall):
    return smooth((t - rise) / (start - rise)) * (1. - smooth((t - stop) / (fall - stop)))


def sleeve(t):
    return 1. - smooth((t - 5.30) / 2.16) + smooth((t - 147.64) / 2.50)


def stop_time(t):
    return window(t, 128.74, 128.88, 129.78, 129.90)


def sleeve_title():
    art = Image.new("RGBA", (960, 534))
    draw = ImageDraw.Draw(art)
    lettering(draw, (60, 45), "J  V  K  E", 54, BRASS, False)
    draw.line((62, 110, 218, 110), fill=BRASS, width=2)
    draw.polygon([(227, 110), (235, 104), (243, 110), (235, 116)], fill=BRASS)
    lettering(draw, (60, 189), "this is what", 74, INK, False)
    italic = ImageFont.truetype(str(FONT_DIR / "georgiai.ttf"), 169)
    draw.text((49, 323), "heartbreak", font=italic, anchor="lm", fill=(255, 224, 158, 255))
    lettering(draw, (60, 464), "feels like", 84, INK, False)
    return art


class ListeningType(Typography):
    def __init__(self, ctx, cues):
        super().__init__(ctx, cues)
        # Leave the prefix in the cut. Bring back only the word heard solo.
        cut = next(i for i, cue in enumerate(cues) if 127. < cue.start < 128.)
        lines, self.translation, _ = self.layouts[cut]
        self.prefix, self.last_word = lines
        self.time = 0.
        for cue in cues:
            if 22. < cue.start < 23. or 109. < cue.start < 110.:
                cue.pass_start = cue.end - .36
            if 72. < cue.start < 73.:
                cue.pass_start = cue.end - .20

    def draw(self, layer, focus, depth, alpha, shutter, singing):
        if layer is self.prefix:
            alpha *= 1. - smooth((self.time - 128.70) / .10)
        elif layer is self.last_word:
            alpha *= smooth((self.time - 128.98) / .15)
            depth *= 1. - .23 * smooth((self.time - 129.) / .47)
            focus = (focus[0], focus[1] + 22. * smooth((self.time - 128.97) / .24))
        elif layer is self.translation:
            alpha *= 1. - window(self.time, 128.70, 128.83, 129.03, 129.26)
        super().draw(layer, focus, depth, alpha, shutter, singing)


class ListeningLayout(PinnedPiano):
    bottom = 778.


class ListeningDesk(InstrumentDesk):
    title_art = staticmethod(sleeve_title)
    spectrum_label_y = 105

    def __init__(self, garden, data, source):
        super().__init__(garden, data, source)
        self.sound = Listening(self.ctx, source, len(self.spectrum.values))
        self.reflow["plot"].value = (272., 1824., 982., 122.)
        self.reflow["scoreBottom"].value = self.arrangement.bottom
        self.shader.update(sections(HERE / "details.glsl"))
        self.detail = self.program("screen.vert", "details.frag")
        self.detail_vao = self.ctx.vertex_array(self.detail, [])
        for key, value in dict(trace=14, journey=12, overtones=8, speed=self.scroll_speed,
                               duration=self.duration, breaths=self.sound.breaths, fps=self.fps).items():
            self.detail[key].value = value
        legend = Image.new("RGBA", (174, 66))
        pen = ImageDraw.Draw(legend)
        pen.rounded_rectangle((1, 28, 5, 38), 2, fill=(175, 209, 167))
        lettering(pen, (21, 24), "其余伴奏", 25, INK)
        lettering(pen, (21, 46), "高频峰", 15, BRASS)
        lettering(pen, (80, 46), "低频峰", 15, (121, 229, 199))
        self.names[4].release()
        self.names[4] = self.upload(legend)
        image = Image.new("RGBA", (204, 80))
        draw = ImageDraw.Draw(image)
        for y, name, color in [(23, "听觉细节", BRASS), (63, "立体声", (135, 218, 182, 255))]:
            draw.rounded_rectangle((1, y-6, 5, y+6), 2, fill=color)
            lettering(draw, (21, y), name, 23, INK)
        lettering(draw, (178, 63), "L−R", 16, (156, 207, 178, 255), False, "rm")
        self.tracks = self.upload(image)
        staff = Image.new("RGBA", (1784, 76), (28, 6, 11, 219))
        pen = ImageDraw.Draw(staff)
        pen.line((0, 0, 1783, 0), fill=(175, 116, 69, 240))
        pen.line((205, 43, 1757, 43), fill=(89, 58, 44, 210))
        pen.line((637, 0, 637, 75), fill=BRASS)
        pen.rounded_rectangle((2, 23, 6, 35), 2, fill=INK)
        lettering(pen, (22, 27), "钢琴缩谱", 23, INK)
        lettering(pen, (23, 55), "PianoBlox · Hard", 16, BRASS, False)
        self.staff = self.upload(staff)
        self.captions = {}
        for _, _, name in POINTS:
            if name in self.captions:
                continue
            note = Image.new("RGBA", (102, 23))
            lettering(ImageDraw.Draw(note), (1, 11), name, 17, (255, 222, 162, 255))
            self.captions[name] = self.upload(note)

    def score_visibility(self, t):
        return (1. - smooth(sleeve(t) / .46)) * (1. - .82 * stop_time(t))

    def intro(self, t):
        self.draw_sleeve(t)

    def draw_sleeve(self, t):
        strength = smooth((sleeve(t)-.51)/.49) * smooth((t - .12) / 1.10)
        strength *= 1. - smooth((t - 155.91) / 1.18)
        if strength <= .001:
            return
        zoom = .946 + .041 * smooth(t / 6.) + .023 * smooth((t - 148.) / 7.)
        self.label["rect"].value = (60. - 42.*(1.-strength), 214., 960.*zoom, 534.*zoom)
        self.label["opacity"].value = strength
        self.title.use(3)
        self.label_vao.render(gl.TRIANGLE_STRIP, vertices=4)

    def sleeve_piano(self, t, top, opacity):
        self.print(self.staff, 67., top-76., opacity)
        rows = np.zeros((8, 4), dtype="f4")
        rows[1] = (top-76., 43., EDGES[1], HEIGHTS[1])
        rows[2] = (top-33., 33., EDGES[2], HEIGHTS[2])
        self.event["screenRows"].write(rows.tobytes())
        self.event["scoreOpacity"].value = opacity
        self.event["moment"].value = t
        self.event_vao.render(gl.TRIANGLE_STRIP, vertices=4, instances=len(self.score))
        self.strike["pianoRows"].write(rows[1:3].tobytes())
        self.strike["moment"].value = t
        self.strike["scoreOpacity"].value = opacity
        self.ctx.blend_func = (gl.ONE, gl.ONE_MINUS_SRC_COLOR)
        self.strike_vao.render(gl.TRIANGLE_STRIP, vertices=4, instances=len(self.score))
        self.ctx.blend_func = (gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA)

    def render(self, t, length):
        self.type.time = t
        if t >= 147.:
            self.draw_sleeve(t)
        super().render(t, length)
        opacity = smooth((t - .18) / .70) * (1. - smooth((t-155.94) / 1.10))
        opacity *= 1. - .82 * stop_time(t)
        if opacity <= .001:
            return
        lift = sleeve(t)
        top = self.arrangement.bottom + 149. * smooth((lift-.37)/.40)
        if lift > .65:
            self.sleeve_piano(t, top, opacity*smooth((lift-.65)/.35))
        layout = self.arrangement.at(t)
        self.sound.sheet.use(14)
        self.partials.use(8)
        self.detail["residual"].value = (layout.tops[4], layout.heights[4])
        self.detail["moment"].value = t
        self.detail["top"].value = top
        self.detail["opacity"].value = opacity
        self.detail["headY"].value = layout.tops[0] - 34.
        self.detail["scoreFade"].value = 1. - smooth(lift/.37)
        self.detail_vao.render(vertices=3)
        self.print(self.tracks, 68, top, opacity)
        self.ctx.scissor = (272, 0, 1552, 1080)
        for start, stop, name in POINTS:
            x = 704 + (start - t) * self.scroll_speed
            if x < 171 or x > 1824:
                continue
            edge = smooth((x - 196) / 96.) * smooth((1824 - x) / 93.)
            active = window(t, start - .13, start, stop, stop + .25)
            self.print(self.captions[name], x + 3., top + 1., opacity * edge * (.77 + .23 * active))
        self.ctx.scissor = None


class Turntable(PaintedSnake):
    arrangement_type = ListeningLayout
    desk_type = ListeningDesk
    typography_type = ListeningType

    def __init__(self, *args):
        super().__init__(*args)
        self.sky["channels"].value = 11
        self.sky["breakWave"].value = 13
        self.sky["breaths"].value = self.type.sound.breaths

    def render(self, t):
        self.sky["meters"].value = self.type.sound.at(t)
        self.sky["sleeve"].value = sleeve(t)
        self.sky["cut"].value = stop_time(t)
        self.sky["dry"].value = sum(window(t, a, a+.24, b-.08, b) for a, b in
                                    [(25.56, 29.48), (73.45, 74.73), (112.85, 115.93), (131.96, 133.15)])
        self.sky["solo"].value = window(t, 129.81, 129.98, 131.79, 131.99)
        return super().render(t)


if __name__ == "__main__":
    main("v2.0", ART / "restored.png", ART / "branch.png", Turntable)
