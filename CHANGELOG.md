# Changelog: AGY Thesis Starter Kit (STUN Edition)

Semua perubahan nyata dicatat berdasarkan riwayat commit di repository `adamfadhlurahman/agy-skripsi-stun`.

---

## v1.9.0 (2026-12-31) - Quantitative & Qualitative App Bridges (Layer 1 Bundles + Layer 2 MCP Guide)

Menambahkan jembatan verifikasi silang lintas aplikasi kuantitatif dan kualitatif sehingga mahasiswa tidak hanya menerima hasil Python, tetapi juga bisa mengecek langsung di aplikasi pilihannya.

- **Layer 1: Exporter "Verify-Your-Own-App" bawaan (tanpa wajib MCP):**
  - `scripts/export_quant_bundle.py` (MIT): ekspor paket siap buka untuk **Stata** (`data.dta` + `verify_stata.do`), **SPSS** (`data.sav` via opsional `pyreadstat` + `verify_spss.sps`), **EViews** (`data.xlsx` + `verify_eviews.prg`), **R / RStudio / Jamovi / JASP** (`data.csv` + `verify_r.R`), dan **SmartPLS** (`data_smartpls.csv` + `model_spec.md`).
  - `scripts/export_qual_bundle.py` (MIT, 100% stdlib): ekspor standar terbuka **REFI-QDA** (`project.qdpx` + `codebook.qdc`) untuk **NVivo, ATLAS.ti, MAXQDA, dan QualCoder** (serta `coding_matrix.csv` untuk **Dedoose/Excel**) lengkap dengan validasi XML GUID, *offset* karakter `PlainTextSelection`, dan pelaporan kutipan yang tidak cocok.
- **Layer 2: Panduan Live MCP & Deteksi Aplikasi Lokal:**
  - `docs/QUANT_QUAL_APPS.md` memuat daftar repo MCP berlisensi **MIT** yang terverifikasi serta catatan jujur lisensi aplikasi komersial / `LGPL-3.0`.
  - `scripts/setup_check.py` kini mendeteksi aplikasi kuantitatif/kualitatif desktop yang sudah terinstall dan status opsional `pyreadstat`.

---

## v1.8.4 (2026-12-28) - Smart PDF Reader v2.0 (Automated Table QA & Page-Split Detection)

Meningkatkan ketelitian ekstraksi tabel dari PDF dua kolom atau laporan keuangan dengan validasi otomatis sebelum masuk ke tahap penulisan.

- **Upgrade `scripts/read_pdf_smart.py` v2.0 (MIT):**
  - Menghapus impor `pymupdf` yang tidak perlu pada jalur `--tables` sehingga ekstraksi tabel berjalan murni memakai `pdfplumber` (MIT, tanpa dependensi AGPL).
  - Menambahkan `validate_table()` **sebelum** *right-padding* Markdown untuk mendeteksi `ragged_rows`, `merged_cell_suspect` (celah `None` *colspan* di header atau *rowspan* di isi), `high_empty_ratio`, `numeric_drift` (pergeseran teks atau angka ganda yang tergabung seperti `"12.4 58.9"`), `empty_header`, dan `single_col_table`.
  - Menambahkan `detect_page_splits()` (`repeated_header` / `headerless_continuation`), opsi `--stitch-tables` (menggabungkan *split* `repeated_header` berkeyakinan tinggi dengan jangkar `[p. X-Y]`), `--json` pada `--tables`, dan `--strict-tables` (kode keluar `2` bila ada `TABLE_NEEDS_VISUAL_CHECK`).

---

## v1.8.3 (2026-12-26) - All-Device Responsive Sempro Studio v3.6 & Multi-Device Share / Local Wi-Fi QR

Memperbarui `Sempro_Defense_Studio.html` agar nyaman dipakai penuh di HP, tablet, maupun desktop tanpa potongan layout, sekaligus menambahkan opsi berbagi & pindah progres lintas perangkat tanpa konfigurasi rumit.

