"""Join NetEase's sung word clock to the matching bilingual lyric lines."""
import json
from pathlib import Path
import re

LYRIC = Path(__file__).resolve().parents[2] / "lyric"

# Text segments in reading order, followed by the segment for each sung word.
# A zero marks an article, pronoun or interjection omitted from the translation.
REFRAIN = [
    ("美丽的|小|骗子", "123"), ("你|想|说什么？", "3123"),
    ("告诉我|你|爱|我", "110234"), ("面对着我|说谎", "2111"),
    ("我|知道|你|背叛了|我", "12345"), ("你|真是|虚伪", "01203"),
    ("真|遗憾", "112"), ("也许|我的|爱人|是条|蛇", "123445"),
]
VERSE = [
    ("是，|我|感觉|快要|窒息", "123345"),
    ("分手了|因为|我们的关系|早已|破裂", "112345"),
    ("你|打给我电话|时|出现的|蛇|表情包", "56422312"),
    ("因为|我们的|爱|没有|逝去", "1234445"),
    ("当|我|哭着|入睡", "123344"),
    ("我|梦见了|你", "123002"),
    ("我|无法|呼吸", "123"),
    ("快|断气了", "112"),
    ("你|晚上|总把|手机|藏起", "514322"),
    ("周末|也|很晚|回家", "443221"),
    ("我|心里|清楚|你|劈腿了", "2213445"),
    ("但|我|不愿|相信", "123344"),
    ("我|忙于|驱逐|心底的|恶魔，|你|真有|迷惑性", "123456778"),
    ("我|感官|混乱了", "3312"),
    ("你|是|我的|伊甸园", "123444"),
    ("现在|我|已|离去", "124"),
]
# Translation variants occur at different repetitions of the same chorus.
VARIANTS = {
    "亲爱的小骗子": ("亲爱的|小|骗子", "123"),
    "可爱的小骗子": ("可爱的|小|骗子", "123"),
    "你想说什么": ("你|想|说什么", "3123"),
    "对着我撒谎": ("对着我|撒谎", "2111"),
    "你真虚伪": ("你|真|虚伪", "01203"),
    "太遗憾": ("太|遗憾", "112"),
    "太遗憾了": ("太|遗憾了", "112"),
    "我的爱人是条蛇": ("我的|爱人|是条|蛇", "012334"),
    "我猜你也许是条蛇": ("我猜|你|也许|是条|蛇", "122345"),
    "我猜我爱人是条蛇": ("我猜|我|爱人|是条|蛇", "123445"),
    "我的爱人也许是条蛇": ("我的|爱人|也许|是条|蛇", "312445"),
}


def lines(language):
    source = (LYRIC / f"heartbreak.{language}.lrc").read_text(encoding="utf-8-sig")
    return [(int(m)*60000 + round(float(s)*1000), text.strip())
            for m, s, text in re.findall(r"(?m)^\[(\d+):([\d.]+)\]([^\r\n]+)", source)]


def word_times(row, text):
    # Join split punctuation (say + ?, double + - + crossed) before grouping words.
    cells = re.findall(r"\((\d+),(\d+),\d+\)([^()]*)", row)
    if "".join(cell[2] for cell in cells).strip() != text:
        raise ValueError(f"YRC/LRC mismatch at {text}")
    clock = [(int(t), int(t)+int(d)) for t, d, fragment in cells for _ in fragment]
    return [[clock[m.start()][0], clock[m.end()-1][1]] for m in re.finditer(r"\S+", text)]


def main():
    yrc = (LYRIC / "heartbreak.yrc").read_text(encoding="utf-8-sig")
    rows = [s for s in yrc.splitlines() if re.match(r"^\[\d+,\d+\]", s)]
    arrangement = REFRAIN*3 + VERSE + REFRAIN*2 + REFRAIN[1:]
    cues, phrases = [], {}
    for en, zh, row, mapping in zip(lines("en"), lines("zh"), rows, arrangement, strict=True):
        mark, text = en
        if mark != zh[0]:
            raise ValueError(f"Unmatched LRC at {mark}")
        marked, indices = VARIANTS.get(zh[1], mapping)
        if marked.replace("|", "") != zh[1]:
            raise ValueError(f"Unmapped translation at {mark}")
        phrases[marked] = [[word, int(index) or None]
                           for word, index in zip(text.split(), indices, strict=True)]
        spans = word_times(row, text)
        cues.append(dict(lrc_ms=mark, text=text, spans_ms=spans))
    # The final vowel hangs over the downbeat and decays into the piano outro.
    cues[-1]["spans_ms"][-1][1] = 147780
    for name, data in [("word_times", cues), ("zh_phrases", phrases)]:
        path = LYRIC / f"{name}.json"
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(len(cues), "lines,", sum(len(c["spans_ms"]) for c in cues), "words")


if __name__ == "__main__":
    main()
