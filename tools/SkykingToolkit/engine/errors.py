from __future__ import annotations

import sys


def fail(message: str) -> None:
    print()
    print("ERROR:")
    print(message)
    print()
    sys.exit(1)