- **Responsivitas penuh 3-tier & perbaikan UX sentuh (`scripts/build_sempro_studio.py` v3.6):**
  - Mendukung *safe-area insets* (`viewport-fit=cover`, `env(safe-area-inset-*)`), `overflow-x: clip`, `min-width: 0`, `overflow-wrap: anywhere`, dan **zero horizontal overflow** terverifikasi di `360px`, `500px`, `768px`, `1024px`, dan `1280px`.
  - **Reflow 3-state untuk tablet & HP:** grid `Panel Dosen` & `grid-3` kini memakai `3 -> 2 -> 1` kolom; tabel lebar (`Matriks Benang Merah` & `Citation Proof Vault`) otomatis berubah menjadi **kartu berlabel** di layar `<= 720px` (tetap kembali menjadi tabel normal di tablet/desktop/cetak PDF).
  - **Tab `Simulasi Paparan` lebih nyaman di HP/tablet:** kartu kontrol timer & tombol `Sebelumnya / Mulai / Lanjut` otomatis pindah ke atas preview slide dalam tata letak ringkas, dengan target sentuh `>= 44 px` dan auto-scroll dot slide aktif.
  - **Perbaikan Flashcard 3D (`Bank Q&A` & `Kamus Utuh`):** beralih dari `position: absolute` ke **CSS Grid stacking (`grid-area: 1 / 1`)** sehingga kartu otomatis mengikuti tinggi konten tanpa teks terpotong, plus gestur **swipe kiri/kanan** di HP dan `pointer-events` aman.
  - **Aksesibilitas & kontras WCAG AA:** aksen mode terang `#C2410C` (`>= 4.65:1` di semua latar), `var(--accent-ink)` pada tombol aktif mode gelap (`7.30:1`), `font-size: 16px` pada input HP (mencegah *auto-zoom* iOS), `aria-label` lengkap, inline SVG favicon, dan perbaikan event delegation `data-term` pada Kamus Utuh.
- **Berbagi & pindah perangkat super simpel (Modal `Bagikan / HP` + `scripts/share_sempro.py`):**
  - **1-klik Unduh HTML Offline** lengkap dengan centang opsional **"Sertakan progres latihan saat ini"** (menanamkan snapshot `semproSeedState` ke dalam salinan `.html`).
  - **Web Share API (`Kirim Langsung`)** otomatis aktif di browser yang mendukung share file ke WhatsApp/Telegram/AirDrop/Drive.
  - **Export / Import Progres JSON** untuk menyinkronkan penguasaan Q&A, Kamus, Simulasi, dan Tracker Revisi antara laptop dan HP.
  - **Skrip baru `scripts/share_sempro.py` (stdlib-only, zero pip install) + flag `--serve-qr`:** membuat server Wi-Fi lokal read-only (hanya menyajikan 1 file HTML target, rute lain `404`) lengkap dengan **QR Code SVG/ASCII pure-Python** (terverifikasi ISO/IEC 18004) yang otomatis tampil di laman `/__share` maupun di dalam modal `Bagikan / HP`.

---

## v1.8.2 (2026-12-26) - Open-Access-First Auto-Download & Local-PDF Citation Gate

Menutup celah bug pencarian jurnal yang sebelumnya membiarkan agen mengambil paper berbayar/abstract-only tanpa PDF lokal.

- **Upgrade `scripts/search_papers.py` v2.0 (MIT, stdlib-only):**
  - Default kini mengaktifkan **`--oa-only`** dan **`--download`** otomatis ke `01. Literature/` (override eksplisit: `--include-paywalled` / `--no-download`).
  - **5-layer legal OA waterfall:** seluruh `locations[]` OpenAlex, transformasi URL repositori legal (`arXiv`, `Europe PMC`/`PMC`, `bioRxiv`/`medRxiv`, `HAL`, `OJS` view->download), Semantic Scholar Graph API (`openAccessPdf`), Unpaywall opsional (`--unpaywall-email` / `UNPAYWALL_EMAIL`), dan deteksi `<meta name="citation_pdf_url">` pada laman OJS/DSpace/ePrints.
  - Memperbaiki *crash* `NoneType.lower()` saat `oa_url: null` dan menambahkan pengayaan OA OpenAlex/CrossRef pada `--doi`.
  - Validasi biner ketat (`%PDF-` magic header, `>= 10 KB`, penulisan atomik, menolak halaman HTML/paywall) + deduplikasi cache (`LOCAL_CACHED`).
  - Menulis `01. Literature/_download_manifest.json` dan membatasi ekspor `zotero_map.json`/`.ris`/`.bib` **hanya untuk PDF lokal terverifikasi** secara default (`--export-unverified` untuk override).
