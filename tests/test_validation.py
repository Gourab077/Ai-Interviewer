import pytest
from src.pdf_service import PDFValidationError, validate_pdf


class Upload:
    def __init__(self, name, payload):
        self.name = name
        self.payload = payload

    def getvalue(self):
        return self.payload


def test_pdf_rejects_non_pdf():
    with pytest.raises(PDFValidationError, match="PDF"):
        validate_pdf(Upload("resume.txt", b"hello"), 5)


def test_pdf_rejects_oversized_file():
    with pytest.raises(PDFValidationError, match="exceeds"):
        validate_pdf(Upload("resume.pdf", b"%PDF-" + b"x" * (6 * 1024 * 1024)), 5)


def test_pdf_accepts_small_pdf_signature():
    payload = b"%PDF-1.7"
    assert validate_pdf(Upload("resume.pdf", payload), 5) == payload

