# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["moderngl==5.12.0", "numpy>=2,<3", "Pillow>=11.2,<13"]
# ///
"""V1.2: a continuous painted snake and a pinned piano roll."""
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "v1"))
from motion import ART
from painting import PaintedSnake
from render import main


if __name__ == "__main__":
    main("v1.2", ART / "restored.png", ART / "branch.png", PaintedSnake)
