# Slide-by-Slide Blueprints (`Proposal / Sempro-Ready` & `Final Defense`)

Adapt section labels, visual diagrams, and analytical terms cleanly to the student's detected research method (`quantitative_causal`, `quantitative_descriptive`, `qualitative`, `mixed_methods`, `descriptive_simulation`, `descriptive_design`) and locked `PER-9/PKN/2020` archetype in `thesis_config.json`.

---

## Track 1 · Paparan Seminar Proposal Ultimate (`Phase 5B` -> `06. Output PPTX/Proposal_Presentation.pptx`)

Target length: **12 Main Slides (10-minute default pace; zero bloat!) + 5 Hidden/Backup Q&A Slides (`Backup B1-B5`)**.
*(Design Rule: Every main slide carries 1 clear takeaway headline, concise visual/scannable elements rather than text walls, exact `Sumber:` strip, and spoken Indonesian Speaker Notes with suggested timing.)*

### 12 Main Slides (Total Target: `10:00`)

1. **Slide 1 - Cover Split Editorial (`0:30`):** Institution & study program header, `"SEMINAR PROPOSAL SKRIPSI"` badge, concise 3-4 line title (`>= 24 pt`), thin left-ruled metadata (`Nama/NPM`, `Pembimbing`, `Arketipe/Metode`, `Target Waktu 10 Menit`), right hero visual. Speaker notes start with a crisp 1-sentence elevator hook.
2. **Slide 2 - Fenomena Inti & Urgensi Masalah (`1:00`):** Jump straight to the core problem (never waste 4-5 slides on generic background warm-up!). One bold problem statement + fiscal/governance/accountability stakes + key regulation anchor.
3. **Slide 3 - Bukti Data Empiris Awal + *Provenance Strip* (`1:00`):** `300 DPI` chart synced to `ThemeTokens` + 3-4 KPI highlights. **Mandatory bottom strip:** *Nama indikator, satuan, periode, sumber resmi, cara pengolahan, dan interpretasi 1 baris* (directly answers *"itu data apa, ngambilnya gimana, diartikan apa?"*).
4. **Slide 4 - Peta Riset Terdahulu & *Research Gap* (`1:00`):** Compact comparison table of **4-6 nearest prior studies** (`Penulis/Tahun | Metode & Sampel | Temuan Kunci | Celah/Pembeda`) + dark contrast callout stating the novelty gently (*"Sepengetahuan penulis..."*).
5. **Slide 5 - Rumusan Masalah, Tujuan & Batasan Tegas (`1:00`):** Left numbered `RM1..RMk` paired 1-to-1 with Objectives (`Tujuan`). Right crisp box: **"Yang Dicakup" vs "Yang TIDAK Dicakup"** (*Scope Boundary* prevents examiners from demanding out-of-scope additions).
6. **Slide 6 - Landasan Teori & Regulasi Kunci (`1:00`):** Core grand theory + latest statutes/standards (`UU/PP/PMK/SAP/PSAK` + cut-off year). Every theory box MUST include a 1-phrase **"Relevansi Langsung"** line tying it to the topic (prevents *"teori terlalu jauh"* criticism).
7. **Slide 7 - Kerangka Pemikiran (Native Editable Vector Diagram) (`0:45`):** Layered flowchart (`add_rect` + `add_circle_num` + arrows) tracing `Fenomena/Regulasi -> Teori -> Mekanisme/Variabel -> Analisis -> Output & Implikasi`. Add Hypotheses (`H1..Hk`) or Propositions directly if applicable.
8. **Slide 8 - Matriks Benang Merah (*Golden Thread*) (`0:45`):** **The anti-blank-out slide.** Single clean horizontal-rule matrix mapping each `RM`:
   `RM | Teori / Regulasi | Variabel / Kriteria | Sumber Data | Alat Analisis | Ekspektasi Output`
9. **Slide 9 - Desain Metode & *"Kenapa BUKAN Alternatif?"* (`1:15`):** Step-by-step analytical pipeline (`Tahap 1 -> N`) + compact side card comparing **Chosen Method vs 1-2 Likely Alternative Methods** (archetype-adaptive!):
   - *Quantitative Causal:* e.g., FE/OLS vs DiD/IV/GMM, identification logic & endogeneity mitigation.
   - *Quantitative Descriptive / SEM:* Survey/PLS-SEM/CB-SEM vs regression, validity/reliability (`AVE/CR/CMB`) plan.
   - *Qualitative:* Case study/interview coding (`NVivo`/thematic) vs survey, triangulation & saturation criteria.
   - *Mixed Methods:* Integration point (*joint display* / sequential link) vs single-method designs.
   - *Descriptive Simulation:* Static vs dynamic scoring, counterfactual baseline, parameter provenance & sensitivity range.
   - *Descriptive Design / IS:* `As-is` vs `To-be` workflow, evaluation framework (`PIECES/TAM/COSO/COBIT`), UAT/black-box validation.
