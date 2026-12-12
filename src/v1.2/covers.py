# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["numpy>=2,<3", "Pillow>=11.2,<13"]
# ///
"""Build the submission covers with the V1.2 piano roll and spectrum."""
import sys

sys.dont_write_bytecode = True
from motion import ART, ROOT

sys.path.insert(0, str(ROOT / "src/v1"))
from covers import main


if __name__ == "__main__":
    movie = ROOT / "output/v1.2/JVKE - this is what heartbreak feels like (V1.2 1080p60).mp4"
    main(ART / "restored.png", movie, ART / "branch.png")
