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

1. **Durasi paparan Sempro:** Default **`20 menit`** (konfirmasi bila prodi menetapkan **`5 menit`**, `10`, `12`, atau `15` menit). Timer HANYA diletakkan di Speaker Notes dan tab `Simulasi Paparan` di HTML Studio, **tidak pernah ditampilkan di wajah slide**. Untuk format **`5 menit` ketat (~550–650 kata lisan)**, fokuskan slide inti pada *Latar Belakang & Gap*, *RM & Tujuan*, *Kerangka Pikir*, *Metode & Alasan*, serta *Kontribusi*, lalu siapkan **`Lampiran` 100% native editable** khusus sesi diskusi (Benang Merah, Metode vs Alternatif, Pembeda 2–3 Riset Terdahulu, dan Kesiapan Akses Data).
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
- **Dosen Pembahas Official Portraits (100% Offline, Accurate & Never Broken):**
  - **NEVER** leave a bare external `photo_url` hotlink (it breaks offline, behind firewalls, or when Drupal/WordPress sites rotate `?itok=` tokens!).
  - **NEVER** guess image filenames (e.g., `/team/name.jpg` — real files are often named `Background Foto Dosen (3).jpg`!).
  - Use `search_web` (`site:<kampus>.ac.id "<Full Name>"`, e.g., `site:pknstan.ac.id`) to locate the lecturer's **official individual profile page** or prodi directory page, verify **full name + prodi/unit**, and save it as `"profile_page_url"` (or `"photo_source_url"` only when copied directly from that verified page).
  - Run the dedicated verifier & offline embedder:
    ```powershell
    python scripts/fetch_dosen_photos.py --profile "03. Drafts/dosen_pembahas_profile.json"
    ```
    It verifies the lecturer's core name on the page (accuracy guard), extracts the portrait bound to that name, rejects logos/banners/tiny images, resizes cleanly (`320px` JPEG), and embeds offline base64 `photo_data_uri`! If no official public photo exists, leave `photo_data_uri` empty (clean monogram fallback — **never** use a namesake photo or AI-generated face!).
- Combine strictly factual public background with any personal notes the student voluntarily supplied.
- Save to **`03. Drafts/dosen_pembahas_profile.json`** following [`references/dosen_pembahas_profile.example.json`](./references/dosen_pembahas_profile.example.json).
- **Anti-Gossip & Privacy Rule:** Never invent personality traits, never copy rumors from forums, and never commit `dosen_pembahas_profile.json` to Git. Keep `tips` focused purely on constructive academic framing (e.g., *"Karena fokus riset penguji kuat di ekonometrika panel, tekankan identifikasi endogenitas dan uji ketahanan sejak slide 9."*).

### Step C: Build Grounded, Zero-Halu `03. Drafts/sempro_defense_pack.json`
Using [`references/sempro_pattern_bank.json`](./references/sempro_pattern_bank.json) (72 core patterns across 6 empirical examiner archetypes + 18 optional `biru` bonus patterns) and [`references/sempro_defense_pack.example.json`](./references/sempro_defense_pack.example.json):

