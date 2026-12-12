"""Write the Wi-Fi router's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I didn't drop, I clocked out: you plugged me into the "
    "Christmas-lights timer, so I blink red and die every night "
    "at 11 \u2014 I'm not unstable, I'm seasonal."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
