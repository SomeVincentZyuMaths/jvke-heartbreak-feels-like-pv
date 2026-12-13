# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["numpy>=2,<3", "Pillow>=11.2,<13"]
# ///
"""Build the three original designs plus a rotating vinyl cover from V2.0."""
from io import BytesIO
from pathlib import Path
import subprocess
import sys

from PIL import Image

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src/v1"))
from covers import main

MOVIE = ROOT / "output/v2.0/JVKE - this is what heartbreak feels like (V2.0 1080p60).mp4"


if __name__ == "__main__":
    art = ROOT / "cover/v1.1"
    main(art / "restored.png", MOVIE, art / "branch.png")
    # The printed centre label is upright with the snake facing the title.
    frame = subprocess.check_output([
        "ffmpeg", "-nostdin", "-v", "error", "-ss", "152", "-threads", "1", "-i", str(MOVIE),
        "-frames:v", "1", "-filter_threads", "1", "-threads", "1", "-f", "image2pipe", "-vcodec", "png", "-",
    ])
    with Image.open(BytesIO(frame)) as record:
        record.save(MOVIE.parent / "covers/04-vinyl.jpg", quality=94, subsampling=0, optimize=True)
        preview = record.resize((960, 540), Image.Resampling.LANCZOS)
        preview.save(ROOT / "docs/covers/04-vinyl.jpg", quality=92, optimize=True)
