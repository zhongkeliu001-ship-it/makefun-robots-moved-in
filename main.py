"""Write one single-line joke about robots taking over everyday life.

Stdlib only. The output directory defaults to /output (the grader's
sandbox) and can be overridden with MAKEFUN_OUTPUT_DIR for local runs.
"""

# This script has a single job: hand the grader one funny line about
# robots settling into everyday chores. The joke lives here as one fixed
# string, the output folder comes from the environment (falling back to
# the grader's /output), and the program writes that line plus a newline
# into entry.txt. Nothing is computed or randomised, so the file it
# produces is identical on every run.

import os

JOKE = (
    "My robot vacuum has decided the crumbs under the sofa are not dirt "
    "but a lifestyle choice, so now it just vacuums around them out of respect."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