- **Local-First Paper Gate (`AGENTS.md`, `.agents/rules/thesis-guard.md`, `docs/ECOSYSTEM_SETUP.md`):** wajib membaca PDF dari disk lokal via `read_pdf_smart.py`; **tidak ada PDF lokal = tidak disitasi** kecuali diunggah mahasiswa atau disetujui secara eksplisit dengan label `[ABSTRACT_ONLY]`. Paper `PAYWALLED` / `FAILED_OA_UNAVAILABLE` wajib dilaporkan **sebelum** menulis.

---

## v1.8.1 (2026-12-24) - Reliable & Accurate Offline Lecturer Portraits

Memperbaiki masalah foto dosen yang tidak muncul pada sebagian pengguna `Sempro_Defense_Studio.html` akibat tautan eksternal (`photo_url`) yang diblokir *firewall*/offline atau token `?itok=` Drupal yang berubah, tanpa mengorbankan akurasi identitas dosen.

- **Skrip baru `scripts/fetch_dosen_photos.py` (verifikasi identitas + embed offline):**
  - Menerima `photo_path` lokal, `photo_source_url` terverifikasi, atau `profile_page_url` resmi kampus (tidak pernah menebak nama file foto atau memakai gambar AI).
  - Menanggalkan gelar akademik Indonesia/internasional, memverifikasi nama inti dosen benar-benar ada di laman sumber (*accuracy guard*), serta memilih `<img>` terdekat tepat di atas/dalam kartu nama dosen (mendukung laman profil individu maupun daftar dosen prodi).
  - Memvalidasi format gambar asli (menolak HTML/SVG error, logo, banner rasio melebar, dan gambar `< 120 px`), memiliki fallback `curl` bila `urllib` terkena blokir `403`, lalu memperkecil proporsional ke JPEG `max 320 px` (`~15–20 KB`) sebagai **`photo_data_uri` base64**.
- **Auto-embed & diagnostik di `scripts/build_sempro_studio.py`:** otomatis memanggil `fetch_dosen_photos.embed_profile_photos()` bila `photo_data_uri` masih kosong (opsi `--skip-photo-fetch` tersedia), serta menampilkan ringkasan eksplisit `embedded_photos=N/M` dan `[WARN]` bila masih ada dosen tanpa foto ter-embed.
- **Pembaruan skema & panduan (`dosen_pembahas_profile.example.json`, `sempro-defense-prep/SKILL.md`):** menambahkan field `profile_page_url`, `photo_source_url`, dan `photo_path`, serta mewajibkan alur embed offline base64 (dengan fallback monogram bersih jika tidak tersedia foto resmi publik).

---

## v1.8.0 (2026-12-24) - Kamus Utuh Pra-Sempro, Verified PDF Citations & 100% Native Editable Slides

Menyempurnakan pengalaman persiapan Sempro agar setiap istilah teknis mudah dipahami, setiap kutipan terverifikasi langsung ke halaman PDF asli (nol kutipan potongan/metadata), dan seluruh slide presentasi tetap 100% *native editable*.

- **Verifikator sitasi kamus anti-halu baru (`scripts/verify_glossary_sources.py`):**
  - Memetakan halaman cetak dan subbab **Daftar Isi resmi** dari PDF proposal (otomatis melewati `Sistematika Penulisan Skripsi` / `Daftar Isi` / `Daftar Pustaka`).
  - Memindai PDF lokal di `01. Literature/` sambil menyaring file *Correction/Erratum* pendek agar selalu mengutamakan paper penuh.
  - Menolak otomatis potongan metadata/sampah (email, kode `JEL`, `DOI`, katalog perpustakaan, daftar isi, URL, em-dash, potongan tengah kata) dan mewajibkan kecocokan token **`>= 80%`** langsung pada halaman PDF yang diklaim.
  - Membedakan jujur **`PDF_VERIFIED`** (kutipan kalimat utuh), **`PDF_SUMMARY`** (ringkasan untuk PDF pindai OCR lama / tabel angka), dan **`DAFTAR_PUSTAKA_ONLY`**.
