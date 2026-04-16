from pathlib import Path


REQUIRED_HEADINGS = [
    "# ABNT Converter",
    "## Supported formats",
    "## How it works",
    "## Architecture",
    "## Trade-offs",
    "## Problems handled",
    "## Limitations",
    "## Running locally",
]


def test_readme_covers_usage_and_rationale():
    readme = Path("README.md").read_text(encoding="utf-8")
    for heading in REQUIRED_HEADINGS:
        assert heading in readme
