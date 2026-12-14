"""Config-driven Consultation Form & PER-9/PKN/2020 Routing Slip DOCX builder.

Default mode (`proposal_form`) builds the standalone one-page-style (auto-paging
when long) **Formulir Konsultasi Penyusunan Proposal Skripsi Dengan Dosen Pembimbing**
without an outer page frame (`bingkai`), using `NIM`, narrative paragraph prose
(no bullet lists unless explicitly requested), repeated table headers, and a clean
signature block ready for physical or digital signature (TTE).

Optional mode (`routing_slip`, Option C) builds the complete official
**Routing Slip Penyusunan Skripsi** (Cover + Sections A-R) per PER-9/PKN/2020
Annex II using `NPM`, automatically pre-populating Section D from the student's
proposal consultation log.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from datetime import datetime, timezone

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor


PLACEHOLDER_MARKERS = ("[full student name]", "[student id", "[advisor name]", "[program chair", "[field of study", "[full thesis title]")

FORBIDDEN_BULLET_RE = re.compile(r"(?m)^\s*(?:[-*\u2022]|\d+[.)])\s+")
FORBIDDEN_PRONOUN_RE = re.compile(r"\b(saya|aku|kita|kami|anda|kamu|engkau)\b", re.I)


def _is_placeholder(val: str | None) -> bool:
    s = (val or "").strip()
    if not s:
        return True
    low = s.lower()
    return any(m in low for m in PLACEHOLDER_MARKERS)


def _first_real(*candidates: str | None) -> str:
    """Return the first non-empty, non-placeholder string."""
    for c in candidates:
        s = (c or "").strip()
        if s and not _is_placeholder(s):
            return s
    return ""


def _set_run_font(
    run,
    font_name: str = "Arial",
    size_pt: float = 11.0,
    bold: bool = False,
    italic: bool = False,
) -> None:
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = RGBColor(0, 0, 0)
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("ascii", "eastAsia", "hAnsi", "cs"):
        rFonts.set(qn(f"w:{attr}"), font_name)


def _append_rich_text(paragraph, text: str, font_name: str = "Arial", size_pt: float = 11.0, base_bold: bool = False) -> None:
    """Render inline *italic* and **bold** spans cleanly."""
    toks = re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text or "")
    for tok in toks:
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            _set_run_font(paragraph.add_run(tok[2:-2]), font_name=font_name, size_pt=size_pt, bold=True)
        elif tok.startswith("*") and tok.endswith("*"):
            _set_run_font(paragraph.add_run(tok[1:-1]), font_name=font_name, size_pt=size_pt, bold=base_bold, italic=True)
        else:
            _set_run_font(paragraph.add_run(tok), font_name=font_name, size_pt=size_pt, bold=base_bold)


def _set_table_borders(table, sz: int = 4, color: str = "000000") -> None:
    tblPr = table._tbl.tblPr
    old = tblPr.find(qn("w:tblBorders"))
    if old is not None:
        tblPr.remove(old)
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(borders)


def _set_borderless_table(table) -> None:
    tblPr = table._tbl.tblPr
    old = tblPr.find(qn("w:tblBorders"))
    if old is not None:
        tblPr.remove(old)
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/>'
        '<w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/>'
        "</w:tblBorders>"
    )
    tblPr.append(borders)


def _set_cell_margins(cell, top_dxa: int = 90, bottom_dxa: int = 90, left_dxa: int = 120, right_dxa: int = 120) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    old = tcPr.find(qn("w:tcMar"))
    if old is not None:
        tcPr.remove(old)
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top_dxa}" w:type="dxa"/>'
        f'<w:left w:w="{left_dxa}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom_dxa}" w:type="dxa"/>'
        f'<w:right w:w="{right_dxa}" w:type="dxa"/>'
        f"</w:tcMar>"
    )
    tcPr.append(tcMar)


def _set_row_flags(row, is_header: bool = False, cant_split: bool = True, min_height_cm: float | None = None) -> None:
    trPr = row._tr.get_or_add_trPr()
    if is_header and trPr.find(qn("w:tblHeader")) is None:
        trPr.append(OxmlElement("w:tblHeader"))
    if cant_split and trPr.find(qn("w:cantSplit")) is None:
        trPr.append(OxmlElement("w:cantSplit"))
    if min_height_cm is not None:
        old_h = trPr.find(qn("w:trHeight"))
        if old_h is not None:
            trPr.remove(old_h)
        dxa = int(round(min_height_cm * 566.9291))
        trPr.append(parse_xml(f'<w:trHeight {nsdecls("w")} w:val="{dxa}" w:hRule="atLeast"/>'))


def _set_col_widths(table, widths_cm: list[float]) -> None:
    table.autofit = False
    tblPr = table._tbl.tblPr
    old_layout = tblPr.find(qn("w:tblLayout"))
    if old_layout is not None:
        tblPr.remove(old_layout)
    tblPr.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
    for row in table.rows:
        for idx, w_cm in enumerate(widths_cm):
            row.cells[idx].width = Cm(w_cm)


def _fill_cell(
    cell,
    text: str,
    font_name: str = "Arial",
    size_pt: float = 10.5,
    bold: bool = False,
    align=WD_ALIGN_PARAGRAPH.LEFT,
    valign=WD_ALIGN_VERTICAL.TOP,
    line_spacing: float = 1.15,
    pad_top: int = 100,
    pad_bottom: int = 100,
    pad_left: int = 130,
    pad_right: int = 130,
) -> None:
    cell.vertical_alignment = valign
    _set_cell_margins(cell, pad_top, pad_bottom, pad_left, pad_right)
    paras_text = [p.strip() for p in re.split(r"\n{2,}", (text or "").strip()) if p.strip()]
    if not paras_text:
        paras_text = [""]
    for idx, ptxt in enumerate(paras_text):
        p = cell.paragraphs[0] if idx == 0 else cell.add_paragraph()
        p.alignment = align
        pf = p.paragraph_format
        pf.first_line_indent = Cm(0)
        pf.left_indent = Cm(0)
        pf.space_before = Pt(0)
        pf.space_after = Pt(4 if idx < len(paras_text) - 1 else 0)
        pf.line_spacing = line_spacing
        if "\n" in ptxt:
            lines = ptxt.splitlines()
            for li, line in enumerate(lines):
                if li > 0:
                    p.add_run().add_break()
                _append_rich_text(p, line, font_name=font_name, size_pt=size_pt, base_bold=bold)
        else:
            _append_rich_text(p, ptxt, font_name=font_name, size_pt=size_pt, base_bold=bold)


def _sync_core_props(doc: Document, author_name: str, title: str) -> None:
    cp = doc.core_properties
    clean_author = "PKN STAN Student" if _is_placeholder(author_name) else author_name.strip()
    cp.author = clean_author
    cp.last_modified_by = clean_author
    cp.title = title
    cp.modified = datetime.now(timezone.utc).replace(tzinfo=None)


def validate_sessions(sessions: list[dict], allow_bullets: bool = False) -> list[str]:
    warnings: list[str] = []
    if len(sessions) < 2:
        warnings.append(
            f"[PERINGATAN PER-9] Baru tercatat {len(sessions)} sesi bimbingan proposal. "
            "PER-9/PKN/2020 Pasal 6 ayat (9) huruf a mensyaratkan paling sedikit 2 kali pembimbingan proposal."
        )
    for idx, s in enumerate(sessions, 1):
        tgl = (s.get("tanggal") or "").strip()
        desc = (s.get("kegiatan_pembahasan") or s.get("kegiatan") or "").strip()
        if not tgl:
            warnings.append(f"[KELENGKAPAN] Sesi ke-{idx}: Tanggal pelaksanaan masih kosong.")
        if not desc:
            warnings.append(f"[KELENGKAPAN] Sesi ke-{idx}: Kolom Kegiatan/Pembahasan masih kosong.")
        if desc and not allow_bullets and FORBIDDEN_BULLET_RE.search(desc):
            raise ValueError(
                f"Sesi ke-{idx} mengandung format bullet/poin. Sesuai pakem form, ubah Kegiatan/Pembahasan "
                "menjadi narasi paragraf mengalir (atau jalankan dengan --allow-bullets jika user memang meminta poin)."
            )
        if "\u2014" in desc:
            raise ValueError(f"Sesi ke-{idx} mengandung em-dash ('—'). Ganti dengan koma atau tanda baca baku.")
        if desc and FORBIDDEN_PRONOUN_RE.search(desc):
            warnings.append(f"[GAYA BAHASA] Sesi ke-{idx}: Hindari kata ganti orang pertama/kedua (saya/aku/kita/kami/Anda).")
    return warnings


def _format_narrative_entry(session: dict) -> str:
    """Combine optional topic + discussion text cleanly as paragraph prose (no bullets)."""
    desc = (session.get("kegiatan_pembahasan") or session.get("kegiatan") or "").strip()
    topik = (session.get("topik") or "").strip()
    if topik and desc:
        if desc.lower().startswith(topik.lower().rstrip(".")):
            return desc
        t_clean = topik.rstrip(".")
        return f"**{t_clean}.** {desc}"
    return desc or topik


def build_proposal_form_docx(
    data: dict,
    cfg: dict,
    out_path: pathlib.Path,
    allow_bullets: bool = False,
) -> list[str]:
    mhs = cfg.get("mahasiswa", {})
    nama = _first_real(data.get("nama"), mhs.get("nama"))
    nim = _first_real(data.get("nim"), mhs.get("nim"), mhs.get("npm"))
    sessions = data.get("sessions") or []

    warnings = validate_sessions(sessions, allow_bullets=allow_bullets) if sessions else [
        "[INFO] Data sesi bimbingan kosong; menghasilkan templat kosong dengan baris contoh 1, 2, 3 dst."
    ]

    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.2)
    sec.bottom_margin = Cm(2.2)
    sec.left_margin = Cm(2.5)
    sec.right_margin = Cm(2.5)

    # Clean blank header/footer (standalone form matching reference screenshot, no outer page box)
    sec.header.is_linked_to_previous = False
    sec.footer.is_linked_to_previous = False

    # Centered 2-line title matching reference form
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(14)
    p_title.paragraph_format.line_spacing = 1.15
    _set_run_font(p_title.add_run("FORMULIR KONSULTASI PENYUSUNAN PROPOSAL SKRIPSI\n"), font_name="Arial", size_pt=11.5, bold=True)
    _set_run_font(p_title.add_run("DENGAN DOSEN PEMBIMBING"), font_name="Arial", size_pt=11.5, bold=True)

    # 4-column table (16.0 cm total width = 21 - 2.5 - 2.5)
    col_widths = [2.3, 7.8, 3.2, 2.7]
    rows_count = max(len(sessions), 3) if not sessions else len(sessions)
    tbl = doc.add_table(rows=1 + rows_count, cols=4)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_table_borders(tbl, sz=4, color="000000")

    headers = [
        "Bimbingan\nke-",
        "Kegiatan/Pembahasan",
        "Tanggal\nPelaksanaan",
        "Paraf Dosen\nPembimbing",
    ]
    _set_row_flags(tbl.rows[0], is_header=True, cant_split=True, min_height_cm=1.05)
    for c_idx, h_txt in enumerate(headers):
        _fill_cell(
            tbl.rows[0].cells[c_idx],
            h_txt,
            font_name="Arial",
            size_pt=10.5,
            bold=True,
            align=WD_ALIGN_PARAGRAPH.CENTER,
            valign=WD_ALIGN_VERTICAL.CENTER,
            line_spacing=1.1,
            pad_top=80,
            pad_bottom=80,
            pad_left=80,
            pad_right=80,
        )

    if not sessions:
        sample_rows = [
            ("1", "", "", ""),
            ("2", "", "", ""),
            ("3", "dst.", "", ""),
        ]
        for r_idx, tup in enumerate(sample_rows, 1):
            _set_row_flags(tbl.rows[r_idx], is_header=False, cant_split=True, min_height_cm=1.55)
            _fill_cell(tbl.rows[r_idx].cells[0], tup[0], font_name="Arial", size_pt=10.5, align=WD_ALIGN_PARAGRAPH.CENTER, valign=WD_ALIGN_VERTICAL.CENTER)
            _fill_cell(tbl.rows[r_idx].cells[1], tup[1], font_name="Arial", size_pt=10.5, align=WD_ALIGN_PARAGRAPH.LEFT, valign=WD_ALIGN_VERTICAL.CENTER)
            _fill_cell(tbl.rows[r_idx].cells[2], tup[2], font_name="Arial", size_pt=10.5, align=WD_ALIGN_PARAGRAPH.CENTER, valign=WD_ALIGN_VERTICAL.CENTER)
            _fill_cell(tbl.rows[r_idx].cells[3], tup[3], font_name="Arial", size_pt=10.5, align=WD_ALIGN_PARAGRAPH.CENTER, valign=WD_ALIGN_VERTICAL.CENTER)
    else:
        for r_idx, sess in enumerate(sessions, 1):
            ke = str(sess.get("bimbingan_ke") or r_idx)
            narrative = _format_narrative_entry(sess)
            tgl = (sess.get("tanggal") or "").strip()
            paraf = (sess.get("paraf") or "").strip()
            min_h = 1.85 if len(sessions) <= 4 else 1.45
            _set_row_flags(tbl.rows[r_idx], is_header=False, cant_split=True, min_height_cm=min_h)
            _fill_cell(tbl.rows[r_idx].cells[0], ke, font_name="Arial", size_pt=10.5, align=WD_ALIGN_PARAGRAPH.CENTER, valign=WD_ALIGN_VERTICAL.CENTER)
            _fill_cell(tbl.rows[r_idx].cells[1], narrative, font_name="Arial", size_pt=10.0, align=WD_ALIGN_PARAGRAPH.LEFT, valign=WD_ALIGN_VERTICAL.TOP, line_spacing=1.18)
            _fill_cell(tbl.rows[r_idx].cells[2], tgl, font_name="Arial", size_pt=10.0, align=WD_ALIGN_PARAGRAPH.CENTER, valign=WD_ALIGN_VERTICAL.CENTER)
            _fill_cell(tbl.rows[r_idx].cells[3], paraf, font_name="Arial", size_pt=10.0, align=WD_ALIGN_PARAGRAPH.CENTER, valign=WD_ALIGN_VERTICAL.CENTER)

    _set_col_widths(tbl, col_widths)

    # Statement verbatim below table
    p_stmt = doc.add_paragraph()
    p_stmt.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf_stmt = p_stmt.paragraph_format
    pf_stmt.space_before = Pt(14)
    pf_stmt.space_after = Pt(18)
    pf_stmt.line_spacing = 1.2
    pf_stmt.keep_with_next = True
    _set_run_font(
        p_stmt.add_run(
            "Dengan ini saya menyatakan bahwa lembar konsultasi penyusunan skripsi ini telah diisi "
            "dengan sebenar-benarnya dan dapat dipertanggungjawabkan."
        ),
        font_name="Arial",
        size_pt=10.5,
    )

    # Right-aligned signature column positioned cleanly at ~10.0 cm left indent
    p_mhs = doc.add_paragraph()
    p_mhs.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_mhs.paragraph_format.left_indent = Cm(10.0)
    p_mhs.paragraph_format.space_before = Pt(0)
    p_mhs.paragraph_format.space_after = Pt(46)
    p_mhs.paragraph_format.keep_with_next = True
    _set_run_font(p_mhs.add_run("Mahasiswa"), font_name="Arial", size_pt=10.5)

    p_id = doc.add_paragraph()
    p_id.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_id.paragraph_format.left_indent = Cm(10.0)
    p_id.paragraph_format.space_before = Pt(0)
    p_id.paragraph_format.space_after = Pt(0)
    p_id.paragraph_format.line_spacing = 1.15
    name_line = "........................................" if _is_placeholder(nama) else nama
    nim_line = "NIM..................................." if _is_placeholder(nim) else f"NIM {nim}"
    _set_run_font(p_id.add_run(f"{name_line}\n"), font_name="Arial", size_pt=10.5)
    _set_run_font(p_id.add_run(nim_line), font_name="Arial", size_pt=10.5)

    _sync_core_props(doc, nama, "Formulir Konsultasi Penyusunan Proposal Skripsi")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_path))
    return warnings


def _add_sec_heading(doc: Document, title: str) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(11)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    _set_run_font(p.add_run(title), font_name="Arial", size_pt=9.5, bold=True)


def _add_simple_grid(
    doc: Document,
    headers: list[str],
    widths_cm: list[float],
    rows: list[list[str]],
    center_cols: set[int] | None = None,
    row_height_cm: float = 0.8,
) -> None:
    center_cols = center_cols or set()
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_table_borders(tbl, sz=4, color="000000")
    _set_row_flags(tbl.rows[0], is_header=True, cant_split=True, min_height_cm=0.65)
    for ci, h in enumerate(headers):
        _fill_cell(
            tbl.rows[0].cells[ci],
            h,
            font_name="Arial",
            size_pt=9.0,
            bold=True,
            align=WD_ALIGN_PARAGRAPH.CENTER,
            valign=WD_ALIGN_VERTICAL.CENTER,
            pad_top=60,
            pad_bottom=60,
            pad_left=80,
            pad_right=80,
        )
    for ri, rdata in enumerate(rows, 1):
        _set_row_flags(tbl.rows[ri], is_header=False, cant_split=True, min_height_cm=row_height_cm)
        for ci, val in enumerate(rdata):
            _fill_cell(
                tbl.rows[ri].cells[ci],
                val,
                font_name="Arial",
                size_pt=9.0,
                bold=False,
                align=WD_ALIGN_PARAGRAPH.CENTER if ci in center_cols else WD_ALIGN_PARAGRAPH.LEFT,
                valign=WD_ALIGN_VERTICAL.CENTER if ci in center_cols else WD_ALIGN_VERTICAL.TOP,
                pad_top=60,
                pad_bottom=60,
                pad_left=80,
                pad_right=80,
            )
    if len(rows) <= 3:
        for ri in range(len(rows)):
            for cell in tbl.rows[ri].cells:
                for p in cell.paragraphs:
                    p.paragraph_format.keep_with_next = True
    _set_col_widths(tbl, widths_cm)


def build_routing_slip_docx(
    data: dict,
    cfg: dict,
    out_path: pathlib.Path,
    ws_root: pathlib.Path,
    allow_bullets: bool = False,
) -> list[str]:
    """Option C: Complete PER-9/PKN/2020 Annex II Routing Slip Penyusunan Skripsi (Sections A-R)."""
    mhs = cfg.get("mahasiswa", {})
    skr = cfg.get("skripsi", {})
    nama = _first_real(data.get("nama"), mhs.get("nama"))
    npm = _first_real(data.get("npm"), data.get("nim"), mhs.get("npm"), mhs.get("nim"))
    bidang = _first_real(data.get("bidang_skripsi"), mhs.get("bidang_studi"))
    prodi = _first_real(data.get("prodi"), mhs.get("prodi"))
    sem_ta = (data.get("semester_tahun_akademik") or "____ / ________").strip()
    judul = _first_real(skr.get("judul"))
    sessions = data.get("sessions") or []

    warnings = validate_sessions(sessions, allow_bullets=allow_bullets) if sessions else []

    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.0)
    sec.bottom_margin = Cm(2.0)
    sec.left_margin = Cm(2.3)
    sec.right_margin = Cm(2.3)  # content width = 16.4 cm

    # Cover Page (PER-9 p.69) without restrictive outer frame border
    p_top = doc.add_paragraph()
    p_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_top.paragraph_format.space_before = Pt(18)
    p_top.paragraph_format.space_after = Pt(28)
    _set_run_font(p_top.add_run("ROUTING SLIP\n"), font_name="Arial", size_pt=16, bold=True, italic=True)
    _set_run_font(p_top.add_run("PENYUSUNAN SKRIPSI"), font_name="Arial", size_pt=16, bold=True)

    logo_rel = cfg.get("presentation", {}).get("campus_logo") or "templates/pptx_assets/logo_pknstan.png"
    logo_path = ws_root / logo_rel
    if logo_path.exists():
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(12)
        p_logo.paragraph_format.space_after = Pt(36)
        p_logo.add_run().add_picture(str(logo_path), width=Cm(5.0))

    id_rows = [
        ("Nama Mahasiswa", "................................................" if _is_placeholder(nama) else nama),
        ("Nomor Pokok Mahasiswa", "................................................" if _is_placeholder(npm) else npm),
        ("Bidang Skripsi", "................................................" if _is_placeholder(bidang) else bidang),
        ("Program Studi", "................................................" if _is_placeholder(prodi) else prodi),
        ("Semester/Tahun Akademik", sem_ta),
    ]
    tbl_cov = doc.add_table(rows=len(id_rows), cols=3)
    tbl_cov.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_borderless_table(tbl_cov)
    for idx, (k, v) in enumerate(id_rows):
        _set_row_flags(tbl_cov.rows[idx], cant_split=True, min_height_cm=0.75)
        _fill_cell(tbl_cov.rows[idx].cells[0], k, font_name="Arial", size_pt=10.5, bold=True, pad_top=40, pad_bottom=40)
        _fill_cell(tbl_cov.rows[idx].cells[1], ":", font_name="Arial", size_pt=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, pad_top=40, pad_bottom=40)
        _fill_cell(tbl_cov.rows[idx].cells[2], v, font_name="Arial", size_pt=10.5, pad_top=40, pad_bottom=40)
    _set_col_widths(tbl_cov, [5.2, 0.5, 9.5])

    doc.add_page_break()

    # Section A
    _add_sec_heading(doc, "A. MASA PERSIAPAN SKRIPSI")
    _add_simple_grid(
        doc,
        ["No.", "Kegiatan", "Tgl Pelaksanaan", "Keterangan*)"],
        [1.1, 8.3, 3.6, 3.4],
        [
            ["1", "Pengarahan Penyusunan Skripsi", "", ""],
            ["2", "Pengarahan Penyusunan Skripsi II", "", ""],
            ["3", "Pembekalan Penyusunan Skripsi", "", ""],
        ],
        center_cols={0, 2, 3},
        row_height_cm=0.65,
    )
    p_fn_a = doc.add_paragraph()
    p_fn_a.paragraph_format.space_before = Pt(2)
    p_fn_a.paragraph_format.space_after = Pt(4)
    _set_run_font(p_fn_a.add_run("*) Diisi Hadir/Tidak Hadir"), font_name="Arial", size_pt=8.5)

    # Section B
    _add_sec_heading(doc, "B. PENGISIAN RENCANA/PROPOSAL SKRIPSI")
    _add_simple_grid(
        doc,
        ["No.", "Kegiatan", "Tgl Pelaksanaan"],
        [1.1, 10.8, 4.5],
        [
            ["1", "Pengajuan Judul Proposal Skripsi", ""],
            ["2", "Pengisian deskripsi rencana/Proposal Skripsi", ""],
        ],
        center_cols={0, 2},
        row_height_cm=0.65,
    )

    # Section C
    _add_sec_heading(doc, "C. KONSULTASI TOPIK SKRIPSI DENGAN DOSEN PEMBIMBING")
    topik_rows = data.get("konsultasi_topik") or [["1", "", "", ""], ["2", "", "", ""]]
    _add_simple_grid(doc, ["No.", "Kegiatan", "Tgl Pelaksanaan", "Paraf Dosen"], [1.1, 8.8, 3.5, 3.0], topik_rows, center_cols={0, 2, 3}, row_height_cm=1.35)

    # Section D (pre-populated from proposal consultation sessions!)
    _add_sec_heading(doc, "D. KONSULTASI PROPOSAL SKRIPSI DENGAN DOSEN PEMBIMBING")
    if sessions:
        d_rows = [
            [str(s.get("bimbingan_ke") or i), _format_narrative_entry(s), (s.get("tanggal") or "").strip(), (s.get("paraf") or "").strip()]
            for i, s in enumerate(sessions, 1)
        ]
    else:
        d_rows = [["1", "", "", ""], ["2", "", "", ""]]
    _add_simple_grid(doc, ["No.", "Kegiatan/Pembahasan", "Tgl Pelaksanaan", "Paraf Dosen"], [1.1, 8.8, 3.5, 3.0], d_rows, center_cols={0, 2, 3}, row_height_cm=1.45)

    # Section E
    _add_sec_heading(doc, "E. PERSETUJUAN PROPOSAL OLEH DOSEN PEMBIMBING")
    _add_simple_grid(
        doc,
        ["Tanggal", "Dosen", "Paraf Dosen"],
        [3.2, 9.7, 3.5],
        [["", "Pembimbing Utama", ""], ["", "Pembimbing Pendamping (jika ada)", ""]],
        center_cols={0, 2},
        row_height_cm=0.75,
    )

    # Section F
    _add_sec_heading(doc, "F. PENGUMPULAN PROPOSAL")
    _add_simple_grid(
        doc,
        ["No.", "Tanggal", "Judul Proposal Final", "Paraf Petugas"],
        [1.1, 3.0, 9.3, 3.0],
        [["1", "", judul, ""]],
        center_cols={0, 1, 3},
        row_height_cm=1.0,
    )

    # Section G
    _add_sec_heading(doc, "G. SEMINAR PROPOSAL SKRIPSI DENGAN PEMBAHAS PROPOSAL")
    for label in ("Pembahas I", "Pembahas II"):
        p_lbl = doc.add_paragraph()
        p_lbl.paragraph_format.space_before = Pt(4)
        p_lbl.paragraph_format.space_after = Pt(2)
        p_lbl.paragraph_format.keep_with_next = True
        _set_run_font(p_lbl.add_run(f"Catatan {label}"), font_name="Arial", size_pt=9.0, bold=True)
        _add_simple_grid(
            doc,
            [f"Catatan {label}", "Keterangan"],
            [11.8, 4.6],
            [["", f"Dikonsultasikan Kembali Tanggal\n\n_______________________\n\nPersetujuan Dosen {label}\n\n_______________________"]],
            center_cols={1},
            row_height_cm=2.7,
        )

    # Section H-J
    _add_sec_heading(doc, "H. PENGESAHAN PROPOSAL OLEH PROGRAM STUDI")
    _add_simple_grid(doc, ["Tanggal Persetujuan", "Paraf"], [8.2, 8.2], [["", ""]], center_cols={0, 1}, row_height_cm=0.8)

    _add_sec_heading(doc, "I. PENGAJUAN SURAT PENGANTAR RISET")
    _add_simple_grid(doc, ["No.", "Tanggal Pengajuan", "Tanggal Penyerahan", "Instansi Tujuan"], [1.1, 4.1, 4.1, 7.1], [["1", "", "", ""], ["2", "", "", ""]], center_cols={0, 1, 2}, row_height_cm=0.65)

    _add_sec_heading(doc, "J. PELAKSANAAN RISET LAPANGAN (SURVEI, WAWANCARA, EKSPERIMEN, DLL)")
    _add_simple_grid(doc, ["No.", "Kegiatan", "Lokasi", "Tanggal Pelaksanaan"], [1.1, 6.8, 4.5, 4.0], [["1", "", "", ""], ["2", "", "", ""]], center_cols={0, 3}, row_height_cm=1.05)

    # Section K-L
    _add_sec_heading(doc, "K. KONSULTASI PENYUSUNAN SKRIPSI DENGAN PEMBIMBING UTAMA")
    skripsi_rows = data.get("konsultasi_skripsi_utama") or [[str(i), "", "", ""] for i in range(1, 7)]
    _add_simple_grid(doc, ["No.", "Kegiatan/Pembahasan", "Tgl Pelaksanaan", "Pengesahan"], [1.1, 8.8, 3.5, 3.0], skripsi_rows, center_cols={0, 2, 3}, row_height_cm=1.35)

    _add_sec_heading(doc, "L. KONSULTASI SKRIPSI DENGAN PEMBIMBING PENDAMPING (JIKA ADA)")
    _add_simple_grid(doc, ["No.", "Kegiatan/Pembahasan", "Tgl Pelaksanaan", "Pengesahan"], [1.1, 8.8, 3.5, 3.0], [["1", "", "", ""], ["2", "", "", ""]], center_cols={0, 2, 3}, row_height_cm=1.35)

    # Section M-R
    _add_sec_heading(doc, "M. PELAKSANAAN PENGUJIAN KEASLIAN SKRIPSI")
    _add_simple_grid(doc, ["No.", "Tanggal Pelaksanaan", "Indeks Kemiripan (%)", "Pengesahan*)"], [1.1, 5.1, 5.1, 5.1], [["1", "", "", ""]], center_cols={0, 1, 2, 3}, row_height_cm=0.75)
    p_fn_m = doc.add_paragraph()
    p_fn_m.paragraph_format.space_before = Pt(2)
    p_fn_m.paragraph_format.space_after = Pt(4)
    _set_run_font(p_fn_m.add_run("*) Pengesahan dilakukan oleh Tim Layanan Pengujian Keaslian"), font_name="Arial", size_pt=8.5)

    _add_sec_heading(doc, "N. PENGUMPULAN SKRIPSI SEBELUM DIUJIKAN")
    _add_simple_grid(doc, ["No.", "Tanggal", "Judul Skripsi", "Paraf Petugas"], [1.1, 3.0, 9.3, 3.0], [["1", "", judul, ""]], center_cols={0, 1, 3}, row_height_cm=0.95)

    for sec_title in (
        "O. PELAKSANAAN UJIAN SKRIPSI TAHAP I",
        "P. PELAKSANAAN UJIAN SKRIPSI TAHAP II",
    ):
        _add_sec_heading(doc, sec_title)
        _add_simple_grid(
            doc,
            ["No.", "Tanggal Ujian", "Nama Dosen Penguji", "Keterangan", "Paraf"],
            [1.1, 3.2, 5.5, 4.4, 2.2],
            [["1", "", "", "Dosen Pembimbing", ""], ["2", "", "", "Ketua Penguji", ""], ["3", "", "", "Anggota Penguji", ""]],
            center_cols={0, 1, 4},
            row_height_cm=0.65,
        )

    _add_sec_heading(doc, "Q. PERSETUJUAN SKRIPSI YANG TELAH DIREVISI SETELAH DIUJIKAN")
    _add_simple_grid(
        doc,
        ["No.", "Tanggal", "Nama Dosen Penguji", "Keterangan", "Paraf Dosen"],
        [1.1, 3.2, 5.5, 4.4, 2.2],
        [["1", "", "", "Dosen Pembimbing", ""], ["2", "", "", "Ketua Penguji", ""], ["3", "", "", "Anggota Penguji", ""]],
        center_cols={0, 1, 4},
        row_height_cm=0.65,
    )

    _add_sec_heading(doc, "R. PENGUMPULAN SKRIPSI SERTA UNGGAH SKRIPSI FINAL")
    _add_simple_grid(
        doc,
        ["Tahap / Tanggal", "Judul Skripsi", "Jumlah", "Paraf Petugas"],
        [3.6, 8.2, 2.0, 2.6],
        [["Pengumpulan:\n________________", judul, "", ""], ["Unggah:\n________________", "", "", ""]],
        center_cols={0, 2, 3},
        row_height_cm=0.8,
    )

    p_stmt = doc.add_paragraph()
    p_stmt.paragraph_format.space_before = Pt(14)
    p_stmt.paragraph_format.space_after = Pt(18)
    p_stmt.paragraph_format.keep_with_next = True
    _set_run_font(
        p_stmt.add_run(
            "Dengan ini saya menyatakan bahwa lembar pemantauan penyusunan skripsi ini telah diisi "
            "dengan sebenar-benarnya dan dapat dipertanggungjawabkan."
        ),
        font_name="Arial",
        size_pt=9.5,
    )

    p_mhs = doc.add_paragraph()
    p_mhs.paragraph_format.left_indent = Cm(10.5)
    p_mhs.paragraph_format.space_after = Pt(42)
    p_mhs.paragraph_format.keep_with_next = True
    _set_run_font(p_mhs.add_run("Mahasiswa,"), font_name="Arial", size_pt=9.5)

    p_id = doc.add_paragraph()
    p_id.paragraph_format.left_indent = Cm(10.5)
    name_line = "................................." if _is_placeholder(nama) else nama
    npm_line = "NPM ........................." if _is_placeholder(npm) else f"NPM {npm}"
    _set_run_font(p_id.add_run(f"{name_line}\n{npm_line}"), font_name="Arial", size_pt=9.5)

    _sync_core_props(doc, nama, "Routing Slip Penyusunan Skripsi")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_path))
    return warnings


def verify_built_docx(docx_path: pathlib.Path, mode: str) -> None:
    doc = Document(str(docx_path))
    full_text = "\n".join(p.text for p in doc.paragraphs)
    for t in doc.tables:
        for r in t.rows:
            for c in r.cells:
                full_text += "\n" + c.text

    assert len(doc.tables) >= 1, "Expected at least one table"
    assert "\u2014" not in full_text, "Unexpected em-dash found in DOCX"
    if mode == "proposal_form":
        assert "FORMULIR KONSULTASI PENYUSUNAN PROPOSAL SKRIPSI" in full_text
        assert "NIM" in full_text
        assert "Bimbingan\nke-" in full_text or "Bimbingan" in full_text
        assert doc.sections[0]._sectPr.find(qn("w:pgBorders")) is None, "Outer page border must be absent"
        hdr = doc.tables[0].rows[0]._tr.find(qn("w:trPr"))
        assert hdr is not None and hdr.find(qn("w:tblHeader")) is not None, "Missing tblHeader on table row 0"
    else:
        assert "ROUTING SLIP" in full_text
        assert "NPM" in full_text
        assert "D. KONSULTASI PROPOSAL SKRIPSI" in full_text
    print(f"[PASS] Verified {mode} DOCX -> {docx_path.name} (author={doc.core_properties.author!r}, tables={len(doc.tables)})")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build standalone Proposal Consultation Form or PER-9 Routing Slip DOCX.")
    parser.add_argument("--config", type=pathlib.Path, default=pathlib.Path("thesis_config.json"))
    parser.add_argument("--input", type=pathlib.Path, default=None, help="Path to consultation log JSON (defaults to 03. Drafts/konsultasi_proposal.json)")
    parser.add_argument("--mode", choices=["proposal_form", "routing_slip"], default="proposal_form")
    parser.add_argument("--out", type=pathlib.Path, default=None, help="Override output .docx path")
    parser.add_argument("--allow-bullets", action="store_true", help="Allow bullet lists inside Kegiatan/Pembahasan")
    parser.add_argument("--force", action="store_true", help="Overwrite existing manually edited or untracked output DOCX after user confirmation")
    args = parser.parse_args()

    cfg_path = args.config.resolve() if args.config.exists() else None
    ws_root = cfg_path.parent if cfg_path else pathlib.Path.cwd()
    cfg = json.loads(cfg_path.read_text(encoding="utf-8-sig")) if cfg_path else {}

    in_rel = cfg.get("paths", {}).get("konsultasi_proposal_file", "03. Drafts/konsultasi_proposal.json")
    in_path = args.input or (ws_root / in_rel)
    data = json.loads(in_path.read_text(encoding="utf-8-sig")) if in_path.exists() else {}

    if args.out:
        out_path = args.out
    else:
        default_key = "output_formulir_konsultasi_proposal_docx" if args.mode == "proposal_form" else "output_routing_slip_docx"
        fallback_rel = (
            "04. Output DOCX/Formulir_Konsultasi_Proposal.docx"
            if args.mode == "proposal_form"
            else "04. Output DOCX/Routing_Slip_Skripsi.docx"
        )
        out_path = ws_root / cfg.get("paths", {}).get(default_key, fallback_rel)

    scripts_dir = str(pathlib.Path(__file__).resolve().parent)
    if scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
    from output_guard import check_overwrite_allowed, record_output

    check_overwrite_allowed(out_path, workspace_root=ws_root, force=args.force)

    if args.mode == "proposal_form":
        warnings = build_proposal_form_docx(data, cfg, out_path, allow_bullets=args.allow_bullets)
    else:
        warnings = build_routing_slip_docx(data, cfg, out_path, ws_root, allow_bullets=args.allow_bullets)

    for w in warnings:
        print(w)
    verify_built_docx(out_path, args.mode)
    record_output(out_path, workspace_root=ws_root, generator=f"build_consultation_docx.py:{args.mode}")


if __name__ == "__main__":
    main()
