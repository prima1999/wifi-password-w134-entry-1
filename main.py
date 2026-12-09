"""One-liner for the Wi-Fi Password Punchline Sprint.

Writes a single Wi-Fi password punchline to /output/entry.txt.
"""

from pathlib import Path

PUNCHLINE = "My Wi-Fi password is 'incorrect', so every time I forget it the router just tells me what it is."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    Path("/output").mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(PUNCHLINE, encoding="utf-8")


if __name__ == "__main__":
    main()
