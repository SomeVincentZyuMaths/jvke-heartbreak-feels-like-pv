"""Audio cues measured from the stereo master of Heartbreak."""
import numpy as np

from spectrum import FPS, stereo_pcm

# The four unvoiced breaths fall between the last sung syllable and the kick.
# Find the crest of each one in its own window instead of quantising to the beat.
BREATH_WINDOWS = ((73.58, 73.82), (73.87, 74.07), (74.16, 74.40), (74.42, 74.68))
RATE = 24000
BANDS = 96

# Listening annotations for this particular recording. The spectrogram below
# each label is from the mix, including anything else sounding at that instant.
POINTS = (
    (.43, .86, "鸟鸣"), (1.61, 2.03, "鸟鸣"), (3.76, 4.42, "鸟鸣"),
    (5.32, 7.55, "渐强"), (19.45, 22.24, "弦乐音色"), (22.73, 25.09, "层叠渐强"),
    (25.10, 25.69, "双击"), (28.84, 29.25, "轻响"), (29.48, 30.10, "双击"),
    (31.66, 32.22, "双击"), (33.84, 34.48, "双击"), (37.16, 38.13, "渐强"),
    (38.18, 38.79, "双击"), (41.66, 42.51, "高音渐强"),
    (42.53, 46.72, "全奏"), (58.75, 59.68, "转场"), (59.83, 63.20, "键盘音色"),
    (73.61, 74.64, "四次喘息"), (76.47, 77.30, "回声"), (77.34, 81.40, "叠声"),
    (94.68, 95.40, "收束"), (106.75, 109.52, "弦乐音色"),
    (110.03, 112.34, "层叠渐强"), (112.38, 112.97, "双击"),
    (116.74, 117.36, "双击"), (118.92, 119.54, "双击"), (121.10, 121.76, "双击"),
    (128.76, 129.05, "骤停"), (129.07, 129.80, "独声"),
    (129.83, 131.97, "失真连击"), (132.0, 133.02, "独声"), (133.36, 134.14, "高音渐强"),
    (134.17, 137.64, "全奏"), (147.0, 150.4, "回声"), (151.05, 152.36, "鸟鸣"),
    (153.10, 155.97, "钢琴尾音"),
)


