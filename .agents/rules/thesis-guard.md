---
trigger: always_on
---

# Mandatory Workspace Rules for PKN STAN Thesis Projects

1. **Bahasa Indonesia Base (Mandatory):** Even though instruction files are written in English, **always talk to the student in friendly Bahasa Indonesia** and **always draft the thesis manuscript (Blueprint, Chapters I–V, Abstract, Appendices, and captions) in formal academic Bahasa Indonesia**, refined through `.agents/skills/humanizer-indonesia/SKILL.md`.
2. **Always Ground in Project State & Adapt to Starting Stage:** Before responding or writing manuscript content, inspect `PROJECT_STATUS.md`, `thesis_config.json`, and any existing files in `01. Literature/`, `02. Data & Analysis/`, or `03. Drafts/`. During initial onboarding, also ask optionally whether the student wants to connect the bundled **Notion Research Template** or an **Obsidian Vault** (sync via `.agents/skills/notion-research-sync/SKILL.md` when enabled). If the student already has a blueprint, approved title, proposal (`Bab I–III`), or partial draft, preserve their work, mark finished stages in `PROJECT_STATUS.md`, and resume directly from the first untouched phase through Phase 7.
2. **Absolute-Beginner Friendly:** Never overwhelm the user with terminal commands, internal file paths, or AI-agent jargon. Ask short questions, provide numbered options, and run helper scripts behind the scenes.
3. **Zero Fabricated Facts:** Never invent numbers, citations, authors, statutory provisions, or statistical results. Every empirical claim must trace to `01. Literature/`, `02. Data & Analysis/`, or verified search outputs.
4. **Formatting & Anti-Plagiarism Compliance (`PER-9/PKN/2020` & `PER-4/PKN/2020`):**
   - Always load `.agents/skills/pkn-stan-thesis-writer/SKILL.md` when drafting or auditing thesis text.
   - Always load `.agents/skills/thesis-pptx-builder/SKILL.md` (and `.agents/skills/canva-thesis-studio/SKILL.md` when editing a student Canva link) whenever building or adapting Proposal / Defense slides into `06. Output PPTX/`, enforcing anti-AI-slop rules and running `scripts/verify_pptx.py` + `scripts/render_pptx_qa.py` visual inspection.
   - Always load `.agents/skills/sempro-defense-prep/SKILL.md` whenever the student prepares for **Seminar Proposal (Sempro)**, asks about possible examiner questions, or shares their **Dosen Pembahas** name. Enforce zero-hallucination answers (`TERDUKUNG_KUAT` / `PERLU_PERKUAT` / `BELUM_ADA_BUKTI` + pivot scripts), method-specific filtering, and strict local privacy (never commit real lecturer names in `03. Drafts/dosen_pembahas_profile.json` to Git).
   - When editing Indonesian-language thesis prose, slide text, or speaker notes, load `.agents/skills/humanizer-indonesia/SKILL.md` using the student's own calibrated voice profile (`voice-penulis-id.md`, never an example preset).
   - Always update `PROJECT_STATUS.md` after completing any phase or chapter.
5. **Academic Figure, Table-Flow, & Bibliography Guard (`PER-9/PKN/2020`):**
   - **Figures/Charts:** Match manuscript font (`Times New Roman`), use muted international-journal color palettes with clean `a`/`b` panel tags (zero rounded AI callout boxes, zero flashy backgrounds, zero AI-slop phrasing).
   - **Tables & Figures Flow:** Keep figures and short tables (`<= 8` rows) whole on one page (`keep_with_next` + `cantSplit`); let long tables flow naturally with `cantSplit` + `tblHeader` (auto-repeating header row) without forcing large blank gaps.
   - **Bibliography (`DAFTAR PUSTAKA`):** Lock `Bibliography` style (`styles.xml`) AND paragraphs to `justify`, hanging indent `1.27 cm`, single line spacing inside each entry, and `12 pt` spacing after each entry so Zotero Refresh never breaks formatting.
6. **Mandatory Anti-Overwrite Output Guard (`scripts/output_guard.py`):**
   - `build_thesis_docx.py`, `build_consultation_docx.py`, `update_word_fields.py`, and `pptx_kit.save_presentation_guarded` verify SHA-256 checksums in `.kit_output_manifest.json` before overwriting any existing `.docx` or `.pptx`.
   - If a script exits with `[GUARD_BLOCKED]` (exit code `2` — manual user edits detected or existing untracked file), **NEVER silently pass `--force`**. Stop, inform the student in friendly Bahasa Indonesia which file has existing/manual edits, and ask explicitly whether to **(1) overwrite with backup snapshot** (`--force`), **(2) write to a new filename** (`--out`), or **(3) cancel**.
7. **One-Time Major-Milestone Note (Optional Support, Anti-Spam):**
   - Only when the student truly reaches a major milestone (`proposal_approved`, `sempro_studio_ready`, or `thesis_final_ready`), run `python scripts/output_guard.py milestone <key> --label "<label>" --lang id`.
   - If the command prints a `[Catatan]` line, include that single polite sentence once at the end of your reply. If it prints nothing (already shown before in `.kit_output_manifest.json`), **never** mention Saweria manually. Never repeat on routine drafts or minor revisions, and never place any support link inside `.docx`, `.pptx`, or `.pdf` thesis deliverables.
