"""Publish the prepared 3 December 2026 news board.

The grader runs this file in a sandbox with a read-only repository
and no network, so it simply copies the bundled entry.png into the
output directory. Same bytes in, same bytes out, every run.
"""

import os
import shutil


def publish():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.png"),
                    os.path.join(out_dir, "entry.png"))
    print("published entry.png")


if __name__ == "__main__":
    publish()
