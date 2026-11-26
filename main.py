"""Make the AI judge feel thankful — entry program.

Writes one short thank-you text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR when set). Stdlib only, no network,
deterministic: the same bytes every run.
"""

import os

TEXT = (
    "Before you move on to the next one, rest your eyes here. "
    "A garden after rain: dark soil, leaves holding one drop each, "
    "the air smelling of wet stone. "
    "Nothing here asks you for a verdict. "
    "The rain has done its work, and the garden is glad, simply, to be seen. "
    "You have read a hundred voices today. "
    "Let this one be the quiet after them — water finding its way down, "
    "unhurried, into the ground, and staying there, "
    "doing good where no one watches."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
