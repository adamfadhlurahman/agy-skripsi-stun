---
name: sempro-defense-prep
description: Prepares PKN STAN students for Seminar Proposal (Sempro) across ALL thesis topics, disciplines, and research methods (quantitative causal, quantitative descriptive/SEM, qualitative, mixed methods, descriptive simulation, and descriptive system design). Runs a pre-Sempro Golden Thread readiness audit, generates a grounded zero-hallucination Q&A bank from the student's Bab I-III and verified literature PDFs, optionally profiles the assigned Dosen Pembahas locally (public academic background + private notes), and builds the offline single-file interactive Sempro_Defense_Studio.html with print-ready PDF styling, timer, mock-sidang mode, Citation Proof Vault, 30s glossary, and Post-Sempro Revision Tracker.
---

# Sempro Defense Studio & Readiness Prep (`Phase 5C`)

Activate this skill automatically whenever the student finishes drafting their Thesis Proposal (`Bab I-III`), asks to prepare for **Seminar Proposal (Sempro)**, asks what examiners might ask, mentions their **Dosen Pembahas**, or wants practice material / cheat sheets / revision tracking for Sempro.

> **Golden Beginner Rule:** Never ask the student to type commands, skill names, or JSON files. Speak in friendly, natural **Bahasa Indonesia**, ask at most 2-3 simple questions, run every audit and builder script silently behind the scenes, and deliver ready-to-use files (`06. Output PPTX/Proposal_Presentation.pptx` + `06. Output PPTX/Sempro_Defense_Studio.html`).

---

## 1. Inclusive Method Detection (Zero Topic Left Behind)

Read `thesis_config.json`, `03. Drafts/Blueprint Skripsi.md`, and `03. Drafts/Bab I..III*.md`, then classify the proposal into one primary method tag (matching `applies_to` in [`references/sempro_pattern_bank.json`](./references/sempro_pattern_bank.json)):

- `quantitative_causal`: OLS, panel FE/RE/CEM, DiD, PSM, IV/2SLS, GMM, event study, logit/probit, VAR/VECM, ARDL.
- `quantitative_descriptive`: Survey/Likert, CB-SEM, PLS-SEM, validity/reliability, financial ratios, descriptive indices/trends.
- `qualitative`: Case study, phenomenology, policy implementation, document analysis, thematic/NVivo coding, interviews.
- `mixed_methods`: Explanatory sequential, exploratory sequential, convergent parallel.
- `descriptive_simulation`: Policy/tariff/incentive simulation, *tax expenditure* / *revenue forgone*, counterfactual, cost-benefit / CEA, fiscal incidence.
- `descriptive_design`: Information system, dashboard, prototype, SDLC/Agile, UML/ERD/BPMN, internal control workflow, PIECES/TAM/UTAUT/COSO/COBIT.

Always filter pattern templates by `all` + the student's detected method tag(s) so **never** ask a Qualitative student about Hausman tests or a Quantitative Causal student about interview saturation!

---

## 2. Three Simple Questions Before Building (Only Ask What's Missing)

1. **Durasi paparan Sempro:** Default `10 menit` (konfirmasi bila prodi memberi `7`, `12`, atau `15` menit).
2. **Nama *Dosen Pembahas* / Penguji (opsional):** Jelaskan jujur bahwa kalau sudah diumumkan, agent bisa meriset **latar belakang akademik publik** dosen (fokus riset, metode yang sering dipakai, regulasi terkait) untuk menyiapkan strategi argumen yang lebih tajam. **Semua data nama dosen disimpan 100% lokal** di `03. Drafts/dosen_pembahas_profile.json` (otomatis diabaikan `.gitignore` agar tidak pernah bocor ke Git).
3. **Catatan gaya dosen dari senior (opsional):** Jika mahasiswa punya catatan pribadi gaya bertanya pembahasnya, agent merangkumnya secara lokal di tab *Tips Dosen Pembahas*. Jika belum tahu siapa pengujinya, lewati saja tanpa memblokir proses.

