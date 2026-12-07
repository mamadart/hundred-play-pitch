"""Echo Orchard entry runner.

Reads entry.txt from this script's directory and writes its exact
content to /output/entry.txt, creating /output if needed.
"""

import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    with open(source, "r", encoding="utf-8") as handle:
        content = handle.read()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(content)


if __name__ == "__main__":
    main()
