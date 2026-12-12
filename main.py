"""Your Session Has Expired — make.fun bounty entry.

Writes one line (max 199 chars) to /output/entry.txt: the session-expired
notice rewritten to hurt.
"""

import os

LINE = (
    "Session expired: the 20 minutes you spent on that form have been "
    "logged out too, and the version of you who trusted autosave cannot "
    "be restored."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