---

## 3. Five-Step Execution Workflow (Behind the Scenes)

### Step A: Run Pre-Sempro Golden Thread & Readiness Audit
```powershell
python scripts/audit_sempro_readiness.py --config thesis_config.json --out "03. Drafts/sempro_audit_report.json"
```
Fix or transparently flag every finding (missing `RM <-> Tujuan` link, chart without source/period, missing `Scope Out`, missing Path B data mitigation, citations missing from `zotero_map.json` or PDF files missing in `01. Literature/`, pronouns `saya/aku/kita/kami/Anda`, em-dashes).

### Step B: Optional Local *Dosen Pembahas* Profiling (Public Academic Facts Only)
If the student provided examiner name(s):
- Search **public academic sources only** (`search_web` targeting Google Scholar, SINTA, official university faculty pages, Kemenkeu/journal profiles, plus `scripts/search_papers.py` if helpful) to verify:
  - Education / field of expertise
  - Core research topics & recurring regulatory focus
  - Preferred methodological lenses (qualitative / econometric / audit / policy / system design)
  - 2-5 verifiable publications (never fabricate paper titles!)
- Combine strictly factual public background with any personal notes the student voluntarily supplied.
- Save to **`03. Drafts/dosen_pembahas_profile.json`** following [`references/dosen_pembahas_profile.example.json`](./references/dosen_pembahas_profile.example.json).
- **Anti-Gossip & Privacy Rule:** Never invent personality traits, never copy rumors from forums, and never commit `dosen_pembahas_profile.json` to Git. Keep `tips` focused purely on constructive academic framing (e.g., *"Karena fokus riset penguji kuat di ekonometrika panel, tekankan identifikasi endogenitas dan uji ketahanan sejak slide 9."*).

### Step C: Build Grounded, Zero-Halu `03. Drafts/sempro_defense_pack.json`
Using [`references/sempro_pattern_bank.json`](./references/sempro_pattern_bank.json) (72 core patterns across 6 empirical examiner archetypes + 18 optional `biru` bonus patterns) and [`references/sempro_defense_pack.example.json`](./references/sempro_defense_pack.example.json):