- **Upgrade `Sempro_Defense_Studio.html` ke v3.5 (`scripts/build_sempro_studio.py`):**
  - **Kamus Utuh Pra-Sempro** menggantikan kartu mini 30 detik: pencarian instan, filter kategori & *"Belum Dipahami Saja"*, **`Mode Baca Utuh`** (default) + **`Mode Flashcard 3D`**, cara ucap, analogi, contoh di proposal, alasan penting saat sidang, pelacakan progres `localStorage`, serta kotak **`Asal Sumber Terverifikasi (Cek PDF)`** kontras mode terang/gelap (tetap *backward-compatible* dengan format lama).
  - Opsi **`--slides-dir`** untuk menanamkan preview slide `WebP/PNG` langsung di tab **Simulasi Paparan** (fallback mulus ke proyektor gelap jika tidak diisi).
  - Opsi kartu **`meta.schedule`** di tab **Ringkasan** (jadwal resmi, ruang, akses Zoom, dan tata tertib).
- **Aturan 100% Native Editable & Guardrail PPTX (`canva-craft-playbook.md`, `verify_pptx.py`, `sempro-defense-prep/SKILL.md`):**
  - Melarang tabel teks/matriks raster PNG datar di Canva/PPTX; wajib membangun elemen teks & shape *native editable* (`>= 10.5 pt`, `13.5–15 pt` ideal di `Lampiran`), dan mencatat aturan `1 px = 0.75 pt` serta kewajiban *commit* setelah `add_page` sebelum `read-design`.
  - Memperluas deteksi string internal di `verify_pptx.py` (`Sempro_Defense_Studio`, `Citation Vault`, `Literature Matrix`, `segera dilengkapi`, `Revisi: seragamkan`) serta saran diksi formal (`bila` -> `apabila`/`jika`).
  - Mendukung fleksibilitas durasi paparan **`5'`, `10'`, `15'`, dan `20'`** (termasuk checklist `5 menit` + `Lampiran` diskusi `40 menit`).

---

## v1.7.0 (2026-12-20) - Examiner-Ready Slides, 20-Min Default & Animated Sempro Studio v2

Pembaruan besar untuk kenyamanan belajar mahasiswa dan profesionalisme slide di depan dosen penguji (lintas **Default STAN**, **Template Sendiri**, dan **Canva**).

- **Standar slide siap tampil di depan penguji (`thesis-pptx-builder`, `slide-blueprints.md`, `canva-craft-playbook.md`, `verify_pptx.py`):**
  - Default durasi paparan Sempro diubah menjadi **`20 menit`** (waktu per slide hanya di Speaker Notes & Studio HTML, **tidak pernah ditampilkan di footer slide**).
  - Melarang metadata internal/AI/audit tampil di slide (seperti `88/100`, `0 pronoun`, `0 em-dash`, `Basis Proposal v6`, atau pill meta di bawah ilustrasi cover); catatan tersebut dipindahkan ke panel internal di Studio HTML.
  - Wajib menyertakan **Daftar Pustaka lengkap** (2–3 slide 2 kolom APA Edisi 7) sebelum penutup.
  - Seluruh slide tambahan wajib dinamai **`Lampiran 1..N`** sejak awal (tanpa kata `"Backup"`).
  - Validator `verify_pptx.py` kini juga memberi peringatan otomatis untuk timer footer dan jargon audit/meta internal.
