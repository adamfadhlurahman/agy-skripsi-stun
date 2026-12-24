---
name: canva-thesis-studio
description: Integrates Canva Official MCP (`https://mcp.canva.com/mcp`) and `@canva/cli` (`canva api`) into PKN STAN thesis presentation workflows (`Phase 5B` Proposal & `Phase 7B` Defense). Supports editing a student's Canva URL directly or exporting Canva designs to PPTX with strict token-efficiency, WCAG contrast, layout variety, and zero AI slop.
license: Apache-2.0
---

# Canva Thesis Studio (Official Canva + Token-Lean + Anti-Slop)

> **Apache-2.0 Modification Notice (Section 4(b)) & Trademark Disclaimer (Section 6):** Modified from [`canva-sdks/canva-skills`](https://github.com/canva-sdks/canva-skills) on **2026-12-24** to add thesis presentation guardrails, token-lean workflow routing, and `canva-craft-playbook.md` quality checks. Original `LICENSE` and `NOTICE` are preserved inside this directory. This project is independent and **not affiliated with, endorsed by, or sponsored by Canva**.

Activate whenever the student chooses **Track 3 (Link / Desain Canva Sendiri)** during **Phase 5B / Phase 7B**, or shares a Canva link (`canva.com/design/...`, `canva.link/...`) to populate, review, restyle, or export their thesis slides.

> **Reference Attribution (Apache-2.0):** Detailed official Canva MCP & CLI procedures live in `./references/` (`canva-agent-guide.md`, `canva-edit-design.md`, `canva-design-feedback.md`, `canva-brand-check.md`, `canva-cli.md`), plus our template-agnostic first-try quality playbook in **`references/canva-craft-playbook.md`**. Read **on demand** only when that step runs so idle context overhead stays near zero.

---

## 1. Easy 2-Click Connect & Connectivity Routing (Graceful Fallback)

Check what is active in the current session before calling tools:
1. **Official Canva MCP (`https://mcp.canva.com/mcp`) — Recommended Easiest Path:**
   - Look for exposed `create-design` / `read-design` / `edit-design` / `resolve-shortlink` tools (or check `list_plugin_accounts`).
   - **If not installed/enabled yet inside Antigravity (AGY):** enable the official `canva` plugin (`agy.exe plugin enable canva`) or search the Agent Marketplace for **`canva`** (`antigravity-plugins-partners/plugin/canva`) and show `<plugin-card catalog-id="canva"></plugin-card>` right in chat so the student clicks **Install / Sign In** directly in the Plugins Manager — zero terminal, zero API keys, and zero OAuth JSON config!
   - **Do NOT confuse MCP login with `@canva/cli` login:** Once Official Canva MCP is authenticated, skip `canva login` completely unless the student explicitly requests scripted bulk REST exports.
2. **Official `@canva/cli` (`canva api`) — Optional Scripted Path:**
   - Check `canva --version` (requires Node v24 + npm v11) for low-token scripted exports, folder reads, or `--dry-run` checks without MCP roundtrips. Read `references/canva-cli.md` only when using CLI commands.
3. **Zero-MCP / Offline Fallback:**
   - If neither Canva MCP nor signed-in `@canva/cli` is available, guide the student in plain Bahasa Indonesia to download their Canva deck as **Microsoft PowerPoint (`.pptx`)** -> drop into `templates/custom_pptx_reference/` -> seamlessly continue via **Track 2 (`inspect_pptx_design.py` + `pptx_kit.py` + `verify_pptx.py`)**. Never fail silently or pretend a Canva tool ran.

---

## 2. Choose the Best Sub-Path for the Student's Thesis Slides

1. **Sub-Path 3A · Direct Live Canva Edit (When Student Wants Final Deck in Canva):**
   - Load `references/canva-edit-design.md` AND **`references/canva-craft-playbook.md`** (plus `references/canva-brand-check.md` if Brand Kit applies).
   - Resolve the student's shared link (`resolve-shortlink` or extract `D...` ID) once and **cache `design_id` for the entire session**.
   - Ground 100% of slide text, statistics, model specs, and citations in `03. Drafts/` and `02. Data & Analysis/` (zero fabricated figures).
   - For illustrations on tinted/white slides, snap exterior background pixels to the exact slide hex using `python scripts/snap_canvas_bg.py --input <raw> --output <seamless.png> --hex "<slide_hex>"` so zero faint box seams appear.
   - Upload verified `300 DPI` charts (`plt.rcParams["text.parse_math"] = False`, synced palette, generous padding) and seamless illustrations via `create-upload-url` + `curl.exe -sS -X POST -H "Content-Type: application/octet-stream" --data-binary "@<file>" "<upload_url>"` (expect HTTP `201` + `mediaId`).
   - Edit inside a single transaction (`open_transaction: true` -> `finalize: "keep_open"`), enforce every **First-Try Craft Standard (Section 4)**, run the **Art-Director Critic Gate** on thumbnails of **every modified page** (`references/canva-craft-playbook.md` Section 7), fix every defect *before* previewing, obtain explicit user approval, then commit (`finalize: "commit"`, separate call with no `operations`). Offer a backup `.pptx` / `.pdf` export into `06. Output PPTX/`.
2. **Sub-Path 3B · Canva Look + Heavy Academic Precision (Hybrid Bridge):**
   - If the student's deck requires heavy econometric tables, native XML superscripts/subscripts (`CO₂e`, `R²`, `^[1,2]^`), custom Matplotlib diagnostic charts, or strict `scripts/verify_pptx.py` audit -> export the styled Canva template to `.pptx` (`templates/custom_pptx_reference/`), extract exact design tokens via `scripts/inspect_pptx_design.py`, and compile `06. Output PPTX/` cleanly with `scripts/pptx_kit.py`.

---

## 3. Token-Efficiency Discipline (Mandatory)

- **Cache Session IDs:** Store `design_id`, `brand_template_id`, and `folder_id` once resolved; never call `search-designs` or `list-brand-kits` repeatedly for the same object.
- **Targeted Page Reads:** When editing specific slides, fetch `read-design` thumbnails only for the pages touched, not full-deck metadata on every minor edit.
- **Bounded Async Polling:** For async jobs (`get-create-design-async-job`, `export-design`), wait deliberately and cap retries (`<= 5` polls). Never loop tight polling calls that burn tokens.
- **CLI Over Chatty Loops:** Prefer `canva api` (`@canva/cli`) for batch exports, folder listings, or `--dry-run` validation when visual MCP editing is unnecessary.

---

## 4. Non-Negotiable First-Try Craft & Anti-AI-Slop Standards

Whether editing live in Canva (preserving the student's own palette/template) or bridging to PPTX, **never ship an amateur v1 draft**. Follow **`references/canva-craft-playbook.md`** in full:
- **Real Hierarchy (Never Flat Bold):** Canva MCP `format_text` applies to the **entire** element, so ALWAYS split bold headings/kickers and regular muted body/bullets into separate text elements. State honestly if `font_family` cannot be changed via MCP (student can swap in ~10s in Canva UI or use Track 2 `.pptx`).
- **Native Aligned Tables & KPI Strips (Zero Fake `|` Pipes):** Build real aligned column rectangles, alternating zebra rows, subtle accent highlight row, and thin vertical hairline dividers for KPI strips. Never simulate tables with `|` pipes.
- **Clean Unicode Math (Zero ASCII Math):** Use `CO₂e`, `R²`, `×`, `−`, `≤`, `≥`, `Σ`, `α`, `τ`, `φ`, and clean subscripts inside Canva text boxes.
- **Seamless Visuals & Clip-Free `300 DPI` Charts:** Run `scripts/snap_canvas_bg.py` on generated illustrations to remove faint rectangular box seams. In Matplotlib charts, always set `text.parse_math = False`, sync palette/canvas hex, use `fig.text(...)` for titles/footnotes, add label halos, and keep legends clear of plotted lines.
- **Anti-Slop Indonesian Copy:** Polish headlines, bullets, and Speaker Notes with `.agents/skills/humanizer-indonesia/SKILL.md` (`voice-penulis-id.md`). Zero em-dashes (`—`), zero first/second-person pronouns (`saya`, `aku`, `kita`, `kami`, `Anda`) on visible slide faces, zero hollow hype buzzwords (*revolusioner*, *holistik*, *sinergitas*, *di tengah era*, *tak terbantahkan*, *game-changer*, *seamless*), and inline citations mapped to `Sumber:`.
- **Legible Typography Floor & WCAG Contrast (`>= 4.5:1`):** Body/bullet text **>= `10.5 pt`** (`10.0 pt` absolute minimum); widen kickers/badges to avoid awkward wraps; push dense appendices to backup `Lampiran B1–B5` slides. Never leave pale text on light backgrounds or dark text on dark cards.
- **Anti-Monotony Layout Rhythm:** Never repeat identical 3-card or 3-column grids on consecutive slides. Alternate cleanly between split cover, chart + KPI column, vector diagram, minimalist native table, and dark/tinted callouts.
- **Mandatory Art-Director Critic Gate:** Inspect rendered Canva thumbnails for **every modified page** (or `render_pptx_qa.py` PNGs if exported to `.pptx`), critique each slide like a strict thesis examiner + art director, repair all defects *inside the open transaction*, and re-check before asking user approval to commit.
