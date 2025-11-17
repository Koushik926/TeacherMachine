"""PDF extraction helpers.

This module will use PyPDF2 if available. If PyPDF2 is not installed,
it returns a placeholder string. The real project should pin and
install PyPDF2 or pdfminer.six for production extraction.
"""

from typing import Optional

try:
    from PyPDF2 import PdfReader
except Exception:
    PdfReader = None


def extract_text_from_pdf(path: str) -> str:
    """Extract text from a PDF file at `path`.

    If PyPDF2 is not installed, returns a placeholder string.
    """
    if PdfReader is None:
        return f"[pdf extraction unavailable: PyPDF2 not installed] for {path}"

    text_chunks = []
    try:
        reader = PdfReader(path)
        for page in reader.pages:
            try:
                text_chunks.append(page.extract_text() or "")
            except Exception:
                # continue on individual page errors
                continue
    except Exception as e:
        return f"[error extracting pdf: {e}]"

    return "\n".join(text_chunks)


def extract_text_safe(path: str) -> str:
    """Wrapper that always returns a string and never raises."""
    try:
        return extract_text_from_pdf(path)
    except Exception as e:
        return f"[extraction-error] {e}"
