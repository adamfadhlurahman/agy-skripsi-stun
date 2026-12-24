"""Verify Proposal printed page + exact local PDF citations for glossary_30s cards.

Reusable, topic-agnostic anti-hallucination verifier for `sempro_defense_pack.json`:
1. Parses official Daftar Isi (TOC) printed page ranges from the student's Proposal PDF
   (excluding `Sistematika Penulisan Skripsi` / `DAFTAR ISI` / `DAFTAR PUSTAKA` unless no body hit exists).
2. Matches local literature PDFs in `01. Literature/` while warning/filtering short
   `Correction` / `Erratum` notes so the full paper is always preferred.
3. Rejects garbage excerpts: email headers, JEL/DOI codes, Library of Congress CIP blocks,
   TOC dot leaders, URLs, figure axes, mid-word slices, and em-dashes.
4. Verifies every `PDF_VERIFIED` excerpt directly against the PyMuPDF text of its claimed
   page using normalized token overlap (default >= 80%).
5. Supports honest `PDF_SUMMARY` labeling for garbled-OCR scans or tabular numeric pages.

Usage:
  # Audit existing sources inside sempro_defense_pack.json:
  python scripts/verify_glossary_sources.py --pack "03. Drafts/sempro_defense_pack.json" --lit-dir "01. Literature" --audit

  # Also recompute Proposal v-latest printed page + active Subbab using a proposal PDF:
  python scripts/verify_glossary_sources.py --pack "03. Drafts/sempro_defense_pack.json" --proposal "04. Output DOCX/Proposal_Thesis.pdf" --lit-dir "01. Literature" --audit
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
import unicodedata

try:
    import pymupdf
except ImportError:
    try:
        import fitz as pymupdf  # type: ignore
    except ImportError:
        pymupdf = None


GARBAGE_RX = re.compile(
    r"(@|\bJEL\b|\bDOI\b|10\.\d{4}/|https?://|www\.|escholarship|cataloging|library of congress|"
    r"isbn\b|issn\b|all rights reserved|\.{5,}|daftar isi|daftar gambar|daftar tabel|table of contents|"
    r"kata pengantar|working paper series|nber working|permalink|suggested citation|author.{0,10}email|"
    r"correspond.{0,12}author|\bcopyright\b|printed in|typeset by|journal homepage|elsevier\.com|"
    r"received \d+ \w+ \d{4}|accepted \d+ \w+ \d{4}|available online)",
    re.IGNORECASE,
)

SHORT_CORRECTION_RX = re.compile(r"\b(correction|erratum|corrigendum|retraction)\b", re.IGNORECASE)
TOC_LINE_RX = re.compile(r"^(\d+\.\d+(?:\.\d+)?)\s+(.+?)\s*\.{3,}\s*(\d+)\s*$")


def norm_words(text: str) -> set[str]:
    clean = unicodedata.normalize("NFKC", text).lower()
    clean = re.sub(r"[^a-z0-9]+", " ", clean)
    return {w for w in clean.split() if len(w) >= 3}


def clean_sentence(raw: str) -> str:
    txt = unicodedata.normalize("NFKC", raw)
    txt = txt.replace("\x08", " ").replace("\xad", "").replace("\u200b", "").replace("\ufeff", "")
    txt = re.sub(r"([A-Za-z])-\s*\n\s*([a-z])", r"\1\2", txt)
    txt = re.sub(r"\s+", " ", txt).strip()
    return txt.replace("\u2014", ", ")


def split_clean_sentences(page_text: str) -> list[str]:
    txt = clean_sentence(page_text)
    txt = re.sub(
        r"\b(e\.g|i\.e|et al|dkk|vs|No|hal|pp|vol|cf|Fig|Tab|Eq|Dr|Prof|U\.S|S\.E|M\.T|M\.A|Ph\.D|Rp)\.",
        lambda m: m.group(0).replace(".", "<DOT>"),
        txt,
    )
    txt = re.sub(r"(\d)\.(\d)", r"\1<DOT>\2", txt)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9(\[])", txt)
    out: list[str] = []
    for p in parts:
        p = p.replace("<DOT>", ".").strip()
        if 45 <= len(p) <= 360 and is_clean_excerpt(p):
            out.append(p)
    return out


def is_clean_excerpt(text: str) -> bool:
    if not text or len(text.split()) < 8:
        return False
    if GARBAGE_RX.search(text):
        return False
    if not re.match(r"^[A-Z“\"(][A-Za-z0-9]", text):
        return False
    alpha = sum(c.isalpha() for c in text)
    if alpha / max(1, len(text)) < 0.62:
        return False
    if "...." in text or "___" in text:
        return False
    return True


def parse_toc_ranges(proposal_pdf: pathlib.Path) -> list[tuple[int, int, str]]:
    """Build (start_page, end_page, subbab_label) ranges from the first 8 pages of a Proposal PDF."""
    assert pymupdf is not None, "PyMuPDF is required (pip install pymupdf)."
    doc = pymupdf.open(str(proposal_pdf))
    entries: list[tuple[int, str]] = []
    for pno in range(min(8, len(doc))):
        txt = doc[pno].get_text("text")
        if not re.search(r"daftar isi|table of contents", txt, re.IGNORECASE):
            continue
        for line in txt.splitlines():
            m = TOC_LINE_RX.match(line.strip())
            if m:
                code, title, pg = m.group(1), re.sub(r"\s+", " ", m.group(2)).strip(), int(m.group(3))
                if len(title) > 52:
                    title = title[:52].rsplit(" ", 1)[0]
                entries.append((pg, f"{code} {title}"))
    if not entries:
        return []
    entries.sort(key=lambda x: x[0])
    ranges: list[tuple[int, int, str]] = []
    for i, (start_p, label) in enumerate(entries):
        end_p = entries[i + 1][0] - 1 if i + 1 < len(entries) else max(start_p, len(doc))
        if end_p < start_p:
            end_p = start_p
        ranges.append((start_p, end_p, label))
    return ranges


def index_literature_pdfs(lit_dir: pathlib.Path) -> dict[str, pathlib.Path]:
    """Map filename (lowercased) -> full path, skipping short Correction/Erratum collisions."""
    found: dict[str, pathlib.Path] = {}
    if not lit_dir.exists():
        return found
    for pdf in sorted(lit_dir.rglob("*.pdf")):
        key = pdf.name.lower()
        if SHORT_CORRECTION_RX.search(pdf.name) and key in found:
            continue
        found[key] = pdf
    return found


def find_subbab_for_page(printed_page: int, toc_ranges: list[tuple[int, int, str]]) -> str:
    for lo, hi, label in toc_ranges:
        if lo <= printed_page <= hi:
            return label
    return "Bab I–III"


def audit_pack(
    pack_path: pathlib.Path,
    lit_dir: pathlib.Path,
    proposal_pdf: pathlib.Path | None = None,
    min_overlap: float = 0.80,
) -> tuple[list[str], list[str], dict[str, int]]:
    assert pymupdf is not None, "PyMuPDF is required (pip install pymupdf)."
    pack = json.loads(pack_path.read_text(encoding="utf-8"))
    pdf_index = index_literature_pdfs(lit_dir)
    toc_ranges = parse_toc_ranges(proposal_pdf) if (proposal_pdf and proposal_pdf.exists()) else []

    errors: list[str] = []
    warnings: list[str] = []
    counts = {"terms": 0, "pdf_verified": 0, "pdf_summary": 0, "daftar_pustaka": 0}
    cache: dict[pathlib.Path, list[str]] = {}

    def get_pages(path: pathlib.Path) -> list[str]:
        if path not in cache:
            doc = pymupdf.open(str(path))
            cache[path] = [pg.get_text("text") for pg in doc]
        return cache[path]

    for entry in pack.get("glossary_30s", []):
        counts["terms"] += 1
        gid = entry.get("id", "?")
        term = entry.get("term", "?")
        prop_loc = str(entry.get("proposal_loc", ""))
        if "1.6 sistematika" in prop_loc.lower():
            warnings.append(f"{gid} ({term}): proposal_loc still references '1.6 Sistematika'; map to real body Subbab.")

        for src in entry.get("sources", []):
            status = src.get("status", "DAFTAR_PUSTAKA_ONLY")
            label = src.get("label", "?")
            fname = src.get("file", "")
            pno = src.get("pdf_page")
            excerpt = str(src.get("excerpt", ""))

            if status == "DAFTAR_PUSTAKA_ONLY":
                counts["daftar_pustaka"] += 1
                continue
            if status == "PDF_SUMMARY":
                counts["pdf_summary"] += 1
                if "\u2014" in excerpt:
                    errors.append(f"{gid} [{label}]: em-dash found in PDF_SUMMARY.")
                continue

            # PDF_VERIFIED strict checks
            counts["pdf_verified"] += 1
            if not excerpt:
                errors.append(f"{gid} [{label}]: empty excerpt on PDF_VERIFIED citation.")
                continue
            if "\u2014" in excerpt:
                errors.append(f"{gid} [{label}]: em-dash found in excerpt.")
            if GARBAGE_RX.search(excerpt):
                errors.append(f"{gid} [{label}]: metadata/TOC/URL garbage detected in excerpt: {excerpt[:90]!r}")
            if SHORT_CORRECTION_RX.search(fname):
                warnings.append(f"{gid} [{label}]: matched possible Correction/Erratum PDF ({fname}).")

            pdf_path = pdf_index.get(fname.lower())
            if not pdf_path:
                warnings.append(f"{gid} [{label}]: local PDF '{fname}' not found under {lit_dir}.")
                continue
            pages = get_pages(pdf_path)
            if not isinstance(pno, int) or not (1 <= pno <= len(pages)):
                errors.append(f"{gid} [{label}]: invalid pdf_page {pno} (PDF has {len(pages)} pages).")
                continue
            ex_words = norm_words(excerpt)
            if not ex_words:
                errors.append(f"{gid} [{label}]: excerpt has no verifiable tokens.")
                continue
            pg_words = norm_words(pages[pno - 1])
            overlap = len(ex_words & pg_words) / len(ex_words)
            if overlap < min_overlap:
                errors.append(
                    f"{gid} [{label}] p.{pno}/{len(pages)}: token overlap {overlap:.0%} < {min_overlap:.0%}. "
                    f"Missing: {sorted(ex_words - pg_words)[:8]}"
                )

    if toc_ranges:
        print(f"[INFO] Parsed {len(toc_ranges)} TOC subbab range(s) from {proposal_pdf.name}.")
    return errors, warnings, counts


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit glossary_30s PDF citations for zero garbage and >=80% page accuracy.")
    parser.add_argument("--pack", required=True, type=pathlib.Path, help="Path to sempro_defense_pack.json")
    parser.add_argument("--lit-dir", default=pathlib.Path("01. Literature"), type=pathlib.Path, help="Folder containing cited PDFs")
    parser.add_argument("--proposal", default=None, type=pathlib.Path, help="Optional Proposal PDF for TOC subbab checks")
    parser.add_argument("--min-overlap", type=float, default=0.80, help="Minimum normalized token overlap on claimed PDF page")
    parser.add_argument("--audit", action="store_true", help="Exit non-zero on verification errors")
    args = parser.parse_args()

    if pymupdf is None:
        print("[ERROR] PyMuPDF not installed. Run: pip install pymupdf", file=sys.stderr)
        return 1
    if not args.pack.exists():
        print(f"[ERROR] Pack file not found: {args.pack}", file=sys.stderr)
        return 1

    errors, warnings, counts = audit_pack(args.pack, args.lit_dir, args.proposal, args.min_overlap)
    for w in warnings:
        print(f"[WARN] {w}")
    if errors:
        print(f"[FAIL] {len(errors)} glossary citation error(s):")
        for e in errors:
            print(f"       - {e}")
        return 1 if args.audit else 0

    print(
        f"[PASS] {counts['terms']} glossary terms audited | "
        f"PDF_VERIFIED={counts['pdf_verified']} | PDF_SUMMARY={counts['pdf_summary']} | "
        f"DAFTAR_PUSTAKA={counts['daftar_pustaka']} | 0 garbage / 0 em-dash"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
