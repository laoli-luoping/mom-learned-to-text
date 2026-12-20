"""Entry program: Mom's first text message.

Typed with one finger since Tuesday, it arrives with the classic maternal
sign-off: no rush, just worried. The program writes that text to entry.txt
in the output directory.
"""

import os

TEXT = (
    "Hi honey, Mom here, typing with one finger. I started this text on "
    "Tuesday. Call when you can. No rush. Just worried."
)


def transmit() -> None:
    if len(TEXT) > 120:
        raise ValueError("Mom's text must fit the one-line limit")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    transmit()
