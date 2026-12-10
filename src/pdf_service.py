import fitz


class PDFValidationError(ValueError):
    pass


def validate_pdf(uploaded_file, max_upload_mb: int) -> bytes:
    name = getattr(uploaded_file, "name", "")
    payload = uploaded_file.getvalue()
    if not payload:
        raise PDFValidationError("Please select a PDF resume.")
    if not name.lower().endswith(".pdf"):
        raise PDFValidationError("Only PDF files are supported.")
    if len(payload) > max_upload_mb * 1024 * 1024:
        raise PDFValidationError(f"The PDF exceeds the {max_upload_mb} MB upload limit.")
    if payload[:5] != b"%PDF-":
        raise PDFValidationError("The selected file is not a valid PDF.")
    return payload


def extract_pdf_text(payload: bytes) -> str:
    try:
        document = fitz.open(stream=payload, filetype="pdf")
    except Exception as exc:
        raise PDFValidationError("The PDF could not be opened. It may be corrupted.") from exc

    if document.needs_pass:
        document.close()
        raise PDFValidationError("This PDF is password-protected. Upload an unlocked copy.")

    try:
        pages = [page.get_text("text") for page in document]
        text = "\n".join(pages).strip()
    finally:
        document.close()

    if not text or len(text) < 40:
        raise PDFValidationError(
            "No readable text was found. Please upload a text-readable PDF; scanned-image PDFs require OCR."
        )
    return text