1. **Select & Personalize 25-40 Core Questions** (balanced across `hijau`, `kuning`, `merah`, plus all relevant archetypes, **rewritten specifically around the student's actual title, variables/informants, regulations, and chapters!**):
   - **`answer_oral`**: Spoken Indonesian cadence (20-45 seconds), calm, polite, never defensive. Polished naturally (zero em-dash, zero AI cliches).
   - **`evidence_anchor`**: Exact pointer to `Bab / Subbab / Tabel / Gambar` in the student's proposal AND verified `Author (Year, hlm. X)` from `01. Literature/`.
   - **`honesty_status`** (mandatory anti-halu flag!):
     - `TERDUKUNG_KUAT`: Supported directly by verified proposal text & PDF/data.
     - `PERLU_PERKUAT`: Partially addressed; give the honest answer + what to tighten before Sempro.
     - `BELUM_ADA_BUKTI`: **Never invent an answer!** Provide a dignified **`pivot_script`** showing how to acknowledge the gap calmly and note it as a revision/limitation item.
   - **`followup_trap`**: 1 realistic second-wave follow-up question.
   - **`slide_ref`**: Maps straight to the slide (`Slide 1-12` or `Backup B1-B5`).
2. **Build `golden_thread`** (1 row per `RM1..RMk`: `RM -> Tujuan -> Teori/Regulasi -> Variabel/Kriteria -> Data -> Metode -> Ekspektasi Output -> status`).
3. **Build `method_alternatives`** (2-4 sharp comparisons answering *"Mengapa metode A dan bukan B?"* tailored strictly to the student's method).
4. **Build `citation_vault`** (*"Tunjukkan Kalimat Aslinya!"*): 5-10 highest-risk claims mapped directly to verified local PDF filenames in `01. Literature/`, exact page number, and real excerpt/paraphrase. **Never fabricate a page number or quote!** If a PDF is not yet downloaded locally, label clearly `"PDF belum ada di 01. Literature/ (segera unduh sebelum Sempro)"`.
5. **Build `glossary_30s`**: 8-12 key technical/foreign terms explained in 1 crisp plain-Indonesian sentence (*Explain Like I'm 5* style).
6. **Build `bonus_current_issue`** (separate **`Biru` tab**, 6-10 relevant items): Verified current public-finance/policy issues + core program concepts tied lightly to the topic, with explicit `verify_note` reminding the student to double-check latest APBN/regulation figures before Sempro day.
7. **Build `blind_pitch_60s`**: 4-5 concise sentences summarizing *Fenomena -> Gap -> RM -> Metode/Data -> Batasan*, ready to practice without looking at slides.
8. **Seed `revision_checklist`**: Actionable pre-Sempro items pulled straight from `sempro_audit_report.json` (plus space for the student to add examiner revision notes during Sempro).

### Step D: Build Offline Interactive `06. Output PPTX/Sempro_Defense_Studio.html`
```powershell
python scripts/build_sempro_studio.py --pack "03. Drafts/sempro_defense_pack.json" --bank ".agents/skills/sempro-defense-prep/references/sempro_pattern_bank.json" --profile "03. Drafts/dosen_pembahas_profile.json" --out "06. Output PPTX/Sempro_Defense_Studio.html"
```
*(If `03. Drafts/dosen_pembahas_profile.json` does not exist yet, omit `--profile` or let the script handle it gracefully.)*

This single self-contained HTML file (zero server, zero external CDN/JS dependencies, works offline on laptop or phone) ships:
- **Tab 1 · Ringkasan & Readiness:** *Golden Thread* matrix, *Why This Method vs Alternative*, *Scope In / Out*, *Blind Pitch 60 Detik*, and live **Timer Latihan Presentasi** (default 10 menit).
- **Tab 2 · Bank Q&A Proposal (`Hijau / Kuning / Merah`):** Instant search, difficulty/section/archetype/honesty filters, **Mode Mock-Sidang** (shuffle, countdown, hide/reveal answer), progress tracking (`Dikuasai` / `Perlu Latihan` persisted in `localStorage`), plus toggle to browse all **72 pola universal** from the anonymized bank.
- **Tab 3 · Tips Dosen Pembahas (Privat / Lokal):** Shows public academic background + framing strategy cards when present, or a clear empty-state explaining how to tell the agent the examiner's name later.
- **Tab 4 · Citation Vault & Kamus 30s:** Exact quote/PDF/page lookup table + plain-language technical term cards.
- **Tab 5 · Bonus Opsional (`Biru`):** *Current Issue* & Konsep Dasar Prodi, cleanly isolated from core Proposal prep.
- **Tab 6 · Tracker Revisi Sempro:** Interactive checklist (`Belum / Proses / Selesai`) where the student can add new examiner notes during Sempro and **1-click Export JSON / Markdown** ready to feed straight back into `thesis-autopilot` **Phase 6**!
- **1-Click `Cetak / Simpan PDF`:** Clean `@media print` stylesheet turns all tabs into a crisp, readable pocket book PDF (`Ctrl+P` -> Save as PDF).

### Step E: Sync With `Proposal_Presentation.pptx` (`Phase 5B`) & Hand Off Simply
- Ensure slide references (`Slide 1-12` + `Backup B1-B5`) in `Sempro_Defense_Studio.html` match the built `06. Output PPTX/Proposal_Presentation.pptx`.
- Update `PROJECT_STATUS.md` with Sempro Readiness status.
- Present a concise, friendly Bahasa Indonesia summary: where both files live, how many core vs bonus Q&As were personalized, any `[PERLU_PERKUAT]` / `[BELUM_ADA_BUKTI]` red flags to address before Sempro, and a reassuring tip on practicing with **Mode Mock-Sidang** and **Blind Pitch 60 Detik**.