- **Desain ulang total `Sempro_Defense_Studio.html` v2.0 (`build_sempro_studio.py`):**
  - Tema editorial hangat krem-espresso & aksen oranye menyala (terinspirasi estetika *backedbyample.com*), lengkap dengan ambient orbs, scroll reveals, count-up angka, SVG progress rings, sliding tab indicator, **Flashcard 3D**, akordeon *Penjelasan Mendalam*, mode gelap/terang hangat, `prefers-reduced-motion`, dan `@media print` PDF (tetap **100% offline tanpa CDN**).
  - **Tab baru `Simulasi Paparan (20')`:** tersinkron langsung dengan `deck_slides` milik mahasiswa (preview slide gelap ala proyektor, toggle skrip *Mode Hafal*, timer SVG per slide + global `20:00`, indikator tempo, navigasi `←/→` & `Spasi`, dan strip lompat slide).
  - **Tab `Panel Dosen` dengan dukungan foto resmi:** mendukung `photo_data_uri` / `photo_url` (dengan fallback monogram elegan) pada profil lokal privat.
- **Bank Q&A jauh lebih dalam (`sempro_pattern_bank.json` v1.1.0 & `SKILL.md`):**
  - Seluruh **72 pola inti + 18 pola bonus (`90/90`)** kini dilengkapi **`model_answer` lengkap** DAN **`followup_answer` lengkap** (tidak ada pertanyaan atau follow-up tanpa jawaban!).
  - Target personalisasi inti di `sempro-defense-prep` dinaikkan menjadi **minimal `50` pertanyaan inti** dengan field `answer_deep` + `followup_answer`.

---

## v1.6.2 (2026-12-19) - Cross-Track Editorial Craft Parity (STAN Default & Custom Template)

Menyamakan standar selera desain `v1.6.1` ke seluruh jalur pembuatan slide (**Default PKN STAN** & **Adaptasi Template Sendiri `.pptx`**), tidak hanya Canva.

- **Audit otomatis baru di `scripts/verify_pptx.py`:**
  - **`ERROR`** jika ditemukan tabel/strip palsu berbasis karakter `|` di textbox (`>= 2` pipe); wajib pakai `add_styled_table()` atau strip KPI native.
  - **`WARN`** untuk blok isi/kartu yang **100% bold rata** (`>= 80` karakter tanpa pembeda judul bold vs isi reguler).
  - **`WARN`** untuk notasi ASCII mentah (`CO2`, `CO2e`, `<=`, `>=`, `!=`); wajib subscript/superscript XML (`CO~2~e`) atau simbol Unicode (`≤`, `≥`, `≠`).
- **Peningkatan `scripts/pptx_kit.py`:**
  - `add_styled_table()` kini mendukung `highlight_rows` & `highlight_color` untuk menyorot baris pivot/baseline secara halus pada tabel zebra bergaris horizontal.
  - `add_picture_fit()` kini mendukung `snap_bg_hex` & `snap_tolerance` (terhubung ke `snap_canvas_bg.py`) agar ilustrasi menyatu mulus tanpa bingkai samar di kanvas putih **maupun berwarna/tinted** milik template custom.
- **Panduan lintas track (`thesis-pptx-builder/SKILL.md` & `custom-design-adaptation.md`):** mewajibkan *Art-Director Critic Pass* pada setiap PNG hasil render `render_pptx_qa.py` sebelum deck diserahkan ke mahasiswa.

---

## v1.6.1 (2026-12-19) - Canva First-Try Craft & 2-Click Connect

Pembaruan kualitas desain dan kemudahan koneksi Canva agar hasil percobaan pertama langsung rapi (tetap mengikuti warna/tema template pilihan mahasiswa).

- **Playbook kualitas Canva lintas template (`.agents/skills/canva-thesis-studio/references/canva-craft-playbook.md`):**
  - Wajib memisahkan elemen **judul/kicker bold** dan **deskripsi/bullet reguler** (karena `format_text` Canva MCP memformat seluruh elemen teks sekaligus) sehingga hierarki langsung terbaca.
  - Melarang tabel palsu berbasis karakter `|`; wajib menyusun kolom sejajar native, zebra striping, highlight baris kunci, dan pemisah vertikal tipis untuk strip KPI.
  - Wajib memakai simbol matematika Unicode nyata (`CO₂e`, `R²`, `×`, `−`, `≤`, `≥`, `Σ`, `α`, `τ`, `φ`) dan menjaga grafik `300 DPI` bebas tabrakan label/legend.
  - Menambahkan **Art-Director Critic Gate**: wajib memeriksa thumbnail tiap slide yang diubah dan memperbaiki semua cacat *sebelum* meminta konfirmasi *commit*.
  - Mencatat jujur keterbatasan `font_family` di MCP serta cara unggah PNG paling stabil (`curl.exe --data-binary` untuk `create-upload-url`).
