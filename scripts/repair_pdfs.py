from pathlib import Path

PDF_HEADER = b"%PDF-1.4\n"
PDF_FOOTER = b"\n%%EOF\n"


def escape_pdf_text(text: str) -> str:
    return text.replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)').replace('\r', '')


def build_pdf_bytes(text: str) -> bytes:
    lines = text.splitlines()
    lines = [escape_pdf_text(line) for line in lines]
    stream_lines = ["BT", "/F1 12 Tf", "72 750 Td"]
    for i, line in enumerate(lines):
        stream_lines.append(f"({line}) Tj")
        if i != len(lines) - 1:
            stream_lines.append("T*")
    stream_lines.append("ET")
    stream = "\n".join(stream_lines).encode("latin-1")

    objects = []
    objects.append((1, b"<< /Type /Catalog /Pages 2 0 R >>"))
    objects.append((2, b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>"))
    objects.append((3, b"<< /Type /Page /Parent 2 0 R /Resources << /Font << /F1 4 0 R>> >> /MediaBox [0 0 612 792] /Contents 5 0 R >>"))
    objects.append((4, b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"))
    objects.append((5, f"<< /Length {len(stream)} >>".encode("latin-1")))

    # Build PDF body with placeholders for positions
    body = bytearray()
    xref_positions = []
    body.extend(PDF_HEADER)
    for obj_num, obj_content in objects:
        xref_positions.append(len(body))
        body.extend(f"{obj_num} 0 obj\n".encode("latin-1"))
        if obj_num == 5:
            body.extend(obj_content)
            body.extend(b"\nstream\n")
            body.extend(stream)
            body.extend(b"\nendstream\nendobj\n")
        else:
            body.extend(obj_content)
            body.extend(b"\nendobj\n")

    xref_offset = len(body)
    body.extend(b"xref\n0 6\n")
    body.extend(b"0000000000 65535 f \n")
    for pos in xref_positions:
        body.extend(f"{pos:010d} 00000 n \n".encode("latin-1"))

    trailer = f"trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n{xref_offset}\n".encode("latin-1")
    body.extend(trailer)
    body.extend(PDF_FOOTER)
    return bytes(body)


def repair_text_pdf(path: Path, backup: bool = True) -> bool:
    raw = path.read_bytes()
    if raw.startswith(b"b'%PDF-'"):
        prefix = b"b'%PDF-'"
        suffix = b"\r\n"
    elif raw.startswith(b"%PDF-"):
        prefix = b"%PDF-"
        suffix = b"\r\n"
    else:
        return False

    # Extract the text after the header line if the file looks like the malformed pattern.
    if prefix == b"b'%PDF-'":
        # skip the literal bytes prefix and following newline
        parts = raw.split(suffix, 1)
        if len(parts) != 2:
            return False
        text_bytes = parts[1]
    else:
        text_bytes = raw[len(prefix):]
    try:
        text = text_bytes.decode("utf-8", errors="replace")
    except Exception:
        return False

    if backup:
        bak_path = path.with_suffix(path.suffix + ".bak")
        if not bak_path.exists():
            bak_path.write_bytes(raw)

    fixed = build_pdf_bytes(text)
    path.write_bytes(fixed)
    return True


def main():
    root = Path("data")
    repaired = 0
    skipped = 0
    for pdf_path in sorted(root.rglob("*.pdf")):
        print(f"Checking {pdf_path}")
        if repair_text_pdf(pdf_path):
            print(f"Repaired {pdf_path}")
            repaired += 1
        else:
            print(f"Skipped {pdf_path} (not repairable)")
            skipped += 1
    print(f"Done. Repaired={repaired}, skipped={skipped}")


if __name__ == "__main__":
    main()