def breath_times(pcm):
    hop = RATE // 100
    blocks = pcm[:len(pcm) // hop * hop].reshape(-1, hop, 2)
    hiss = np.std(np.diff(blocks, axis=1), axis=(1, 2))
    peaks = []
    for start, stop in BREATH_WINDOWS:
        first = round(start * 100)
        peaks.append((first + np.argmax(hiss[first:round(stop * 100)]) + .5) / 100.)
    return tuple(peaks)


def envelope(target, attack, release):
    result = np.empty_like(target)
    level = np.zeros_like(target[0])
    for frame, value in enumerate(target):
        level += (value - level) * np.where(value > level, attack, release)
        result[frame] = level
    return result


def profile(pcm, columns=360):
    # Left/right RMS above and below the play position on the song map.
    bounds = np.linspace(0, len(pcm), columns + 1, dtype=int)
    power = np.array([np.mean(pcm[a:b] ** 2, axis=0) for a, b in zip(bounds, bounds[1:])])
    return np.clip((np.log10(power + 1.e-10) * 10. + 45.) / 41., 0., 1.) ** 1.55


def features(pcm, count):
    # Short stereo windows catch the hard cuts much sooner than the long
    # windows used to separate sub-bass pitches in the 192-band chart.
    size = 1536
    window = np.hanning(size).astype("f4")
    padded = np.pad(pcm, ((size // 2, size), (0, 0)))
    frames = np.lib.stride_tricks.sliding_window_view(padded, size, axis=0)[::RATE // FPS]
    bins = np.arange(size // 2 + 1) * RATE / size
    edges = np.geomspace(180, 11500, BANDS + 1) - 140.
    # Integrate fractional bins so adjacent bass bands don't jump or go blank.
    positions = edges * size / RATE + .5
    indices = positions.astype(int)
    f = positions - indices
    powers = np.empty((count, BANDS, 2), "f4")
    meters = np.empty((count, 4), "f4")
    for first in range(0, count, 96):
        group = slice(first, min(count, first + 96))
        audio = frames[group]
        ft = np.fft.rfft(audio * window, axis=-1)
        density = np.abs(ft) ** 2 * (2. / (size * np.dot(window, window)))
        summed = np.pad(density.cumsum(axis=-1, dtype="f8"), ((0, 0), (0, 0), (1, 0)))
        integral = summed[:, :, indices] * (1. - f) + summed[:, :, indices + 1] * f
        powers[group] = np.diff(integral, axis=-1).transpose(0, 2, 1)
        mid = density.mean(axis=1)
        low = np.sqrt(mid[:, (bins >= 30) & (bins < 115)].sum(axis=1))
        air = np.sqrt(mid[:, (bins >= 2500) & (bins < 8500)].sum(axis=1))
        side = np.std((audio[:, 0] - audio[:, 1]) * .5, axis=1)
        level = np.sqrt(mid.sum(axis=1))
        meters[group] = np.column_stack((low, air, side, level))
    db = 10. * np.log10(powers + 1.e-12)
    reference = np.clip(np.percentile(db, 97., axis=(0, 2)), -54., -12.)
    target = np.clip((db - reference[None, :, None] + 42.) / 45., 0., 1.) ** 1.65
    rings = envelope(target.astype("f4"), .47, .123)
    # Highlight weak details in the intro and the four increasingly
    # quiet breaths without normalising the silent break up to full scale.
    timeline = np.arange(count) / FPS
    gain = np.interp(timeline, [0., 4.6, 7.5, 73.55, 73.65, 74.59, 74.72, 149., 151., 155., 156.],
                     [37., 31., 0., 0., 10., 24., 0., 0., 19., 17., 0.])
    detail_db = 10. * np.log10(powers.mean(axis=2) + 1.e-12) + gain[:, None]
    detail = np.clip((detail_db + 66.) / 46., 0., 1.) ** 1.65
    side = np.clip((20. * np.log10(meters[:, 2] + 1.e-8) + 55.) / 48., 0., 1.)
    side = envelope(side ** 1.7, .72, .32)
    # Bass impact, high-frequency detail, stereo difference, overall energy.
    meters /= [.61, .113, .29, .56]
    return rings, envelope(np.clip(meters, 0., 1.) ** .68, .70, .19), detail, side


class Listening:
    def __init__(self, ctx, source, count):
        pcm = stereo_pcm(source, RATE)
        self.breaths = breath_times(pcm)
        self.rings, self.meters, detail, side = features(pcm, count)
        # The first texture row carries the side signal. Remaining rows are
        # the spectrum from roughly 140 Hz through 11 kHz, low to high.
        sheet = np.vstack((side, detail[:, 10:].T))
        self.sheet = ctx.texture((count, len(sheet)), 1, np.rint(255 * sheet).astype("u1").tobytes(), alignment=1)
        self.sheet.repeat_x = self.sheet.repeat_y = False
        wave = profile(pcm)
        self.wave = ctx.texture((len(wave), 1), 2, wave.astype("f4").tobytes(), dtype="f4")
        self.bands = ctx.texture((BANDS, 1), 2, dtype="f4")
        self.bands.repeat_x = False
        self.rings = np.ascontiguousarray(self.rings)
        # An amplitude ridge propagating away from the playhead during the break.
        block = RATE // 600
        samples = pcm[128 * RATE:134 * RATE].reshape(-1, block, 2)
        shape = np.sqrt(np.mean(samples ** 2, axis=1))
        self.break_wave = ctx.texture((len(shape), 1), 2, shape.astype("f4").tobytes(), dtype="f4")
        self.break_wave.repeat_x = False

    def at(self, t):
        i = min(round(t * FPS), len(self.meters) - 1)
        self.bands.write(self.rings[i].tobytes())
        self.bands.use(11)
        self.wave.use(12)
        self.break_wave.use(13)
        return tuple(self.meters[i])
