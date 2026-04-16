from pathlib import Path


def detect_input_kind(path: str | Path) -> str:
    suffix = Path(path).suffix.lower()
    if suffix == ".docx":
        return "docx"
    if suffix == ".pdf":
        return "pdf"
    raise ValueError(f"Unsupported input format: {suffix}")
