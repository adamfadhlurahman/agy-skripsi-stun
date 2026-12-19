# Final Pre-Defense & Submission Checklist (`PER-9/PKN/2020` & `PER-4/PKN/2020`)

Before submitting your Proposal or Complete Thesis to your advisor, portal, or Turnitin check, verify every item below:

## 1. Structural & Visual Word Checks (`PER-9/PKN/2020`)
- [ ] **Cover & Approval Page:** Full name, NPM, study program, concentration, title, advisor NIP, and program chair NIP match official academic records.
- [ ] **Margins & Typography:** A4 paper (`4 cm` left/top, `3 cm` right/bottom, `7.5 cm` top on every new `BAB` first page), `Times New Roman 12 pt`, `2.0` line spacing, `1.27 cm` first-line indent.
- [ ] **Page Numbering:** Lowercase Roman (`i, ii, ...`) at top-right for Front Matter (Title Page unnumbered); Arabic (`1, 2, ...`) at bottom-center on chapter first pages and top-right on continuation pages.
- [ ] **Lists & Abstract:** List of Tables / Figures / Appendices included when `>= 3` items; Abstract `<= 250` words at `1.0` spacing with Keywords.
- [ ] **Back Matter & Forms:** References, Appendices, Curriculum Vitae (`DAFTAR RIWAYAT HIDUP`), and standalone Proposal Consultation Form (`04. Output DOCX/Formulir_Konsultasi_Proposal.docx` or `Routing_Slip_Skripsi.docx` if required) are complete and legible.

## 2. Live Zotero & Word Fields
- [ ] Open the built `.docx` in Microsoft Word -> click **Zotero -> Refresh** and verify all in-text citations and `DAFTAR PUSTAKA` update cleanly.
- [ ] Press `Ctrl+A` then `F9` -> choose **Update entire table** so `DAFTAR ISI`, `DAFTAR TABEL`, `DAFTAR GAMBAR`, and `DAFTAR LAMPIRAN` show exact final page numbers.

## 3. Language & Anti-Plagiarism (`PER-4/PKN/2020`)
- [ ] Zero first/second-person pronouns (`saya`, `aku`, `kita`, `kami`, `Anda`).
- [ ] Every chapter passed `scripts/audit_manuscript.py` and `humanizer-indonesia` (`voice-penulis-id.md`).
- [ ] Turnitin similarity index for Chapters I–V (excluding References and Appendices) is strictly **<= 30%**.

## 4. Presentation Deck (`06. Output PPTX/`, if Generated)
- [ ] Every slide shape, table, vector diagram, and superscript/subscript opens cleanly and remains editable in PowerPoint / Google Slides (or live in Canva).
- [ ] Deck passed `python scripts/verify_pptx.py` (0 citation mismatches, WCAG `>= 4.5:1` contrast, legible `>= 10 pt` body typography, varied slide layouts, zero em-dashes, AI clichés, or placeholders).
- [ ] Rendered slide PNGs (`scripts/render_pptx_qa.py`) or Canva page thumbnails reviewed visually with zero text clipping or overlapping labels, plus oral Indonesian Speaker Notes & `Backup B1-B5` Q&A slides included.

## 5. Sempro Defense Studio (`06. Output PPTX/Sempro_Defense_Studio.html`, Phase 5C)
- [ ] Ran `python scripts/audit_sempro_readiness.py --config thesis_config.json` and fixed (or acknowledged) any `RM <-> Tujuan`, Scope Out, Path B, or `PER-9` flags.
- [ ] Practiced the **Blind Pitch 60 Detik** and **10-minute timer** inside `Sempro_Defense_Studio.html` without reading slides verbatim.
- [ ] Verified every `[PERLU_PERKUAT]` / `[BELUM_ADA_BUKTI]` Q&A card and kept all cited PDFs inside `01. Literature/` matching the **Citation Proof Vault** (*"Tunjukkan Kalimat Aslinya!"*).
- [ ] If examiner notes were added locally in `03. Drafts/dosen_pembahas_profile.json`, confirmed it stays untracked by `.gitignore`.
- [ ] Exported notes from **Tracker Revisi** (JSON/Markdown) after Sempro to feed directly into Phase 6.