1. **Select & Personalize `>= 50` Core Questions** (minimum 50 Q&A inti komprehensif, balanced across `hijau`, `kuning`, `merah`, plus all relevant archetypes, **rewritten specifically around the student's actual title, variables/informants, regulations, and chapters!**):
   - **`answer_oral`**: Spoken Indonesian cadence (20-45 seconds), calm, polite, never defensive. Polished naturally (zero em-dash, zero AI cliches).
   - **`answer_deep`**: Deeper conceptual & empirical explanation (1 full paragraph) so the student genuinely masters the topic, not just memorizing a short line.
   - **`evidence_anchor`**: Exact pointer to `Bab / Subbab / Tabel / Gambar` in the student's proposal AND verified `Author (Year, hlm. X)` from `01. Literature/`.
   - **`honesty_status`** (mandatory anti-halu flag!):
     - `TERDUKUNG_KUAT`: Supported directly by verified proposal text & PDF/data.
     - `PERLU_PERKUAT`: Partially addressed; give the honest answer + what to tighten before Sempro.
     - `BELUM_ADA_BUKTI`: **Never invent an answer!** Provide a dignified **`pivot_script`** showing how to acknowledge the gap calmly and note it as a revision/limitation item.
   - **`followup_trap` + `followup_answer`**: 1 realistic second-wave follow-up question **ALWAYS paired with a full substantive `followup_answer`** (never leave a bare follow-up without its answer!).
   - **`slide_ref`**: Maps straight to the slide (`Slide 1-11`, `DP 1/3..3/3`, `Penutup`, or `Lampiran 1-5` — **never label slides `"Backup"`**!).
2. **Build `deck_slides` (Mandatory Synced Rehearsal Deck):** One entry per slide matching the student's actual Canva/PPTX deck (`index`, `code`, `section`, `title`, `duration_sec` totaling `presentation_minutes * 60`, `bullets`, and full oral `script` matching Speaker Notes!). Whenever the student edits/reorders their slides, ALWAYS re-sync `deck_slides` and rebuild `Sempro_Defense_Studio.html`!
2. **Build `golden_thread`** (1 row per `RM1..RMk`: `RM -> Tujuan -> Teori/Regulasi -> Variabel/Kriteria -> Data -> Metode -> Ekspektasi Output -> status`).
3. **Build `method_alternatives`** (2-4 sharp comparisons answering *"Mengapa metode A dan bukan B?"* tailored strictly to the student's method).
4. **Build `citation_vault`** (*"Tunjukkan Kalimat Aslinya!"*): 5-10 highest-risk claims mapped directly to verified local PDF filenames in `01. Literature/`, exact page number, and real excerpt/paraphrase. **Never fabricate a page number or quote!** If a PDF is not yet downloaded locally, label clearly `"PDF belum ada di 01. Literature/ (segera unduh sebelum Sempro)"`.
5. **Build `glossary_30s` (Kamus Utuh Pra-Sempro, Anti-Halu & Terverifikasi PDF):** Bangun kamus istilah asing/teknis/akuntansi/metode yang komprehensif (minimal 12–50+ istilah sesuai kepadatan proposal) sehingga mahasiswa pemula benar-benar paham sebelum paparan. Untuk setiap istilah sertakan: `category`, `pronunciation`, `simple_def` (bahasa awam), `analogy`, `example_proposal`, `why_it_matters`, `proposal_loc` (halaman cetak & subbab **Daftar Isi** resmi, **bukan** `1.6 Sistematika Penulisan Skripsi`), dan `sources` (array kutipan **kalimat utuh substantif** dari PDF lokal `01. Literature/` dengan status `PDF_VERIFIED` — atau jujur `PDF_SUMMARY` untuk hasil pindai OCR lama / tabel angka, dan `DAFTAR_PUSTAKA_ONLY` bila belum ada PDF lokal). **Jalankan audit wajib:**
   ```powershell
   python scripts/verify_glossary_sources.py --pack "03. Drafts/sempro_defense_pack.json" --lit-dir "01. Literature" --audit
   ```
   *(Jangan pernah mengutip baris header penulis, email, kode JEL, katalog perpustakaan, daftar isi, atau potongan tengah kata!)*
6. **Build `bonus_current_issue`** (separate **`Biru` tab**, 6-10 relevant items): Verified current public-finance/policy issues + core program concepts tied lightly to the topic, with explicit `verify_note` reminding the student to double-check latest APBN/regulation figures before Sempro day.
7. **Build `blind_pitch_60s`**: 4-5 concise sentences summarizing *Fenomena -> Gap -> RM -> Metode/Data -> Batasan*, ready to practice without looking at slides.
8. **Seed `revision_checklist`**: Actionable pre-Sempro items pulled straight from `sempro_audit_report.json` (plus space for the student to add examiner revision notes during Sempro).

### Step D: Build Offline Interactive `06. Output PPTX/Sempro_Defense_Studio.html`
```powershell
python scripts/build_sempro_studio.py --pack "03. Drafts/sempro_defense_pack.json" --bank ".agents/skills/sempro-defense-prep/references/sempro_pattern_bank.json" --profile "03. Drafts/dosen_pembahas_profile.json" --out "06. Output PPTX/Sempro_Defense_Studio.html"
```
*(If `03. Drafts/dosen_pembahas_profile.json` does not exist yet, omit `--profile` or let the script handle it gracefully. To immediately open on a phone/tablet on the same Wi-Fi via QR code, append `--serve-qr` OR run `python scripts/share_sempro.py "06. Output PPTX/Sempro_Defense_Studio.html"`.)*

This single self-contained warm-editorial HTML file (v3.6, zero server, zero external CDN/JS dependencies, **fully responsive on phone/tablet/desktop** with 3-state grids, card-reflow tables on `<=720px`, auto-sizing 3D Flashcards + swipe, WCAG AA contrast, dark/light warm theme, and built-in **Bagikan / HP modal** for 1-click HTML download with progress snapshot, Web Share API, Export/Import Progress JSON, and live QR when served via `share_sempro.py`) ships **7 tabs**:
- **Tab 1 · Ringkasan:** Animated hero with mastery ring, *Blind Pitch 60 Detik* countdown, *Golden Thread* matrix, *Why This Method vs Alternative*, *Scope In / Out*, and collapsible **Catatan Kesiapan Internal** (housing draft/audit reminders removed from visible slides!).
- **Tab 2 · Simulasi Paparan (`20'`):** Dedicated rehearsal studio synced to `deck_slides`! Live dark projector preview card, bullets, toggleable oral script (*Mode Hafal*), per-slide animated SVG countdown ring + global `20:00` bar, keyboard shortcuts (`←/→`, `Space`), pace delta badge, and slide jump strip.
- **Tab 3 · Bank Q&A Inti (`>= 50`):** Dual view (**Mode Baca** + **Flashcard 3D** + **Mock-Sidang Acak**), instant search/filters, comprehensive `answer_oral` + expandable `answer_deep` + `followup_trap` & **`followup_answer`**, persisted mastery tracking (`localStorage`).
- **Tab 4 · Pola Arsip (`72 + 18`):** All 72 universal core patterns + 18 optional `biru` bonus patterns, **every single one equipped with comprehensive `model_answer` + `followup_answer`**!
- **Tab 5 · Panel Dosen (Privat / Lokal):** Editorial portrait cards with **offline embedded base64 `photo_data_uri`** (auto-verified & embedded via `scripts/fetch_dosen_photos.py`, with clean monogram fallback if no public official photo exists), academic background, framing strategies, watch-outs, and likely probe angles.
- **Tab 6 · Bukti & Kamus:** Exact *Citation Proof Vault* PDF/page table + **Kamus Utuh Pra-Sempro** (search, filter kategori & *"Belum Dipahami"*, `Mode Baca Utuh` default + `Mode Flashcard 3D`, analogi, cara ucap, contoh di proposal, progres `localStorage`, dan kotak **`Asal Sumber Terverifikasi (Cek PDF)`** ber-badge `PDF_VERIFIED` / `PDF_SUMMARY` / `Daftar Pustaka`).
- **Tab 7 · Revisi Sempro:** Interactive checklist (`Belum / Proses / Selesai`), add examiner notes live during Sempro, 1-click **Export JSON / Markdown**, and **1-click `Cetak PDF`** (`@media print`).

### Step E: Sync With `Proposal_Presentation.pptx` (`Phase 5B`) & Hand Off Simply
- Ensure slide references (`Slide 1-12` + `Backup B1-B5`) in `Sempro_Defense_Studio.html` match the built `06. Output PPTX/Proposal_Presentation.pptx`.
- Update `PROJECT_STATUS.md` with Sempro Readiness status.
- Present a concise, friendly Bahasa Indonesia summary: where both files live, how many core vs bonus Q&As were personalized, any `[PERLU_PERKUAT]` / `[BELUM_ADA_BUKTI]` red flags to address before Sempro, and a reassuring tip on practicing with **Mode Mock-Sidang** and **Blind Pitch 60 Detik**.
