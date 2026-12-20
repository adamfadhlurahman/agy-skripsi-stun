---
name: thesis-pptx-builder
description: Builds 100% native editable, editorial-grade PKN STAN Thesis Proposal (Chapters I-III) and Final Defense (Chapters I-V) PowerPoint decks in `06. Output PPTX/`. Supports both the Default PKN STAN Editorial Navy-Gold design and strict Custom User Design Adaptation with legible typography, bespoke charts/illustrations, anti-AI Indonesian prose, speaker notes, citation verification, and mandatory visual PNG QA.
---

# Thesis Editable PPTX Builder (`Proposal` & `Final Defense`)

Activate this skill whenever the user wants presentation slides (**.pptx**) after finishing the Thesis Proposal (**Phase 5B**) or the Complete Thesis (**Phase 7B**), or asks to adapt a custom slide template to their thesis.

> **Golden Beginner Rule:** Never expose raw Python scripts or CSS/XML terms in chat. Ask simple choices in friendly Bahasa Indonesia, run all inspection, verification, and visual QA loops behind the scenes, and deliver a polished `.pptx` that the student can freely edit directly inside PowerPoint or Google Slides.

---

## 1. Mandatory User Choice Gate (3 Design Tracks)

Before designing slides, check `thesis_config.json` (`presentation.design_mode`). If not yet chosen, ask the student in plain Bahasa Indonesia:

1. **Desain Default PKN STAN (Editorial Navy-Gold):** Minimalist clean canvas (`#FFFFFF`), dual-tone Navy (`#002060`) + Gold (`#E5CE1A`) left accent bar, Cobalt (`#161794`) section kickers, high-contrast semantic bands, zero drop shadows, horizontal-rule tables, 300 DPI Matplotlib charts, and PKN STAN emblem header (`templates/pptx_assets/logo_pknstan.png`).
2. **Adaptasi Desain Pilihan Sendiri ("Strict Clone & Upgrade"):** The student uploads screenshots/PDF or puts a reference `.pptx` file into `templates/custom_pptx_reference/`. AGY **faithfully extracts and clones** the reference palette, slide aspect ratio, font pair, accent strip/top banner placement, and corner motif, **without inventing colors or breaking layout geometry**, while strictly upgrading any reference flaws (tiny fonts, low contrast, walls of text, or AI prose).
3. **Link / Desain Canva Sendiri (`canva-thesis-studio`):** The student shares a Canva design link (`https://www.canva.com/design/D...` / `canva.link/...`) or Canva Brand Kit. AGY loads `.agents/skills/canva-thesis-studio/SKILL.md` + `references/canva-craft-playbook.md` to either edit the Canva deck directly (2-click Official Canva plugin connect or optional `@canva/cli`, split bold/regular elements, native aligned tables, Unicode math, `scripts/snap_canvas_bg.py` seamless illustrations, and art-director thumbnail QA) or export `.pptx` to `templates/custom_pptx_reference/` and upgrade it through Track 2 for precision tables, formulas, and strict `verify_pptx.py` verification.

Follow [`references/custom-design-adaptation.md`](./references/custom-design-adaptation.md) whenever **Track 2** is chosen, and `.agents/skills/canva-thesis-studio/SKILL.md` whenever **Track 3** is chosen.

---

## 2. Hard Craft & Quality Guardrails (Non-Negotiable for Both Tracks)

Every single deck—whether STAN Default or Custom Adapted—MUST enforce all six rules below:

1. **100% Native Editable PowerPoint Elements (Zero Fake `|` Tables & Flat-Bold Walls):**
   - Use `scripts/pptx_kit.py` primitives (`add_cover_slide`, `add_chrome`, `add_textbox`, `add_rect`, `add_tint_band`, `add_dark_card`, `add_circle_num`, `add_arrow_right`, `add_arrow_down`, `add_styled_table`, `add_kpi_stack`, `add_closing_slide`).
   - **Real visual hierarchy:** ALWAYS pair **bold** headings/kickers (`theme.primary` or accent) with **regular** muted body/bullets (`theme.slate`). Never leave an entire card or paragraph bold.
   - **Real native tables & KPI strips:** Always use `add_styled_table(..., highlight_rows={...})` (horizontal rules only, subtle zebra rows, soft highlight on pivot/baseline rows) and `add_kpi_stack` / thin vertical hairlines. **Never** simulate tables or KPI bars with `|` pipe characters (`verify_pptx.py` blocks this!).
   - Formulas, symbols, and inline citations MUST use native XML superscript/subscript markup (`CO~2~e`, `R^2^`, `^[1,2]^`) or clean Unicode math (`×`, `−`, `≤`, `≥`, `≠`, `Σ`, `α`, `τ`, `φ`) inside editable text boxes — **never** screenshot tables or paste raw ASCII (`CO2`, `<=`, `>=`, `!=`)!
