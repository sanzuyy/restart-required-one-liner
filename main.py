"""Write the honest restart-required popup line for the make.fun bounty.

The grader runs this program and reads /output/entry.txt, so the whole
job is to put one painfully familiar sentence in that file. Locally,
where /output may not exist, fall back to entry.txt beside this script
so the output can be inspected before submitting.
"""

import os

LINE = (
    "Restart required to install updates — yes, right now, with your "
    "40 unsaved tabs, three half-written emails, and that one form "
    "you swore you'd submit today."
)


def output_path():
    """Prefer the grader's /output directory when it is available."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