- **Script baru `scripts/snap_canvas_bg.py` (Pillow, tanpa dependency tambahan):** melakukan *border-seeded flood fill* untuk menyamakan latar luar ilustrasi dengan kode hex kanvas slide (atau transparan) agar tidak muncul kotak/bingkai samar, sekaligus menjaga detail terang di dalam ilustrasi tetap utuh.
- **Perbaikan `scripts/pptx_kit.py`:** menambahkan `plt.rcParams["text.parse_math"] = False` di `configure_matplotlib_theme()` agar simbol mata uang seperti `US$18–32` tidak salah diparsing sebagai mode matematika Matplotlib.
- **Koneksi Canva 2 klik lebih ramah pemula (`SKILL.md`, `docs/ECOSYSTEM_SETUP.md`, `docs/BEGINNER_GUIDE.md`, `setup_check.py`):** memprioritaskan kartu plugin resmi Canva (`<plugin-card catalog-id="canva">`) langsung di chat Antigravity (tanpa terminal/API key), membedakan jelas login Canva MCP vs `@canva/cli` opsional, serta merapikan penomoran daftar MCP di `ECOSYSTEM_SETUP.md`.

---

## v1.6.0 (2026-12-19) - Sempro-Ready Update

Pembaruan besar untuk persiapan Seminar Proposal (`Phase 5C`) dan peningkatan struktur PPT Sempro (`Phase 5B`) lintas seluruh metode penelitian.

- **Skill baru `sempro-defense-prep` (`20` skill lokal siap pakai):** mendeteksi otomatis metode riset kamu (`quantitative_causal`, `quantitative_descriptive`/survei/SEM, `qualitative`, `mixed_methods`, `descriptive_simulation`, dan `descriptive_design`) sehingga pertanyaan latihan selalu relevan dengan topik skripsi.
- **Bank pola 90 pertanyaan Sempro teranonimisasi:** `72` pola inti (`23 hijau`, `30 kuning`, `19 merah`) berdasarkan 6 arketipe penguji hasil riset anonim + `18` pola bonus opsional (`biru`) untuk *Current Issue* dan konsep dasar prodi yang dipisah ke tab tersendiri. Zero nama dosen asli di repository publik.
- **Studio latihan offline `Sempro_Defense_Studio.html` (`build_sempro_studio.py`):** tampilan deterministik anti-AI-slop (tanpa CDN, terang/gelap, responsif HP, keyboard accessible, dan tombol Cetak/Simpan PDF `@media print`) berisi *Blind Pitch 60 Detik*, timer paparan 10 menit, *Matriks Benang Merah*, *Mode Mock-Sidang*, *Citation Proof Vault*, *Kamus 30 Detik*, dan *Tracker Revisi* (`Export JSON / Markdown` ke Phase 6).
- **Profil *Dosen Pembahas* lokal & privat:** bila nama penguji sudah diumumkan, agent meriset latar belakang akademik publiknya dan menggabungkannya dengan catatan lokal di `03. Drafts/dosen_pembahas_profile.json` (otomatis diabaikan `.gitignore`).
- **Audit kesiapan pra-Sempro (`audit_sempro_readiness.py`):** mengecek 12 indikator kesiapan `Bab I-III`, pasangan `RM <-> Tujuan`, *Scope Out*, mitigasi Path B, sumber grafik, ketersediaan PDF bukti kutipan, bahasa `PER-9`, dan placeholder.
- **Upgrade Blueprint PPT Sempro (`Phase 5B`):** menjadi `12` slide inti target 10 menit + `5` slide backup `B1-B5` (berlaku fleksibel untuk **semua 3 mode**: Default PKN STAN, Template Sendiri, maupun Edit Langsung di Canva).
- **Update aman (`update_kit.py`):** otomatis menambahkan checklist `Phase 5C` ke `PROJECT_STATUS.md` tanpa menimpa draf mahasiswa.

