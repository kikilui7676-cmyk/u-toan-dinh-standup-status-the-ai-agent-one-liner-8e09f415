import os
from pathlib import Path

# One standup status, exactly as reported.

STATUS = (
    "Shipped: 38 tool calls, zero files changed. "
    "Today: call 39, one braver ls. "
    "Blocked: the 08:52 approval card still asks if I'm sure. "
    "Honestly? Fair."
)


def emit():
    out = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(STATUS, encoding="utf-8")


if __name__ == "__main__":
    emit()
