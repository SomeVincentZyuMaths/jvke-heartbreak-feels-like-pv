# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["numpy>=2,<3", "Pillow>=11.2,<13"]
# ///
"""Use the V1.1 artwork and finished film for the three submission covers."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "cover/v1.1"
MASTER = ROOT / "output/v1.1/JVKE - this is what heartbreak feels like (V1.1 1080p60).mp4"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "src/v1"))
from covers import main


if __name__ == "__main__":
    main(ART / "restored.png", MASTER, ART / "branch.png")