2. **Minimum Legible Typography ("No Tiny Text"):**
   - **Titles:** `20–26 pt` (`18 pt` absolute floor).
   - **Body / Cards / Callouts:** `10.5–12.0 pt` target (`10.0 pt` hard floor).
   - **Tables:** `9.0–10.0 pt` target (`8.5 pt` hard floor).
   - **Sumber & Footer:** `8.0–9.0 pt`.
   - **De-crowding & Examiner-Ready Hygiene (Default `20 menit`):** Limit main content slides to 1 key takeaway line + at most 3 columns/cards or 4–5 concise scannable bullets. For Seminar Proposal decks, strictly target **11–12 main slides (`20:00` default pace in Speaker Notes only!) + full `Daftar Pustaka` (2–3 clean 2-column APA 7th slides) + `Penutup` + `Lampiran 1–5`**!
   - **Zero Internal/Meta Clutter on Visible Slides:** NEVER display visible timers (`· 1:30`, `15 Menit Paparan`), draft/audit badges (`Basis Proposal v6`, `88/100`, `0 pronoun, 0 em-dash`, `Catatan audit`), or cover meta pills under illustrations. Keep the word **`Backup`** out of slide faces (always label them **`Lampiran 1..N`** directly). Internal reminders belong inside `Sempro_Defense_Studio.html`, never in front of examiners!
3. **Relevant Visuals & 300 DPI Charts on Visual Slides:**
   - Always configure `matplotlib` with `configure_matplotlib_theme(theme)` from `scripts/pptx_kit.py` so every chart (`300 DPI`, zero top/right spines, exact palette sync) blends seamlessly onto the slide canvas.
   - Generate or pull real empirical figures (`02. Data & Analysis/figures/` + proposal Gantt timeline / diagnostic / benchmark charts) sourced strictly from verified project data.
   - Where AGY's `image-generator` subagent is available and `presentation.include_illustrations` is `true`, generate 2–4 clean editorial illustrations matching the deck canvas (`Cover hero`, `Closing architectural/concept visual`, plus 1–2 conceptual scope/audit spot illustrations) and insert them cleanly using `add_picture_fit(..., auto_trim=True, snap_bg_hex=theme.canvas_hex)` so exterior background pixels snap seamlessly to **both white and tinted** slide canvases with zero faint box seams! If `image-generator` is unavailable or skipped, build crisp native vector diagrams (`add_circle_num`, `add_rect`, flow arrows) instead of leaving blank boxes or stock clichés.
4. **Contrast, Anti-Monotony Layout Rhythm & Zero Shadows:**
   - `pptx_kit.py` strips PowerPoint default drop shadows (`clear_effects`).
   - Dark solid-filled cards (`add_dark_card`) MUST render white body text and WCAG AA (`>= 4.5:1`) highlight colors (`pick_contrast_colors`). Never place dark text on dark fill or pale accent text on white!
   - **Ban Cookie-Cutter Card Grid Monotony:** Never build 3+ consecutive content slides with the exact same 3-column text-card grid. Alternate slide structures intentionally: Split Cover -> 300 DPI Chart + KPI Stack -> Side-by-Side Comparison / Dark Contrast Card -> Native Vector Flowchart -> Horizontal-Rule Table -> Closing.
