# AGY Thesis Starter Kit — STUN Edition

[![CI](https://github.com/adamfadhlurahman/agy-skripsi-stun/actions/workflows/ci.yml/badge.svg)](https://github.com/adamfadhlurahman/agy-skripsi-stun/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/adamfadhlurahman/agy-skripsi-stun?color=brightgreen)](https://github.com/adamfadhlurahman/agy-skripsi-stun/releases/latest)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![License: Personal Use](https://img.shields.io/badge/license-personal%20use-lightgrey.svg)](LICENSE)

An end-to-end automated research and thesis-writing system powered by **Antigravity (AGY)**, tailored for **STUN** students across all departments and study programs.

Designed specifically for **complete beginners with zero prior knowledge of AI agents or coding**—whether you are **starting from scratch ("from minus")**, **bringing an advisor-approved title**, **uploading an existing Blueprint / Outline**, or **continuing from Proposal Chapters I–III**—all the way through your **Thesis Proposal (Chapters I–III)** and **Complete Thesis (Chapters I–V + References + Appendices + CV)** exported as a submission-ready `.docx` following the **latest official STUN formatting and anti-plagiarism regulations**.

---

## Quick Start in 4 Easy Steps

> Need a step-by-step walkthrough with zero jargon? Read [`docs/BEGINNER_GUIDE.md`](./docs/BEGINNER_GUIDE.md).

1. **Download or Clone This Folder** to your computer (e.g., `D:\My_Thesis\`):
   - Using Git: `git clone https://github.com/adamfadhlurahman/agy-skripsi-stun.git`
   - Or click **Code -> Download ZIP** and extract it.
   - Open the folder in **Antigravity (AGY)**, **Claude Code**, **OpenAI Codex CLI/App**, **Cursor**, or **Gemini CLI**.
   - *(ChatGPT Web users: upload the ZIP and ask ChatGPT to extract it and follow `AGENTS.md`.)*
2. **Install Core Prerequisites (One-Time Setup):**
   - Install **Python 3.10+** (check *"Add Python to PATH"* on Windows).
   - Run `scripts/setup.ps1` (Windows) or `bash scripts/setup.sh` (macOS/Linux)—or ask your AI agent to run it automatically.
   - *(Optional)* Use **Zotero Desktop** (live Word fields) or **Mendeley** (via `.bib` / `.ris` export)—or skip both and rely on built-in `search_papers.py` + automatic APA 7th formatting.
3. **Say Hello in Your Agent Chat:**
   > *"Halo, aku baru mau mulai menyusun skripsi dari nol dan belum punya ide topik sama sekali. Tolong cek kesiapan laptopku dan pandu langkah demi langkah."*
4. **Follow the Guided Workflow (Phase 0 to Phase 7):**
   Just answer your agent's plain-language questions. The agent handles literature mapping, gap testing, voice calibration, manuscript audits, and Word `.docx` generation automatically.

## Universal AI Agent Compatibility

| AI Agent / Harness | Entry File Loaded Automatically | Compatibility Notes |
|---|---|---|
| **Antigravity (AGY)** | `AGENTS.md`, `GEMINI.md`, `.agents/rules/thesis-guard.md` | Full native automation (recommended). |
| **Claude Code** | `CLAUDE.md` -> `@AGENTS.md` + `.agents/skills/` | Full workflow & local scripts supported. |
| **OpenAI Codex CLI / App** | `AGENTS.md` + `.agents/skills/` | Full native discovery & terminal automation. |
| **Cursor** | `AGENTS.md` + `.cursor/rules/thesis-guard.mdc` | Full native rule & skill workflow. |
| **Gemini CLI** | `GEMINI.md` + `AGENTS.md` + `.agents/skills/` | Full native workspace discovery. |
| **ChatGPT Web (Code Sandbox)** | Upload ZIP + prompt *"Follow `AGENTS.md`"* | Builds full `.docx` on Linux sandbox; refresh TOC manually (`Ctrl+A -> F9`) in Word afterward. |

---

## Complete Workflow (Start From Any Stage -> Defense-Ready)

Your AI agent detects what you already have (or asks in the first chat) and **automatically skips completed stages**, picking up cleanly from whichever milestone is untouched:

| Phase | What Happens | Can Start Directly Here? |
|---|---|---|
| **Phase 0** | Automatic Python/Zotero readiness check, existing-file scan, & student/program profile (`thesis_config.json`). | Always runs in 1 minute |
| **Phase 1A ("From Minus")** | If you have no idea yet, your agent explores your favorite courses, past project experience, and open datasets -> 3–5 topic options. | Yes (no idea yet) |
| **Phase 1B (Gap Testing)** | Tests your top 1–2 candidate titles across 3 gates (open gap, contribution, feasibility) and locks 1 Title + Thesis Archetype. | Yes (rough idea) |
| **Phase 2 (Literature & Citations)** | Finds peer-reviewed papers via built-in OpenAlex/CrossRef search (`search_papers.py`), builds a Literature Matrix, and syncs **Zotero or Mendeley**. | Yes (approved title) |
| **Phase 3 (Voice Calibration)** | Analyzes 1–2 of your own past writing samples (`05. Voice Reference/` or your existing chapters) so prose sounds like you. | Auto-runs before drafting |
| **Phase 4 (Research Blueprint)** | Locks Research Questions, Operational Definitions, Data Map, and Subchapter Outline in `03. Drafts/Thesis Blueprint.md`. | Yes (existing outline/notes) |
| **Phase 5** | Imports/aligns your existing Blueprint (if provided), drafts Chapters I–III, runs formatting/anti-AI/n-gram audits, and exports `Proposal_Thesis.docx` + standalone `Formulir_Konsultasi_Proposal.docx` (and optional PER-9 `Routing_Slip_Skripsi.docx`) from your consultation dates/notes. | Yes (existing Blueprint / consultation notes) |
| **Phase 5B *(Optional)*** | Builds a 100% native editable **Proposal Presentation** (`06. Output PPTX/Proposal_Presentation.pptx`) or edits your **Canva link** across 3 tracks (**Default PKN STAN**, **Custom Design Clone**, or **Canva Live/Export**) using the **12-slide core (10-min pace) + 5 Backup Q&A slides (`B1-B5`)** Sempro blueprint (chart provenance strip, Golden Thread matrix, "Why Not Alternative Method?", Scope Out box), 300 DPI charts, oral Speaker Notes, WCAG contrast, anti-AI-slop audit, and visual PNG QA. | After Proposal (recommended) |
| **Phase 5C *(Sempro-Ready)*** | Runs a pre-Sempro **Golden Thread & Readiness Audit** (`audit_sempro_readiness.py`) across **all research methods** (quantitative causal, survey/SEM, qualitative, mixed methods, policy simulation, system design), builds a zero-hallucination **Q&A Defense Bank** from your Bab I-III + anonymized 90-pattern library (`72 core + 18 optional bonus`), optionally researches your assigned **Dosen Pembahas** public academic background privately (gitignored), and compiles offline interactive **`06. Output PPTX/Sempro_Defense_Studio.html`** (v3.6 all-device responsive for phone/tablet/desktop, 1-click offline HTML download with optional progress snapshot, Web Share API, Progress JSON sync, local Wi-Fi QR via `share_sempro.py`, Mock-Sidang mode, synced timer, *Citation Proof Vault*, Kamus Utuh Pra-Sempro, Post-Sempro Revision Tracker exporting JSON/MD, and 1-click `@media print` PDF export). | Before Sempro (recommended) |
| **Phase 6 (Analysis & Chapters IV–V)** | Imports/audits your existing Chapters I–III (if provided), analyzes data in `02. Data & Analysis/`, generates 300 DPI figures, and drafts Chapters IV–V + Abstract (<= 250 words). | Yes (existing Proposal / post-Sempro) |
| **Phase 7 (Final Thesis `.docx`)** | Polishes language/citations and compiles the complete document (`Cover` through `CV`) into `04. Output DOCX/Complete_Thesis.docx`. | Yes (existing Chapters I–V) |
| **Phase 7B *(Optional)*** | Builds a 100% native editable **Final Defense Presentation** (`06. Output PPTX/Defense_Presentation.pptx`) or upgrades your **Canva defense deck** with Chapters I–V findings, robustness verdicts, policy recommendations, oral Speaker Notes, Q&A backup slides, and strict WCAG/anti-slop QA. | Before Sidang (recommended) |

---

## Workspace Folder Structure

* `01. Literature/` — Store all PDF journal articles, books, and regulations here.
* `02. Data & Analysis/` — Raw datasets, Excel/CSV files, analysis scripts, and 300 DPI figures.
* `03. Drafts/` — `Thesis Blueprint.md`, `Chapter I`–`Chapter V`, `Abstract.md`, and `Appendices`.
* `04. Output DOCX/` — Built `Proposal_Thesis.docx` and `Complete_Thesis.docx` files.
* `05. Voice Reference/` — Place 1–2 of your own earlier essays/papers here for style calibration.
* `06. Output PPTX/` — Built 100% editable `Proposal_Presentation.pptx` & `Defense_Presentation.pptx` decks (3 tracks: Default PKN STAN Editorial, Custom Template Clone, or Canva Link Edit/Export — all verified for WCAG `>= 4.5:1` contrast, layout variety, zero em-dash/AI slop, and visual PNG QA).
* `.agents/skills/` — **21 local AGY skills pre-bundled** out of the box (`18` core research/Notion/PKN STAN skills + `thesis-pptx-builder` + `canva-thesis-studio` + `sempro-defense-prep`).
* `scripts/` — **28 Python utilities** (`search_papers.py` v2.0 Open-Access-first auto-download, `build_zotero_map.py` for hybrid Zotero & Mendeley `.bib`/`.ris`/SQLite, `sync_notion.py` for optional Notion Research Dashboard sync, voice extractor, manuscript auditor, `.docx` builder/verifier, `build_consultation_docx.py` for standalone `Formulir Konsultasi Proposal` & PER-9 `Routing Slip`, editable `.pptx` toolkit/inspector/verifier/QA renderer, `snap_canvas_bg.py` for seamless illustration backgrounds, `export_quant_bundle.py` + `export_qual_bundle.py` for Stata/SPSS/EViews/R/SmartPLS & REFI-QDA `.qdpx`/`.qdc` verification bundles, and `audit_sempro_readiness.py` + `verify_glossary_sources.py` + `fetch_dosen_photos.py` + `build_sempro_studio.py` + `share_sempro.py` for Sempro-Ready offline & multi-device defense prep). See [`docs/QUANT_QUAL_APPS.md`](./docs/QUANT_QUAL_APPS.md) for optional live MCP bridges.
* `templates/` — Clean blank Word template conforming to the latest STUN formatting standards, PKN STAN emblem assets (`pptx_assets/`), and `custom_pptx_reference/` drop-in folder for custom slide designs.

## Presentation Tracks & Anti-AI-Slop Guarantees (Phase 5B & 7B)

When building slides for **Seminar Proposal** or **Sidang Akhir**, students choose freely between three tracks—every single output enforces strict legibility (`>= 10 pt` body), WCAG `>= 4.5:1` contrast, zero em-dashes, Indonesian `humanizer-indonesia` oral cadence, varied slide rhythms (no monotonous repeated card grids), and per-slide visual thumbnail/PNG QA:

1. **Default PKN STAN Editorial (`stan_default`):** Clean crisp canvas (`#FFFFFF`), dual-tone Navy (`#002060`) & Gold (`#E5CE1A`), zero drop shadows, horizontal-rule tables, native vector flow diagrams, XML superscripts/subscripts (`CO₂e`, `R²`), 300 DPI Matplotlib charts, Speaker Notes, and `Lampiran B1/B2` backup Q&A slides.
2. **Custom Template Clone & Upgrade (`custom_adapted`):** Drop any `.pptx`, PDF, or screenshot into `templates/custom_pptx_reference/` -> `inspect_pptx_design.py` clones exact colors, fonts, corners, and motifs while enforcing readable text sizes, WCAG contrast, and clean prose.
3. **Direct Canva Link / Brand Kit (`canva_link`):** Share a Canva URL (`canva.com/design/D...` / `canva.link/...`) for a **2-click Official Canva plugin Sign-In** right inside Antigravity (no terminal or API key required). Applies our first-try craft playbook (split bold/regular elements, native aligned zebra tables with zero `|` pipes, Unicode math, `snap_canvas_bg.py` seamless illustrations, `300 DPI` clip-free charts, and an art-director thumbnail critic gate before commit) — or export `.pptx` through Track 2 for precision tables and automated `verify_pptx.py` audit.

## What's New & Changelog (Latest: `v1.9.0` · Quant & Qual App Bridges)

> Full release history from `v1.0.0` to `v1.9.0` lives in [`CHANGELOG.md`](./CHANGELOG.md).

| Version | Date | Key Upgrades |
|---|---|---|
| **`v1.9.0` *(Latest)*** | `2026-12-31` | **Quantitative & Qualitative App Bridges:** built-in `export_quant_bundle.py` (**Stata/SPSS/EViews/R/Jamovi/SmartPLS**) and stdlib REFI-QDA `export_qual_bundle.py` (`.qdpx`/`.qdc` for **NVivo/ATLAS.ti/MAXQDA/QualCoder/Dedoose**), `docs/QUANT_QUAL_APPS.md` (license-verified MIT MCPs), and desktop app detection in `setup_check.py`. |
| `v1.8.4` | `2026-12-28` | **Smart PDF Reader v2.0 (Automated Table QA & Page-Split Detection):** zero-`pymupdf` `--tables` (`pdfplumber` MIT only), pre-padding validation (`ragged_rows`, `merged_cell_suspect`, `high_empty_ratio`, `numeric_drift`, `single_col_table`), consecutive-page split detection (`repeated_header` / `headerless_continuation`), opt-in `--stitch-tables`, `--json`, and `--strict-tables` (exit `2`). |
| `v1.8.3` | `2026-12-26` | **All-Device Responsive Sempro Studio v3.6 & Local Wi-Fi QR Share:** phone/tablet/desktop 3-state reflow (zero horizontal overflow verified at `360px`/`500px`/`768px`/`1024px`/`1280px`), card-reflow mobile tables (`<=720px`), compact Simulasi transport bar, auto-sizing CSS Grid 3D Flashcards + swipe, WCAG AA `#C2410C` accent + `>=44px` touch targets, **Share / HP modal** (1-click HTML download with progress snapshot, Web Share API, Export/Import Progress JSON), and pure-Python **`scripts/share_sempro.py`** / `--serve-qr` (ISO/IEC 18004 QR SVG/ASCII, read-only single-file server). |
| `v1.8.2` | `2026-12-26` | **Open-Access-First Auto-Download & Local-PDF Citation Gate:** `search_papers.py` v2.0 defaults to `--oa-only` + `--download` with 5-layer legal OA waterfall, strict `%PDF-` verification, `_download_manifest.json`, and verified-only Zotero/RIS/BibTeX export. |
| `v1.8.1` | `2026-12-24` | **Reliable & Accurate Offline Lecturer Portraits:** new `scripts/fetch_dosen_photos.py` verifies lecturer identity on official faculty/prodi pages (supports multi-lecturer directories via HTML proximity ranking + `curl` fallback, rejects logos/banners/HTML errors), resizes to `~15–20 KB` JPEG, and embeds offline base64 `photo_data_uri`! `build_sempro_studio.py` auto-embeds missing portraits and reports `embedded_photos=N/M`. |
| `v1.8.0` | `2026-12-24` | **Kamus Utuh Pra-Sempro, Verified PDF Citations & 100% Native Editable Slides:** new `scripts/verify_glossary_sources.py` (official TOC Subbab mapping, zero-garbage filter, `>=80%` PDF page token check, skips short Correction/Erratum PDFs), **Studio v3.5** (`Mode Baca Utuh` + `Mode Flashcard 3D`, search/category/todo filters, `localStorage` mastery, `PDF_VERIFIED`/`PDF_SUMMARY` badges, `--slides-dir` previews, optional `meta.schedule` Zoom card), strict **no flat PNG text tables** rule + `add_page` commit-first quirk, extended `verify_pptx.py` leak/`bila` guards, and flexible **`5'`/`10'`/`15'`/`20'`** Sempro checklists! |
| `v1.7.0` | `2026-12-20` | **Examiner-Ready Slides & Animated Sempro Studio v2:** `20 menit` default pace (timing in Speaker Notes/Studio only, zero footer timer), zero internal audit/meta pills on slides, mandatory full **`Daftar Pustaka`** slides (2–3 slides), **`Lampiran 1..N`** naming (no `"Backup"`), redesigned warm-editorial animated `Sempro_Defense_Studio.html` (`Simulasi Paparan` tab synced via `deck_slides`, 3D Flashcards, lecturer portrait support), `>= 50` deep core Q&A standard, and **90/90 enriched pattern bank answers + follow-up answers**! |
| `v1.6.2` | `2026-12-19` | **Cross-Track Editorial Craft (STAN Default & Custom Template):** enforced `v1.6.1` visual taste inside `.pptx` too! `verify_pptx.py` now blocks fake `|` pipe tables and flags flat all-bold walls & raw ASCII math (`CO2`, `<=`, `>=`, `!=`); `pptx_kit.py` adds `highlight_rows` to `add_styled_table()` and `snap_bg_hex` seamless illustration blending (white & tinted canvases) to `add_picture_fit()`. |
| `v1.6.1` | `2026-12-19` | **Canva First-Try Craft & 2-Click Connect:** added `canva-craft-playbook.md` (split bold/regular hierarchy, zero fake `|` tables, real Unicode math, `curl.exe` upload reliability, mandatory art-director thumbnail critic gate), `scripts/snap_canvas_bg.py` (edge-seeded flood fill to eliminate illustration box seams), `text.parse_math = False` in `pptx_kit.py`, and streamlined 2-click Official Canva plugin sign-in docs. |
| `v1.6.0` | `2026-12-19` | **Sempro-Ready (`Phase 5C`):** `sempro-defense-prep` skill (`20` bundled skills), `audit_sempro_readiness.py` (12 checks, all research methods), offline anti-slop `Sempro_Defense_Studio.html` (`build_sempro_studio.py` with Mock-Sidang mode, 10-min timer, Citation Proof Vault, 30s glossary, Post-Sempro Revision Tracker exporting JSON/MD, `@media print` PDF), anonymized 90-pattern Q&A bank (`72 core + 18 optional bonus`), private local *Dosen Pembahas* profiling (gitignored), and upgraded **12-slide core + 5 Backup Q&A (`B1-B5`)** PPT blueprint across all 3 tracks. |
| `v1.5.0` | `2026-12-14` | SHA-256 anti-overwrite output guard (`output_guard.py`), standalone `Formulir_Konsultasi_Proposal.docx` & optional `PER-9` Routing Slip builder, and 1-step upgrade guide. |
| `v1.4.0` | `2026-12-09` | Publication-grade figure typography, natural flowing tables (`tblHeader` + `cantSplit`), and locked `BIBLIOGRAPHY` hanging indent (`1.27 cm`). |
| `v1.3.0` | `2026-12-07` | Native editable PPTX builder (Default + Custom Clone), Apache-2.0 Canva Studio (`canva-thesis-studio`), and safe updater (`update_kit.py`). |
| `v1.2.0` | `2026-11-26` | `PER-9` Word layout fixes, Word metadata locking to student identity, and Notion *Research Desk* HTML widget. |
| `v1.1.0` | `2026-11-25` | 6 adaptive entry points, zero-MCP OpenAlex/CrossRef `search_papers.py`, hybrid Zotero + Mendeley, opt-in Notion/Obsidian, and multi-agent support. |
| `v1.0.0` | `2026-11-24` | Initial release: Phase 0-7 pipeline, voice calibration, `PER-9`/`PER-4` audit, and `.docx` thesis builder. |

---

## Upgrading an Existing Workspace (Without Losing Any Progress)

Already using an older version of this starter kit (via `git clone` or **Download ZIP**) with your own drafts in `01.`–`05.`, `PROJECT_STATUS.md`, `thesis_config.json`, or `voice-penulis-id.md`? You always jump **directly to the latest release in one step** (no incremental step-by-step upgrades needed):

* **Fastest Path · Already on the Canva / PPTX Release (or any workspace that already has `scripts/update_kit.py`):**
  Simply run one command in your thesis folder (or ask your AI agent: *"Jalankan `python scripts/update_kit.py` biar masuk fitur Formulir Konsultasi Proposal & update terbaru"*):
  ```powershell
  python scripts/update_kit.py
  ```

* **From Early Versions (No PPTX / Canva / `update_kit.py` Yet) — In Any AI Chat (Recommended for Beginners):**
  Open your old thesis folder in AGY / Claude Code / Cursor and paste this single sentence (it installs PPTX Phase 5B/7B, Canva integration, and Formulir Konsultasi Proposal all at once):
  > *"Tolong download `https://raw.githubusercontent.com/adamfadhlurahman/agy-skripsi-stun/main/scripts/update_kit.py` ke `scripts/update_kit.py`, lalu jalankan `python scripts/update_kit.py` agar seluruh fitur terbaru (PPTX, Canva, Formulir Konsultasi Proposal, dan Sempro Defense Studio Phase 5C) masuk tanpa menghapus progres dan file skripsiku."*

* **From Early Versions — One-Line Terminal Command (No `update_kit.py` Yet):**
  * **Windows (PowerShell):**
    ```powershell
    python -c "import urllib.request, pathlib; pathlib.Path('scripts').mkdir(exist_ok=True); pathlib.Path('scripts/update_kit.py').write_bytes(urllib.request.urlopen('https://raw.githubusercontent.com/adamfadhlurahman/agy-skripsi-stun/main/scripts/update_kit.py').read())"; python scripts/update_kit.py
    ```
  * **macOS / Linux:**
    ```bash
    curl -fsSL https://raw.githubusercontent.com/adamfadhlurahman/agy-skripsi-stun/main/scripts/update_kit.py -o scripts/update_kit.py && python3 scripts/update_kit.py
    ```

### What `update_kit.py` Protects vs Updates Automatically
* **100% Protected (Never Overwritten):** `01. Literature/`, `02. Data & Analysis/`, `03. Drafts/`, `04. Output DOCX/`, `05. Voice Reference/`, existing files in `06. Output PPTX/` & `templates/custom_pptx_reference/`, `.research/`, `.env`, and `.agents/skills/humanizer-indonesia/references/voice-penulis-id.md`.
* **Automatic Safety Backup:** Saves a timestamped snapshot of `PROJECT_STATUS.md`, `thesis_config.json`, `.env`, and `voice-penulis-id.md` into `.kit_backup_<timestamp>/` before writing anything.
* **Non-Destructive Merge:** Preserves your student profile and `[x]` checkmarks while inserting new `Phase 5B` / `Phase 5C` / `Phase 7B` checkboxes and new `thesis_config.json` keys (`presentation`, `output_proposal_pptx`, `output_skripsi_pptx`), installs new packages (`python-pptx`, `Pillow`), and runs `setup_check.py`.

## Optional Knowledge Hub Integrations

* **Bundled Notion Research Dashboard:** Connect your duplicated purple Notion Research Template (`scripts/sync_notion.py` or Notion MCP) so deep journal dissections (`Matrix Literature`), statutes/datasets (`Non-Research Documents`), TRACC AI logs, and `Cited in Draft` progress bars sync automatically during Phase 2–7.
* **Obsidian Vault:** Optionally mirror `[[wikilink]]` literature notes and your Blueprint directly into your local Obsidian vault.

---


## Upgraded Smart PDF Reader (`scripts/read_pdf_smart.py`)

All PDF workflows route through an MIT-licensed, layout-aware PDF reader instead of raw text dumping:
- **TOC & Scan Density First (`--toc`):** Inspects bookmarks, page count, and character density before reading large 50-300+ page guidelines or regulations.
- **Multi-Column & Layout Fidelity (`--pages "1-5,12"`):** Priority waterfall (`pymupdf4llm` -> 2-column block-sorted `pymupdf` -> `pypdf`) with ligature cleanup, broken-hyphen rejoining, running header/footer stripping, and `[p. N]` citation anchors.
- **Precision Tables + Automated QA (`--tables`, `--stitch-tables`, `--strict-tables`, `--json`):** Extracts regression, financial, and regulatory tables purely via `pdfplumber` (MIT, zero `pymupdf` needed), validates pre-padding row widths, merged-cell `colspan`/`rowspan` gaps, sparse fill, numeric-column drift, collapsed multi-number cells, and consecutive-page splits (`repeated_header` / `headerless_continuation`), and exits `2` on `TABLE_NEEDS_VISUAL_CHECK` under `--strict-tables`.
- **Scanned PDF Safety Gate:** Automatically flags image-only PDFs with `[NEEDS_OCR]` and exports PNG pages (`--render-png <dir>`) for vision inspection instead of guessing from empty text.

*(Permissive defaults in `requirements.txt`: `pdfplumber` (MIT) & `pypdf` (BSD-3-Clause). Optional `pymupdf` / `pymupdf4llm==0.3.4` (AGPL-3.0) live separately in `requirements-agpl-optional.txt` so commercial operators can avoid AGPL exposure. See `THIRD_PARTY_NOTICES.md`.)*

## License & Third-Party Attributions

* **Original Starter Kit Components:** See [`LICENSE`](./LICENSE).
* **Open-Source Skills & Attributions:** This starter kit integrates permissive open-source agent skills licensed under **MIT**, **Apache License 2.0**, and **CC0 1.0 Universal** (`humanizer-indonesia` by Pribadi Mumpuni Adhi, `ai-research-skills` by Wenyu Chiou, `canva-skills` by Canva, and `EconAgentSkills` by Jonas Weinert). Full copyright notices, upstream repository links, and license texts are provided in [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md).

---

## Support (Optional)

All templates, scripts, and guides in this repo are free to use for personal academic work. If this kit saves you hours on your thesis, optional creator support for AI token & testing costs is always appreciated via [Saweria](https://saweria.co/adamfadhlurahman).
