"""Bundle the magazine into a single self-contained HTML.

Reads index.html and inlines every <script type="text/babel" src="*.jsx">
into <script type="text/babel" data-source="*.jsx">...</script>.
Writes the result to "Subculture Monthly - 2026.04.html"-style file.
"""
import re
from pathlib import Path

ROOT = Path(__file__).parent
TEMPLATE = ROOT / "index.html"
OUTPUT = ROOT / "Subculture Monthly · 2026.04.html"

PATTERN = re.compile(
    r'(?P<indent>[ \t]*)<script type="text/babel" src="(?P<src>[^"]+\.jsx)"></script>'
)


def replace_one(match: re.Match[str]) -> str:
    indent = match.group("indent")
    src = match.group("src")
    src_path = ROOT / src
    body = src_path.read_text(encoding="utf-8")
    return f'{indent}<script type="text/babel" data-source="{src}">\n{body}\n</script>'


def main() -> None:
    html = TEMPLATE.read_text(encoding="utf-8")
    bundled = PATTERN.sub(replace_one, html)
    OUTPUT.write_text(bundled, encoding="utf-8")
    print(f"Bundled -> {OUTPUT.name} ({len(bundled):,} chars)")


if __name__ == "__main__":
    main()
