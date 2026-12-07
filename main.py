"""The Friday Ship Lie-Off: the most convincing lie a developer tells
themselves right before shipping on a Friday (133 characters) -- green
tests on one machine, a phone on standby, and Monday nowhere in sight.
"""

import os

LIE = (
    "It's Friday, the tests are green on my machine, and I'll watch the "
    "deploy from my phone -- what could possibly go wrong before Monday?"
)


def tell_the_lie() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LIE + "\n")
    print(LIE)  # the entry: one line, 133 characters


if __name__ == "__main__":
    tell_the_lie()