---

## v1.5.0 (2026-12-14) - Anti-Overwrite Guard & Formulir Konsultasi

- **SHA-256 anti-overwrite guard (`output_guard.py`):** memblokir penimpaan otomatis file `.docx`/`.pptx` yang sudah diedit manual oleh mahasiswa hingga ada konfirmasi eksplisit.
- **Pembuat Formulir Konsultasi Proposal (`build_consultation_docx.py`):** mencetak `Formulir_Konsultasi_Proposal.docx` (dan opsi *Routing Slip* `PER-9`) dari catatan bimbingan dalam format narasi paragraf rapi.
- **Panduan upgrade 1 langkah:** dokumentasi jelas di README untuk migrasi dari versi awal maupun versi Canva ke rilis terbaru.

---

## v1.4.0 (2026-12-09) - Kualitas Akademik Grafik, Tabel & Daftar Pustaka

- Penyeragaman grafik bergaya publikasi (`Times New Roman`), alur tabel alami lintas halaman (`tblHeader` + `cantSplit`), dan penguncian format `DAFTAR PUSTAKA` (`justify`, hanging indent `1,27 cm`) agar aman setelah *Zotero Refresh*.

---

## v1.3.0 (2026-12-07) - PPTX Editable 3 Mode, Canva & Auto-Updater

- **Builder PPTX native editable (`thesis-pptx-builder`):** mendukung Default PKN STAN Editorial Navy-Gold dan adaptasi ketat template `.pptx`/PDF/screenshot milik user (`inspect_pptx_design.py`, `verify_pptx.py`, `render_pptx_qa.py`).
- **Integrasi Canva (`canva-thesis-studio`, Apache-2.0):** mengedit deck langsung dari link Canva via Official Canva MCP / `@canva/cli` atau ekspor ke `.pptx`.
- **Auto-updater aman (`update_kit.py`):** backup otomatis + penggabungan non-destruktif konfigurasi dan progres.

---

## v1.2.0 (2026-11-26) - Revisi Formatting PER-9 & Notion Desk Widget

- Perbaikan tata letak Word `PER-9`: kesejajaran nama Ketua Prodi, penghapusan bocoran `#` pada judul bab, perataan *justified* subbab panjang, daftar tabel/gambar/lampiran non-bold, indentasi `TOC 3`, serta penguncian metadata core Word ke identitas mahasiswa (bukan Python/AI).
- Penambahan properti `Section`, traversal halaman *Backend Data Vault*, dan widget HTML *The Researcher Desk* untuk template Notion ungu.

---

## v1.1.0 (2026-11-25) - Multi-Agent, Hybrid Zotero/Mendeley & Zero-MCP Search

- Penambahan **6 pintu masuk adaptif** (dari minus ide sampai draf lengkap).
- Pembuat pencarian jurnal bawaan tanpa MCP (`search_papers.py` untuk OpenAlex/CrossRef + unduh PDF Open Access).
- Dukungan **Zotero Desktop** sekaligus **Mendeley** (`.bib`, `.ris`, dan SQLite lokal).
- Integrasi opsional dashboard **Notion ungu (5 database)** dan **Obsidian Vault**.
- Dukungan lintas agent: Antigravity (AGY), Claude Code, OpenAI Codex, Cursor, Gemini CLI, dan ChatGPT Web sandbox.

---

## v1.0.0 (2026-11-24) - Rilis Perdana

- Rilis awal AGY Thesis Starter Kit (STUN Edition) dengan pipeline Fase 0-7, kalibrasi gaya penulis (`humanizer-indonesia`), audit `PER-9/PKN/2020` & `PER-4/PKN/2020`, serta builder Word `.docx` otomatis.