5. **Anti-AI Indonesian Prose & Source Traceability (`PER-9` & `PER-4`):**
   - Polish visible slide copy and **Speaker Notes** through `.agents/skills/humanizer-indonesia/SKILL.md` (`voice-penulis-id.md`): **zero em-dash (`—`)**, zero AI clichés (*revolusioner*, *holistik*, *sinergitas*, *di tengah era*, *tak terbantahkan*, *delve*, *tapestry*, *game-changer*, *seamless*), zero first/second-person pronouns (`saya`, `aku`, `kita`, `kami`, `Anda`) on visible slide faces, and soft scholarly claims (*"Sepengetahuan penulis, belum ditemukan..."*).
   - Write natural **oral Indonesian Speaker Notes** (`notes_slide`) for every single slide in spoken bimbingan/sidang cadence (*kalimat tutur pembimbing/penguji*).
   - Every inline `[n]` tag on a slide MUST map 1-to-1 to `[n]` in that slide's `**Sumber:**` strip, tracing directly to `03. Drafts/`, `01. Literature/`, and `02. Data & Analysis/`.
6. **Mandatory Automated Audit + Visual PNG QA Loop:**
   Never hand a `.pptx` file to the student until BOTH checks pass with zero unresolved errors:
   - **Programmatic Audit:**
     ```powershell
     python scripts/verify_pptx.py "06. Output PPTX/<DeckName>.pptx"
     ```
   - **Visual PNG Render & Inspection:**
     ```powershell
     python scripts/render_pptx_qa.py "06. Output PPTX/<DeckName>.pptx" --out-dir "06. Output PPTX/qa_preview"
     ```
     Then inspect EVERY generated `sl_01.png .. sl_NN.png` visually via `read_file` acting as a strict **thesis examiner + art director** (check 1-second bold/regular hierarchy, zero fake `|` tables, zero wrapped kickers, zero accent bars crossing titles, zero illustration box seams, zero clipped chart legends/footnotes, readable contrast, and varied slide rhythm). Fix and re-verify any slide that looks cramped or amateur before finalizing.

---

## 3. Deck Workflow (`Phase 5B` Proposal & `Phase 7B` Final Defense)

Read [`references/slide-blueprints.md`](./references/slide-blueprints.md) for the exact slide-by-slide outlines across all 4 `PER-9/PKN/2020` archetypes.

1. **Resolve Inputs & Theme:**
   - Read `thesis_config.json`, `03. Drafts/Blueprint Skripsi.md`, and relevant chapters (`Bab I–III` for Proposal mode; `Bab I–V` + `02. Data & Analysis/results_summary.json` for Defense mode).
   - Confirm Design Track (STAN Default vs Custom Adaptation). For Custom Track, run `scripts/inspect_pptx_design.py` and visually inspect reference PNGs first to lock `06. Output PPTX/design_spec.json`.
2. **Generate Data Charts & Editorial Visuals into `06. Output PPTX/assets/`:**
   - Build bespoke `300 DPI` Matplotlib charts matched via `configure_matplotlib_theme(theme)`.
   - Optionally generate + auto-trim `2–4` minimal editorial spot illustrations (`Cover`, `Closing`, and key conceptual slides).
3. **Compile Deck via Dedicated Python Builder (`06. Output PPTX/build_proposal_pptx.py` or `build_defense_pptx.py`):**
   - Use `scripts/pptx_kit.py` primitives (`save_presentation_guarded` for saving!) so every shape, table, vector diagram, superscript/subscript, and speaker note stays 100% editable and protects manual PowerPoint edits from silent overwrite (pass `--force` only after user confirmation).
   - Include `Lampiran B1 / B2` backup slides at the end for technical matrices, model equations, or Q&A defense ammunition.
4. **Run Multi-Gate Audit & Visual QA:**
   - Execute `scripts/verify_pptx.py` -> fix all reported issues until exit `0`.
   - Execute `scripts/render_pptx_qa.py` -> visually inspect every `sl_*.png` -> fix layout/spacing polish -> re-run `verify_pptx.py`.
5. **Update Status & Hand Off Cleanly:**
   - Save final artifact to `06. Output PPTX/Proposal_Presentation.pptx` (Phase 5B) or `06. Output PPTX/Defense_Presentation.pptx` (Phase 7B).
   - Update `PROJECT_STATUS.md` and present a concise summary (slide count, editability tips, speaker notes tip, and Q&A backup slides included).
