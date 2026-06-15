from pathlib import Path
from typing import Iterable, List

from .models import Document


SUPPORTED_EXTENSIONS = {".txt", ".md", ".markdown", ".pdf"}


def load_text_file(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_pdf_file(path: Path) -> str:
    try:
        from pypdf import PdfReader  # type: ignore
    except ImportError as exc:
        raise RuntimeError(
            "PDF support requires pypdf. Install it with: pip install pypdf"
        ) from exc

    reader = PdfReader(str(path))
    pages = []
    for page in reader.pages:
        pages.append(page.extract_text() or "")
    return "\n".join(pages)


def normalize_document_text(text: str) -> str:
    lines = []
    for line in text.splitlines():
        stripped = line.rstrip()
        if stripped.lstrip().startswith("#"):
            heading = stripped.lstrip("#").strip()
            if heading and heading[-1] not in ".!?":
                heading += "."
            lines.append(heading)
        else:
            lines.append(stripped)
    return "\n".join(lines).strip()


def iter_document_paths(path: Path) -> Iterable[Path]:
    if path.is_file():
        if path.suffix.lower() in SUPPORTED_EXTENSIONS:
            yield path
        return

    for item in sorted(path.rglob("*")):
        if item.is_file() and item.suffix.lower() in SUPPORTED_EXTENSIONS:
            yield item


def load_documents(input_path: str) -> List[Document]:
    root = Path(input_path)
    documents: List[Document] = []

    for path in iter_document_paths(root):
        suffix = path.suffix.lower()
        if suffix == ".pdf":
            text = load_pdf_file(path)
        else:
            text = load_text_file(path)

        normalized = normalize_document_text(text)
        if normalized:
            documents.append(
                Document(
                    source=path.name,
                    text=normalized,
                    metadata={"path": str(path)},
                )
            )

    if not documents:
        raise FileNotFoundError(f"No supported documents found under: {root}")

    return documents
