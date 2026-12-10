"""A tiny night ledger: it seals one commit message into entry.txt."""

import os
from pathlib import Path

# Logged while the building slept; the backup, notably, did not object.
COMMIT = "03:00 refactor: great news, future me — I merged the backup into the original and renamed silence to config; nothing can disagree now."


def _sealed(text: str) -> bool:
    """A commit message is sealed once it ends like it means it."""
    return text.endswith(".")


def destination() -> Path:
    """Where the sealed message lands, per the harness contract."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    assert _sealed(COMMIT)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(COMMIT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
