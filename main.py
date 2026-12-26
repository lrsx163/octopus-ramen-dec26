"""Eight Arms, One Ramen Pot — copy the square illustration to /output.

The entry image is the committed 1024x1024 ``entry.png`` beside this file;
this program only copies it to ``/output/entry.png`` unchanged, so the
judged picture is exactly the one in the repository.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).with_name("entry.png")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    # The grader collects outputs as another user, so the file (never the
    # /output directory itself) must be world-readable.
    try:
        os.chmod(destination, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
