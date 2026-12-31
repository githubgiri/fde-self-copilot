"""Minimal text PDF writer (no third-party libraries). Produces real text-layer PDFs that
pdftotext, Textract and Bedrock can read. Helvetica, A4, simple line wrapping, multi-page."""
from __future__ import annotations

import textwrap


def _esc(s: str) -> str:
    s = s.encode("latin-1", "replace").decode("latin-1")
    return s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def write_pdf(path, lines, title="", font_size=10, wrap=95):
    """lines: list of str. A line starting with '# ' is drawn bold and larger."""
    flat = []
    for ln in lines:
        if ln.startswith("# "):
            flat.append(("B", ln[2:]))
        elif not ln.strip():
            flat.append(("R", ""))
        else:
            for w in textwrap.wrap(ln, wrap) or [""]:
                flat.append(("R", w))
    per_page, lead = 60, font_size + 3
    pages = [flat[i:i + per_page] for i in range(0, len(flat), per_page)] or [[]]

    objs = []  # index 0 -> object 1

    def add(b: bytes) -> int:
        objs.append(b)
        return len(objs)

    font_r = add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
    font_b = add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")
    pages_id = len(objs) + 1 + 2 * len(pages)  # reserved after content/page objects
    page_ids = []
    for pg in pages:
        y, ops = 800, []
        for style, txt in pg:
            size = font_size + 3 if style == "B" else font_size
            f = "/F2" if style == "B" else "/F1"
            ops.append(f"BT {f} {size} Tf 50 {y} Td ({_esc(txt)}) Tj ET")
            y -= lead + (4 if style == "B" else 0)
        stream = "\n".join(ops).encode("latin-1")
        cid = add(b"<< /Length %d >>\nstream\n" % len(stream) + stream + b"\nendstream")
        pid = add(("<< /Type /Page /Parent %d 0 R /MediaBox [0 0 595 842] /Contents %d 0 R "
                   "/Resources << /Font << /F1 %d 0 R /F2 %d 0 R >> >> >>" % (pages_id, cid, font_r, font_b)).encode())
        page_ids.append(pid)
    kids = " ".join(f"{p} 0 R" for p in page_ids)
    assert add(f"<< /Type /Pages /Kids [{kids}] /Count {len(page_ids)} >>".encode()) == pages_id
    info = add(f"<< /Title ({_esc(title)}) /Producer (sdc minipdf, synthetic data) >>".encode())
    catalog = add(f"<< /Type /Catalog /Pages {pages_id} 0 R >>".encode())

    out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = []
    for i, b in enumerate(objs, 1):
        offsets.append(len(out))
        out += f"{i} 0 obj\n".encode() + b + b"\nendobj\n"
    xref = len(out)
    out += f"xref\n0 {len(objs) + 1}\n0000000000 65535 f \n".encode()
    for o in offsets:
        out += f"{o:010d} 00000 n \n".encode()
    out += (f"trailer\n<< /Size {len(objs) + 1} /Root {catalog} 0 R /Info {info} 0 R >>\n"
            f"startxref\n{xref}\n%%EOF\n").encode()
    with open(path, "wb") as f:
        f.write(out)
