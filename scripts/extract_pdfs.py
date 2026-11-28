from pathlib import Path
import fitz  # PyMuPDF

PDF_DIR = Path("Weekly tasks")
OUTPUT_DIR = Path("Extracted text")


def extract_pdf(pdf_path: Path) -> str:
    document = fitz.open(pdf_path)
    sections = [
        f"Source file: {pdf_path.name}",
        f"Pages: {document.page_count}",
        "",
    ]

    for page_number, page in enumerate(document, start=1):
        page_text = page.get_text("text").strip()
        sections.append(f"===== PAGE {page_number} =====")
        sections.append(page_text if page_text else "[No selectable text on this page]")
        sections.append("")

    return "\n".join(sections)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    pdf_files = sorted(PDF_DIR.glob("*.pdf"))

    if not pdf_files:
        raise SystemExit(f"No PDF files found in: {PDF_DIR}")

    for pdf_path in pdf_files:
        output_path = OUTPUT_DIR / f"{pdf_path.stem}.txt"
        output_path.write_text(extract_pdf(pdf_path), encoding="utf-8")
        print(f"Extracted {pdf_path.name} -> {output_path}")

    print(f"Finished. Processed {len(pdf_files)} PDF file(s).")


if __name__ == "__main__":
    main()
