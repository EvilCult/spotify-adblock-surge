"""
Sync torchinz/spotify-adblock-sync to a Surge RULE-SET file.
Upstream is a plain domain list (one per line, `#` lines are comments).
Surge needs each domain as `DOMAIN-SUFFIX,<domain>`, comments are kept as-is.
"""

from __future__ import annotations

import urllib.request
from pathlib import Path

UPSTREAM_URL: str = (
    "https://raw.githubusercontent.com/Isaaker/Spotify-AdsList/main/Lists/pi-hole.txt"
)
OUTPUT_PATH: Path = Path(__file__).resolve().parent.parent / "surge-rules.list"


def transform_line(line: str) -> str | None:
    stripped: str = line.strip()
    if not stripped:
        return None
    if stripped.startswith("#"):
        return stripped
    domain: str = stripped.split()[-1]
    return f"DOMAIN-SUFFIX,{domain}"


def fetch_upstream(url: str) -> list[str]:
    with urllib.request.urlopen(url, timeout=30) as response:
        text: str = response.read().decode("utf-8")
    return text.splitlines()


def main() -> None:
    lines: list[str] = []
    for line in fetch_upstream(UPSTREAM_URL):
        transformed: str | None = transform_line(line)
        if transformed is not None:
            lines.append(transformed)
    OUTPUT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {len(lines)} lines to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
