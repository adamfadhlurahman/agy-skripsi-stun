# Custom Design Adaptation Protocol ("Strict Clone & Upgrade")

Use this guide whenever a student selects **Track 2 (Adaptasi Desain Pilihan Sendiri)** in Phase 5B or Phase 7B instead of the Default PKN STAN Editorial Navy-Gold design.

---

## Step 1 — Deterministic Visual & Structural Extraction (Zero Guessing)

### Case A · Student Provided a Reference `.pptx` File
Ask the student to place the file inside `templates/custom_pptx_reference/` (or note its path), then run:
```powershell
python scripts/inspect_pptx_design.py "templates/custom_pptx_reference/<ref.pptx>" --out "06. Output PPTX/design_spec.json" --render-dir "06. Output PPTX/qa_preview/ref"
```
Then **inspect both**:
1. `06. Output PPTX/design_spec.json` (`slide_w_in`, `slide_h_in`, `canvas`, `primary`, `secondary`, `accent`, `surface_soft`, `font_head`, `font_body`, `accent_bar_style`, `rounded_cards`).
2. Every rendered reference image in `06. Output PPTX/qa_preview/ref/sl_*.png` using `read_file` so subtle visual motifs (border thickness, header stripe geometry, badge corners, whitespace rhythm) are cloned accurately without hallucination.

### Case B · Student Provided Screenshots, Canva Exports, or PDF Slides
1. Inspect every image/PDF page directly using `read_file` (or render PDF pages via `pymupdf` into `06. Output PPTX/qa_preview/ref/` first).
2. Manually record exact observed hex colors, aspect ratio, `accent_bar_style` (`left_split` / `top_band` / `minimal`), card corner style (`rounded_cards: true|false`), and font pairing into `06. Output PPTX/design_spec.json`.

---

## Step 2 — Mandatory "Clone & Upgrade" Guardrails

Even when cloning a custom template, **never blindly copy flaws from a messy reference deck**. Always enforce these 5 strict upgrades cleanly via `ThemeTokens.from_json("06. Output PPTX/design_spec.json")`:

1. **Legibility Font Upgrade:**
   - If the student's reference deck used cramped `7–9 pt` body text, `pptx_kit.py` + `verify_pptx.py` automatically enforce **`>= 10.0 pt` body / `>= 8.5 pt` tables / `>= 18.0 pt` titles**. Split overflowing content onto a second slide or into `Lampiran B1/B2`.
2. **Contrast Repair:**
   - If the reference mixes dark cards with muted text or pale yellow text on white, compute luminance with `theme.contrast_pair(...)` so dark shapes always receive crisp light text and bright highlight runs, while light shapes receive dark slate/ink text.
3. **100% Native Editable Objects & First-Try Taste Parity:**
   - Do **not** clone content as flattened background bitmaps, screenshot tables, or fake `|` pipe tables. Rebuild every card, badge, chart frame, arrow diagram, KPI strip (`add_kpi_stack` or thin hairlines), and zebra table (`add_styled_table(..., highlight_rows={...})`) using native `pptx_kit.py` shapes while preserving the visual grammar of the student's reference!
   - Keep **bold** headings/kickers clearly separated from **regular** muted body copy (`theme.slate`) and use native XML subscripts/superscripts (`CO~2~e`, `R^2^`) or Unicode math (`≤`, `≥`, `×`, `−`, `Σ`, `α`) — never raw ASCII math or flat-bold walls (`verify_pptx.py` checks both!).
4. **Synced Data Charts & Seamless Illustrations (White or Tinted Canvas):**
   - Call `configure_matplotlib_theme(theme)` (which sets `text.parse_math = False` automatically so currency pairs like `US$18–32` never break) so all `300 DPI` Matplotlib charts adopt the custom `primary`, `secondary`, `accent`, and `canvas` colors, with `fig.text(...)` titles/footnotes, clear legends, and subtle label halos.
   - Match editorial spot illustrations (Cover, Closing, conceptual slides) to the custom canvas & palette and insert with `add_picture_fit(..., auto_trim=True, snap_bg_hex=theme.canvas_hex)` so **tinted** custom canvases have zero faint rectangular box seams!
5. **Non-Negotiable Academic, Anti-AI & Art-Director Critic Gate:**
   - Apply `humanizer-indonesia` (`voice-penulis-id.md`), zero em-dash (`—`), zero placeholders, 1-to-1 `[n]` <-> `Sumber:` parity, oral Bahasa tutur Speaker Notes, `verify_pptx.py` (`exit 0`, resolve warnings too!), and `render_pptx_qa.py` slide-by-slide critic PNG review before delivering.
