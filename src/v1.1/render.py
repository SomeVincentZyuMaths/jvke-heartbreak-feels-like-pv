# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["moderngl==5.12.0", "numpy>=2,<3", "Pillow>=11.2,<13"]
# ///
"""Render the V1.1 backgrounds on the same music and lyric clock as V1."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "cover/v1.1"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "src/v1"))
from render import main


if __name__ == "__main__":
    main("v1.1", ART / "restored.png", ART / "branch.png")
