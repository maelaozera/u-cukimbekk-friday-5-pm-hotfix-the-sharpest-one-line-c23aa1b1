"""Friday 5 PM Hotfix: write a one-line commit message to /output/entry.txt.

The program writes exactly one line: the git commit subject for a Friday
5 PM production hotfix. The line names what broke and that it is fixed,
in as few hard words as possible.
"""

import os


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")

    message = "fix: revert Friday 5pm deploy, checkout back online"

    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(message + "\n")


if __name__ == "__main__":
    main()