10. **Slide 10 - Data, Sampel/Informan & Mitigasi Risiko (`PER-9` Art. 2.4) (`1:00`):** Sample selection funnel (`N awal -> eksklusi -> N akhir`) OR informant matrix (`regulator / pelaksana / terdampak`), data quality note (e.g., *realisasi vs pagu*, *missing vs zero*), plus **Path A (utama)** vs **Path B (rencana cadangan)**.
11. **Slide 11 - Linimasa, Keterbatasan Awal & Kontribusi Konkret (`0:30`):** Compact `300 DPI` Gantt timeline (with data-access buffer) + 2-3 honest early limitations + specific non-normative benefit naming exact user unit (`DJP/DJBC/DJPb/DJPK/Pemda/auditor`).
12. **Slide 12 - Penutup & Navigasi Cepat Q&A (`0:15`):** 3 crisp readiness takeaways + discreet footer index pointing to `Backup B1-B5` so the student can jump to any proof slide during Q&A in 1 click.

### 5 Backup Q&A Slides (Appendix - Open Only When Probed!)

- **`Backup B1` - *Citation Proof Vault*:** 5-8 highest-risk claims mapped to exact `Author (Year, hlm. X)` and local PDF filename in `01. Literature/`.
- **`Backup B2` - Model Matematis / Protokol Validasi & *Robustness*:** Full equations (`XML` subscript/superscript), diagnostic checklist (`Chow/Hausman/LM/VIF/SE` or triangulation/UAT rubric), and sensitivity tests.
- **`Backup B3` - Tabel Lengkap Operasionalisasi Variabel / Matriks Informan / Kriteria Sampel.**
- **`Backup B4` - Matriks Rinci Penelitian Terdahulu** (extended comparison beyond Slide 4's top 4-6 studies).
- **`Backup B5` - *Cheat Sheet* Definisi Sederhana & Pasal Regulasi Kunci** (ready if an examiner asks *"istilah X sederhananya apa?"* or *"dasar hukumnya pasal berapa?"*).

---

## Track 2 · Paparan Sidang Skripsi Akhir (`Phase 7B` -> `06. Output PPTX/Defense_Presentation.pptx`)

Target length: **12-16 Main Slides + 3-4 Backup Appendix Slides (`Lampiran B1-B4`)**.

1. **Slide 1 - Cover Sidang Akhir:** `"PAPARAN SIDANG SKRIPSI"` badge, complete approved title, student & advisor/examiner metadata, hero visual.
2. **Slide 2 - Urgensi, *Research Gap* & Rumusan Masalah (`RM1..RMk`):** Concise hook connecting APBN/institutional problem, literature gap, and exact RQs.
3. **Slide 3 - Landasan Teori & Kerangka Pemikiran:** Synthesized vector framework linking theory to empirical testing.
4. **Slide 4 - Metodologi, Data Final & Sampel/Objek Teraktualisasi:** Final realized dataset, period, cleaning/filtering funnel (`N awal -> N final`), and estimation/evaluation protocol.
5. **Slide 5 - Hasil 1 · Statistik Deskriptif / Profil Empiris (`300 DPI Chart` + KPI Stack):** Key empirical baseline facts directly from `02. Data & Analysis/results_summary.json` and Chapter IV.
6. **Slide 6 - Hasil 2 · Temuan Utama Menjawab `RM1` (`Table + Callout`):** Main estimation / simulation / field / system test results with clear numeric precision and significance/status indicators.
7. **Slide 7 - Hasil 3 · Temuan Lanjutan Menjawab `RM2..RMk` (`300 DPI Chart`):** Second visual breakdown (heterogeneity, counterfactual comparison, component decomposition, or user testing score).
8. **Slide 8 - Uji Ketahanan / *Robustness* & Validasi Model:** Summary table of sensitivity/placebo/alternative specification checks + verdict badges (`Kokoh / Konsisten`).
9. **Slide 9 - Pembahasan & Dialog dengan Literatur Terdahulu:** Left card comparing findings vs prior domestic/international studies (`Selaras vs Kontras`), right dark insight card explaining *economic/institutional mechanism why*.
10. **Slide 10 - Implikasi Kebijakan / Akuntansi Sektor Publik:** Actionable, measurable recommendations anchored strictly to Chapter IV-V findings (targeted institution, specific instrument, expected fiscal/governance gain).
11. **Slide 11 - Simpulan (`1-to-1` dengan Rumusan Masalah) & Keterbatasan:** Clean side-by-side layout tying every `RM` to a verified conclusion on the left and candid methodological limitations + future research avenues on the right.
12. **Slide 12 - Closing Editorial Split:** `"TERIMA KASIH & SIAP DISKUSI"`, 3 headline contribution takeaways, right architectural/concept visual.
13. **Lampiran B1-B4 (`Backup Q&A Slides`):** Full regression/model output table, variable diagnostics/assumptions (`VIF`, `Hausman`, `BP-LM`, `parallel trends`, or audit log), *Citation Proof Vault*, and anticipated examiner Q&A matrix.
