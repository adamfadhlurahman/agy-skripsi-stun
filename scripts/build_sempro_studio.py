"""Build self-contained offline interactive Sempro_Defense_Studio.html.

Combines:
- Personalized Sempro defense pack JSON (03. Drafts/sempro_defense_pack.json)
- Anonymized 90-pattern universal bank (sempro_pattern_bank.json)
- Optional local/private Dosen Pembahas profile (03. Drafts/dosen_pembahas_profile.json)
- Optional pre-Sempro audit report (03. Drafts/sempro_audit_report.json)

Zero external CDN dependencies, full keyboard accessibility, light/dark toggle,
real localStorage progress & revision tracker with JSON/Markdown export,
Mock-Sidang mode, 10-minute presentation timer, and @media print PDF layout.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys


def load_json_optional(path_str: str) -> dict | None:
    if not path_str:
        return None
    p = pathlib.Path(path_str)
    if not p.exists():
        return None
    return json.loads(p.read_text(encoding="utf-8"))


def safe_embed_json(obj: object) -> str:
    # Escape '<' as valid JSON unicode escape to block </script> and <!-- breakouts
    raw = json.dumps(obj, ensure_ascii=False)
    return (
        raw.replace("<", "\\u003c")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="id" data-theme="light">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Sempro Defense Studio</title>
<style>
  :root {
    --bg: #F6F7F9;
    --surface: #FFFFFF;
    --surface-2: #EEF1F5;
    --ink: #0F172A;
    --ink-muted: #475569;
    --border: #D8DFE8;
    --navy: #0B2545;
    --navy-ink: #FFFFFF;
    --brass: #745814;
    --brass-soft: #F7F1DF;
    --green-bg: #E8F5EE;
    --green-fg: #14532D;
    --green-bd: #B6DEC6;
    --amber-bg: #FEF6E0;
    --amber-fg: #7C4A03;
    --amber-bd: #ECD18A;
    --red-bg: #FCEAEA;
    --red-fg: #8B1A1A;
    --red-bd: #EAB8B8;
    --blue-bg: #E9F0FB;
    --blue-fg: #1E3A8A;
    --blue-bd: #BCD0F5;
    --radius: 8px;
    --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
    --font-serif: Georgia, "Times New Roman", serif;
    --font-mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  }
  [data-theme="dark"] {
    --bg: #0B111B;
    --surface: #121B2A;
    --surface-2: #1A2639;
    --ink: #E8EDF5;
    --ink-muted: #9AA8BC;
    --border: #28364C;
    --navy: #E5C158;
    --navy-ink: #0B111B;
    --brass: #E5C158;
    --brass-soft: #241F11;
    --green-bg: #102B1D;
    --green-fg: #86EFAC;
    --green-bd: #1E5438;
    --amber-bg: #2E220A;
    --amber-fg: #FCD34D;
    --amber-bd: #6B4D12;
    --red-bg: #311414;
    --red-fg: #FCA5A5;
    --red-bd: #702A2A;
    --blue-bg: #132341;
    --blue-fg: #93C5FD;
    --blue-bd: #254378;
  }

  * { box-sizing: border-box; }
  html, body {
    margin: 0;
    padding: 0;
    background: var(--bg);
    color: var(--ink);
    font-family: var(--font-sans);
    font-size: 15px;
    line-height: 1.55;
    -webkit-font-smoothing: antialiased;
  }
  button, input, select, textarea {
    font: inherit;
    color: inherit;
  }
  button, summary, select, input[type="button"], input[type="submit"], [role="tab"] {
    cursor: pointer;
  }
  button:disabled, select:disabled, input:disabled {
    cursor: not-allowed;
    opacity: 0.6;
  }
  button:focus-visible, input:focus-visible, select:focus-visible, textarea:focus-visible, summary:focus-visible {
    outline: 2px solid var(--brass);
    outline-offset: 2px;
  }
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
      transition: none !important;
      animation: none !important;
      scroll-behavior: auto !important;
    }
  }

  .wrap {
    max-width: 1120px;
    margin: 0 auto;
    padding: 0 20px 64px;
  }

  /* Header */
  header.topbar {
    background: var(--surface);
    border-bottom: 1px solid var(--border);
    position: sticky;
    top: 0;
    z-index: 30;
  }
  .topbar-inner {
    max-width: 1120px;
    margin: 0 auto;
    padding: 14px 20px 0;
  }
  .brand-row {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 16px;
    flex-wrap: wrap;
    padding-bottom: 12px;
  }
  .brand-title {
    margin: 0;
    font-family: var(--font-serif);
    font-size: clamp(1.15rem, 2.2vw, 1.45rem);
    font-weight: 700;
    letter-spacing: -0.01em;
    line-height: 1.25;
  }
  .brand-meta {
    margin: 4px 0 0;
    color: var(--ink-muted);
    font-size: 0.86rem;
  }
  .top-actions {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-shrink: 0;
  }

  .btn {
    border: 1px solid var(--border);
    background: var(--surface);
    color: var(--ink);
    padding: 7px 12px;
    border-radius: 6px;
    font-size: 0.86rem;
    font-weight: 600;
    cursor: pointer;
    min-height: 36px;
    transition: background 0.15s ease, border-color 0.15s ease;
  }
  .btn:hover { background: var(--surface-2); }
  .btn-primary {
    background: var(--navy);
    color: var(--navy-ink);
    border-color: var(--navy);
  }
  .btn-primary:hover { opacity: 0.92; background: var(--navy); }
  .btn-sm { padding: 4px 10px; min-height: 30px; font-size: 0.8rem; }
  .btn-active {
    background: var(--brass-soft);
    border-color: var(--brass);
    color: var(--brass);
  }

  /* Tabs */
  nav.tabs {
    display: flex;
    gap: 4px;
    overflow-x: auto;
    scrollbar-width: thin;
    padding-bottom: 0;
  }
  .tab-btn {
    border: 0;
    border-bottom: 2px solid transparent;
    background: transparent;
    color: var(--ink-muted);
    padding: 10px 14px;
    font-size: 0.88rem;
    font-weight: 600;
    cursor: pointer;
    white-space: nowrap;
    min-height: 40px;
  }
  .tab-btn:hover { color: var(--ink); }
  .tab-btn[aria-selected="true"] {
    color: var(--ink);
    border-bottom-color: var(--brass);
  }
  .tab-count {
    font-family: var(--font-mono);
    font-size: 0.75rem;
    color: var(--ink-muted);
    margin-left: 5px;
  }

  /* Sections */
  main { padding-top: 24px; }
  .tab-panel { display: none; }
  .tab-panel.active { display: block; }
  .section-head {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 16px;
    flex-wrap: wrap;
    margin: 28px 0 12px;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--border);
  }
  .section-head:first-child { margin-top: 0; }
  .section-head h2 {
    margin: 0;
    font-size: 1.05rem;
    font-weight: 700;
    letter-spacing: -0.01em;
  }
  .section-note {
    margin: 0;
    color: var(--ink-muted);
    font-size: 0.85rem;
  }

  /* Overview Grid */
  .overview-split {
    display: grid;
    grid-template-columns: minmax(0, 1.55fr) minmax(260px, 1fr);
    gap: 20px;
    align-items: start;
  }
  .panel {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 18px 20px;
  }
  .panel-quiet {
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 16px 18px;
  }
  .pitch-text {
    font-family: var(--font-serif);
    font-size: 1.02rem;
    line-height: 1.65;
    margin: 8px 0 0;
  }

  /* Timer */
  .timer-display {
    font-family: var(--font-mono);
    font-size: 2.35rem;
    font-weight: 700;
    letter-spacing: 0.02em;
    margin: 6px 0 10px;
    color: var(--ink);
  }
  .timer-bar {
    width: 100%;
    height: 6px;
    background: var(--surface-2);
    border-radius: 99px;
    overflow: hidden;
    margin-bottom: 12px;
  }
  .timer-fill {
    height: 100%;
    width: 0%;
    background: var(--navy);
    transition: width 0.25s linear;
  }
  .timer-fill.warn { background: #B45309; }
  .timer-fill.over { background: #991B1B; }
  .timer-controls { display: flex; gap: 8px; flex-wrap: wrap; }

  /* Scope Split */
  .scope-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 16px;
    margin-top: 16px;
  }
  .scope-list { margin: 8px 0 0; padding-left: 18px; }
  .scope-list li { margin-bottom: 6px; font-size: 0.92rem; }

  /* Tables */
  .table-wrap {
    overflow-x: auto;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
  }
  table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.87rem;
  }
  th, td {
    padding: 10px 12px;
    text-align: left;
    vertical-align: top;
    border-bottom: 1px solid var(--border);
  }
  th {
    background: var(--surface-2);
    font-weight: 700;
    font-size: 0.78rem;
    letter-spacing: 0.015em;
    color: var(--ink-muted);
    white-space: nowrap;
  }
  tr:last-child td { border-bottom: 0; }
  .mono { font-family: var(--font-mono); font-size: 0.8rem; }

  /* Badges */
  .tag {
    display: inline-block;
    padding: 2px 8px;
    border-radius: 4px;
    font-size: 0.74rem;
    font-weight: 700;
    border: 1px solid transparent;
    white-space: nowrap;
  }
  .tag-hijau { background: var(--green-bg); color: var(--green-fg); border-color: var(--green-bd); }
  .tag-kuning { background: var(--amber-bg); color: var(--amber-fg); border-color: var(--amber-bd); }
  .tag-merah { background: var(--red-bg); color: var(--red-fg); border-color: var(--red-bd); }
  .tag-biru { background: var(--blue-bg); color: var(--blue-fg); border-color: var(--blue-bd); }
  .tag-neutral { background: var(--surface-2); color: var(--ink-muted); border-color: var(--border); }

  /* Filters */
  .filters {
    display: grid;
    grid-template-columns: minmax(200px, 1.8fr) repeat(3, minmax(130px, 1fr));
    gap: 10px;
    margin-bottom: 14px;
  }
  .field {
    width: 100%;
    padding: 8px 10px;
    border: 1px solid var(--border);
    border-radius: 6px;
    background: var(--surface);
    min-height: 38px;
    font-size: 0.88rem;
  }
  .toolbar-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
    margin-bottom: 16px;
  }
  .progress-line {
    font-size: 0.85rem;
    color: var(--ink-muted);
    font-family: var(--font-mono);
  }

  /* Q&A Cards */
  .qa-list { display: flex; flex-direction: column; gap: 12px; }
  .qa-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 16px 18px;
    break-inside: avoid;
  }
  .qa-card.mastered { border-color: var(--green-bd); }
  .qa-meta {
    display: flex;
    align-items: center;
    gap: 6px;
    flex-wrap: wrap;
    margin-bottom: 8px;
  }
  .qa-q {
    margin: 0;
    font-size: 1rem;
    font-weight: 700;
    line-height: 1.4;
  }
  .qa-actions {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    margin-top: 12px;
  }
  .qa-body {
    margin-top: 14px;
    padding-top: 12px;
    border-top: 1px solid var(--border);
    display: grid;
    gap: 10px;
  }
  .qa-body.hidden { display: none; }
  .qa-block-label {
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.01em;
    color: var(--ink-muted);
    margin: 0 0 4px;
  }
  .qa-block p { margin: 0; font-size: 0.92rem; }
  .pivot-note {
    background: var(--amber-bg);
    color: var(--amber-fg);
    border: 1px solid var(--amber-bd);
    border-radius: 6px;
    padding: 8px 10px;
    font-size: 0.88rem;
  }
  .trap-note {
    background: var(--surface-2);
    border-radius: 6px;
    padding: 8px 10px;
    font-size: 0.88rem;
  }

  /* Mock Mode */
  .mock-stage {
    background: var(--surface);
    border: 1px solid var(--brass);
    border-radius: var(--radius);
    padding: 24px;
    margin-bottom: 20px;
  }
  .mock-stage.hidden { display: none; }
  .mock-q {
    font-family: var(--font-serif);
    font-size: clamp(1.1rem, 2.2vw, 1.38rem);
    line-height: 1.4;
    margin: 12px 0 16px;
  }

  /* Glossary & Audit */
  .glossary-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
    gap: 12px;
  }
  .glossary-item {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 14px 16px;
    break-inside: avoid;
  }
  .glossary-item h3 { margin: 0 0 6px; font-size: 0.96rem; }
  .glossary-item p { margin: 0; font-size: 0.88rem; color: var(--ink); }
  .glossary-item .ctx { margin-top: 6px; font-size: 0.8rem; color: var(--ink-muted); }

  /* Audit strip */
  .audit-summary {
    display: flex;
    align-items: center;
    gap: 18px;
    flex-wrap: wrap;
    margin-bottom: 14px;
  }
  .audit-score {
    font-family: var(--font-mono);
    font-size: 1.8rem;
    font-weight: 700;
    color: var(--navy);
  }

  /* Revision Form */
  .rev-form {
    display: grid;
    grid-template-columns: 140px minmax(0, 1fr) auto;
    gap: 8px;
    margin-bottom: 14px;
  }
  .empty-state {
    background: var(--surface);
    border: 1px dashed var(--border);
    border-radius: var(--radius);
    padding: 22px;
    color: var(--ink-muted);
    font-size: 0.92rem;
  }
  .empty-state strong { color: var(--ink); }

  details.bank-drawer {
    margin-top: 22px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 12px 16px;
  }
  details.bank-drawer summary {
    font-weight: 700;
    cursor: pointer;
    font-size: 0.94rem;
    padding: 4px 0;
  }

  @media (max-width: 820px) {
    .overview-split { grid-template-columns: 1fr; }
    .scope-grid { grid-template-columns: 1fr; }
    .filters { grid-template-columns: 1fr 1fr; }
    .rev-form { grid-template-columns: 1fr; }
    .btn, .btn-sm, .tab-btn, .field { min-height: 44px; }
  }
  @media (max-width: 520px) {
    .filters { grid-template-columns: 1fr; }
    .wrap { padding: 0 14px 48px; }
    .topbar-inner { padding: 12px 14px 0; }
  }

  /* Print-to-PDF Pocket Booklet */
  @media print {
    :root, [data-theme="dark"] {
      --bg: #FFFFFF;
      --surface: #FFFFFF;
      --surface-2: #F3F4F6;
      --ink: #000000;
      --ink-muted: #374151;
      --border: #CBD5E1;
      --navy: #0B2545;
      --brass: #7A5C12;
      --green-bg: #ECFDF5; --green-fg: #065F46; --green-bd: #6EE7B7;
      --amber-bg: #FFFBEB; --amber-fg: #92400E; --amber-bd: #FCD34D;
      --red-bg: #FEF2F2; --red-fg: #991B1B; --red-bd: #FCA5A5;
      --blue-bg: #EFF6FF; --blue-fg: #1E40AF; --blue-bd: #93C5FD;
    }
    header.topbar { position: static; border-bottom: 2px solid #0B2545; }
    nav.tabs, .top-actions, .timer-controls, .filters, .toolbar-row,
    .qa-actions, .mock-stage, .rev-form, details.bank-drawer { display: none !important; }
    .tab-panel { display: block !important; page-break-before: auto; margin-top: 22px; }
    .qa-body.hidden { display: grid !important; }
    .wrap { max-width: none; padding: 0; }
    body { font-size: 10.5pt; }
    .panel, .qa-card, .glossary-item, .table-wrap { break-inside: avoid; }
  }
</style>
</head>
<body>
<header class="topbar">
  <div class="topbar-inner">
    <div class="brand-row">
      <div>
        <h1 class="brand-title" id="hdr-title">Sempro Defense Studio</h1>
        <p class="brand-meta" id="hdr-meta"></p>
      </div>
      <div class="top-actions">
        <button type="button" class="btn" id="btn-theme" aria-label="Ganti tema terang atau gelap">Tema Gelap</button>
        <button type="button" class="btn btn-primary" id="btn-print">Cetak / PDF</button>
      </div>
    </div>
    <nav class="tabs" role="tablist" aria-label="Bagian Sempro Defense Studio">
      <button type="button" class="tab-btn" role="tab" data-tab="ringkasan" aria-controls="tab-ringkasan" aria-selected="true">Ringkasan</button>
      <button type="button" class="tab-btn" role="tab" data-tab="qa" aria-controls="tab-qa" aria-selected="false">Bank Q&amp;A Proposal <span class="tab-count" id="cnt-qa"></span></button>
      <button type="button" class="tab-btn" role="tab" data-tab="dosen" aria-controls="tab-dosen" aria-selected="false">Tips Dosen Pembahas</button>
      <button type="button" class="tab-btn" role="tab" data-tab="vault" aria-controls="tab-vault" aria-selected="false">Bukti Kutipan &amp; Kamus</button>
      <button type="button" class="tab-btn" role="tab" data-tab="bonus" aria-controls="tab-bonus" aria-selected="false">Bonus Opsional (Biru)</button>
      <button type="button" class="tab-btn" role="tab" data-tab="revisi" aria-controls="tab-revisi" aria-selected="false">Tracker Revisi</button>
    </nav>
  </div>
</header>

<div class="wrap">
<main>
  <!-- TAB 1: RINGKASAN -->
  <section id="tab-ringkasan" class="tab-panel active" role="tabpanel">
    <div class="overview-split">
      <div class="panel">
        <p class="qa-block-label">Blind Pitch 60 Detik (Latihan Tanpa Lihat Slide)</p>
        <p class="pitch-text" id="blind-pitch"></p>
      </div>
      <div class="panel-quiet">
        <p class="qa-block-label">Timer Latihan Paparan</p>
        <div class="timer-display" id="timer-display" aria-live="off">10:00</div>
        <div class="timer-bar"><div class="timer-fill" id="timer-fill"></div></div>
        <div class="timer-controls">
          <button type="button" class="btn btn-primary btn-sm" id="timer-start">Mulai</button>
          <button type="button" class="btn btn-sm" id="timer-reset">Reset</button>
        </div>
        <p class="section-note" style="margin-top:8px;" id="timer-hint">Target aman: selesai sebelum menit 09:30.</p>
      </div>
    </div>

    <div class="scope-grid">
      <div class="panel">
        <p class="qa-block-label">Yang Dicakup Proposal</p>
        <ul class="scope-list" id="scope-in"></ul>
      </div>
      <div class="panel">
        <p class="qa-block-label">Yang Tidak Dicakup (Batas Tegas)</p>
        <ul class="scope-list" id="scope-out"></ul>
      </div>
    </div>

    <div id="audit-container"></div>

    <div class="section-head">
      <h2>Matriks Benang Merah (Golden Thread)</h2>
      <p class="section-note">Satu baris utuh untuk setiap rumusan masalah.</p>
    </div>
    <div class="table-wrap">
      <table>
        <thead>
          <tr>
            <th>RM</th>
            <th>Rumusan Masalah</th>
            <th>Tujuan</th>
            <th>Teori / Regulasi</th>
            <th>Variabel / Kriteria</th>
            <th>Sumber Data</th>
            <th>Metode</th>
            <th>Ekspektasi Output</th>
          </tr>
        </thead>
        <tbody id="gt-body"></tbody>
      </table>
    </div>

    <div class="section-head">
      <h2>Justifikasi Metode vs Alternatif</h2>
      <p class="section-note">Siap menjawab pertanyaan: "Mengapa metode ini dan bukan alternatifnya?"</p>
    </div>
    <div class="table-wrap">
      <table>
        <thead>
          <tr>
            <th>Metode Dipilih</th>
            <th>Alternatif yang Mungkin Ditanyakan</th>
            <th>Alasan Pemilihan</th>
            <th>Keterbatasan Jujur</th>
          </tr>
        </thead>
        <tbody id="alt-body"></tbody>
      </table>
    </div>
  </section>

  <!-- TAB 2: BANK Q&A PROPOSAL -->
  <section id="tab-qa" class="tab-panel" role="tabpanel">
    <div class="toolbar-row">
      <div class="progress-line" id="qa-progress" aria-live="polite"></div>
      <div style="display:flex; gap:8px; flex-wrap:wrap;">
        <button type="button" class="btn" id="btn-mock-toggle">Mulai Mode Mock-Sidang</button>
        <button type="button" class="btn" id="btn-expand-all">Buka Semua Jawaban</button>
      </div>
    </div>

    <div class="mock-stage hidden" id="mock-stage">
      <div class="qa-meta" id="mock-meta"></div>
      <p class="section-note">Latihan tanpa melihat slide. Coba jawab lisan selama 20-45 detik sebelum membuka kunci.</p>
      <p class="mock-q" id="mock-question"></p>
      <div class="qa-actions">
        <button type="button" class="btn btn-primary" id="mock-reveal">Tampilkan Jawaban</button>
        <button type="button" class="btn" id="mock-next">Acak Soal Berikutnya</button>
        <button type="button" class="btn" id="mock-mark">Tandai Dikuasai</button>
      </div>
      <div class="qa-body hidden" id="mock-answer"></div>
    </div>

    <div class="filters">
      <input type="search" class="field" id="qa-search" placeholder="Cari kata kunci pertanyaan atau jawaban..." aria-label="Cari pertanyaan proposal">
      <select class="field" id="qa-diff" aria-label="Filter tingkat kesulitan">
        <option value="">Semua Kesulitan</option>
        <option value="hijau">Hijau: Standar / Konfirmasi</option>
        <option value="kuning">Kuning: Kritis / Substantif</option>
        <option value="merah">Merah: Killer / Probe Tajam</option>
      </select>
      <select class="field" id="qa-arch" aria-label="Filter arketipe penguji">
        <option value="">Semua Gaya Penguji</option>
      </select>
      <select class="field" id="qa-sec" aria-label="Filter bab">
        <option value="">Semua Bab</option>
        <option value="Bab I">Bab I</option>
        <option value="Bab II">Bab II</option>
        <option value="Bab III">Bab III</option>
        <option value="Lintas Bab">Lintas Bab</option>
      </select>
    </div>

    <div class="qa-list" id="qa-list"></div>

    <details class="bank-drawer" id="universal-bank-drawer">
      <summary id="universal-bank-summary">Lihat Juga Arsip 72 Pola Universal Lintas Metode</summary>
      <p class="section-note" style="margin:6px 0 12px;">Basis pola anonim dari riset 2.188 baris pertanyaan riil (648 Tentang Skripsi, 91 penguji untuk kalibrasi arketipe) dan pedoman PER-9/PKN/2020.</p>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>ID</th>
              <th>Bab / Tingkat</th>
              <th>Gaya Penguji</th>
              <th>Metode</th>
              <th>Pola Pertanyaan</th>
              <th>Fokus Pengujian</th>
            </tr>
          </thead>
          <tbody id="univ-body"></tbody>
        </table>
      </div>
    </details>
  </section>

  <!-- TAB 3: TIPS DOSEN PEMBAHAS -->
  <section id="tab-dosen" class="tab-panel" role="tabpanel">
    <div class="section-head" style="margin-top:0;">
      <h2>Tips Menghadapi Dosen Pembahas (Lokal &amp; Privat)</h2>
      <p class="section-note">File profil dosen tersimpan di laptopmu saja dan otomatis diabaikan Git.</p>
    </div>
    <div id="dosen-container"></div>
  </section>

  <!-- TAB 4: BUKTI KUTIPAN & KAMUS -->
  <section id="tab-vault" class="tab-panel" role="tabpanel">
    <div class="section-head" style="margin-top:0;">
      <h2>Citation Proof Vault ("Tunjukkan Kalimat Aslinya!")</h2>
      <p class="section-note">Indeks cepat saat penguji meminta bukti langsung dari PDF referensi di 01. Literature/.</p>
    </div>
    <div style="margin-bottom:12px;">
      <input type="search" class="field" id="vault-search" placeholder="Cari klaim, penulis, atau nama file PDF..." aria-label="Cari bukti kutipan">
    </div>
    <div class="table-wrap">
      <table>
        <thead>
          <tr>
            <th>Klaim di Proposal</th>
            <th>Sitasi &amp; Lokasi</th>
            <th>File PDF &amp; Halaman</th>
            <th>Kutipan / Parafrasa Terverifikasi</th>
          </tr>
        </thead>
        <tbody id="vault-body"></tbody>
      </table>
    </div>

    <div class="section-head">
      <h2>Kamus 30 Detik (Explain Like I'm 5)</h2>
      <p class="section-note">Penjelasan 1 kalimat sederhana untuk istilah teknis atau asing.</p>
    </div>
    <div class="glossary-grid" id="glossary-grid"></div>
  </section>

  <!-- TAB 5: BONUS OPSIONAL (BIRU) -->
  <section id="tab-bonus" class="tab-panel" role="tabpanel">
    <div class="panel-quiet" style="margin-bottom:16px;">
      <p class="qa-block-label">Terpisah dari Inti Proposal (Bab I-III)</p>
      <p style="margin:4px 0 0; font-size:0.9rem;">Bagian ini sifatnya opsional sebagai cadangan jika penguji melebar ke isu APBN/kebijakan terkini atau konsep dasar lintas prodi. Fokus utama latihan tetap di tab <strong>Bank Q&amp;A Proposal</strong>.</p>
    </div>
    <div class="qa-list" id="bonus-list"></div>

    <details class="bank-drawer">
      <summary id="univ-bonus-summary">Lihat Juga 18 Pola Universal Bonus (Current Issue &amp; Konsep Prodi)</summary>
      <div class="table-wrap" style="margin-top:12px;">
        <table>
          <thead>
            <tr>
              <th>ID</th>
              <th>Kategori</th>
              <th>Pola Pertanyaan</th>
              <th>Kerangka Poin Jawaban</th>
            </tr>
          </thead>
          <tbody id="univ-bonus-body"></tbody>
        </table>
      </div>
    </details>
  </section>

  <!-- TAB 6: TRACKER REVISI -->
  <section id="tab-revisi" class="tab-panel" role="tabpanel">
    <div class="section-head" style="margin-top:0;">
      <h2>Tracker Revisi Pra &amp; Pasca-Sempro</h2>
      <div style="display:flex; gap:8px; flex-wrap:wrap;">
        <button type="button" class="btn btn-sm" id="rev-export-md">Export Markdown</button>
        <button type="button" class="btn btn-sm" id="rev-export-json">Export JSON</button>
      </div>
    </div>
    <p class="section-note" style="margin-bottom:12px;">Catat semua masukan dosen saat Sempro di sini. Perubahan tersimpan otomatis di browser lokalmu, lalu bisa di-export ke chat AI saat lanjut Bab IV-V.</p>
    <form class="rev-form" id="rev-form">
      <select class="field" id="rev-sec" aria-label="Bagian revisi">
        <option value="Bab I">Bab I</option>
        <option value="Bab II">Bab II</option>
        <option value="Bab III">Bab III</option>
        <option value="Slide / PPT">Slide / PPT</option>
        <option value="Sitasi / Data">Sitasi / Data</option>
        <option value="Umum">Umum</option>
      </select>
      <input type="text" class="field" id="rev-text" placeholder="Tulis catatan revisi dari dosen pembahas..." aria-label="Isi catatan revisi" required>
      <button type="submit" class="btn btn-primary">Tambah</button>
    </form>
    <div class="table-wrap">
      <table>
        <thead>
          <tr>
            <th>Bagian</th>
            <th>Catatan Revisi</th>
            <th>Sumber</th>
            <th>Status</th>
            <th>Aksi</th>
          </tr>
        </thead>
        <tbody id="rev-body"></tbody>
      </table>
    </div>
  </section>
</main>
</div>

<script id="studio-data" type="application/json">__STUDIO_DATA__</script>
<script>
(function () {
  "use strict";
  let DATA;
  try {
    DATA = JSON.parse(document.getElementById("studio-data").textContent);
  } catch (err) {
    const main = document.querySelector("main");
    if (main) {
      main.innerHTML = "<div class='empty-state'><strong>Data studio gagal dibaca.</strong> Jalankan ulang pembuatan file Sempro_Defense_Studio.html dari naskah proposal kamu.</div>";
    }
    return;
  }
  const PACK = DATA.pack || {};
  const META = PACK.meta || {};
  const BANK = DATA.bank || { archetypes: [], core_sempro_patterns: [], bonus_optional_patterns: [] };
  const PROFILE = DATA.profile || null;
  const AUDIT = DATA.audit || null;

  const STORAGE_KEY = "sempro_studio_v1_" + (META.npm || META.title || "default").slice(0, 40).replace(/\W+/g, "_");
  const loadState = () => {
    try { return JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}"); } catch (_) { return {}; }
  };
  const saveState = (st) => {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(st)); } catch (_) {}
  };
  let state = loadState();
  if (!state.mastered) state.mastered = {};
  if (!state.revisions) state.revisions = (PACK.revision_checklist || []).slice();

  const el = (tag, cls, txt) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (txt !== undefined && txt !== null) n.textContent = String(txt);
    return n;
  };

  const ARCH_MAP = {};
  (BANK.archetypes || []).forEach(a => { ARCH_MAP[a.id] = a; });

  const HONESTY_LABEL = {
    TERDUKUNG_KUAT: ["TERDUKUNG KUAT", "tag-hijau"],
    PERLU_PERKUAT: ["PERLU PERKUAT", "tag-kuning"],
    BELUM_ADA_BUKTI: ["BELUM ADA BUKTI", "tag-merah"]
  };

  const DIFF_LABEL = {
    hijau: ["Hijau: Standar", "tag-hijau"],
    kuning: ["Kuning: Kritis", "tag-kuning"],
    merah: ["Merah: Killer", "tag-merah"],
    biru: ["Biru: Bonus", "tag-biru"]
  };

  // Theme
  const btnTheme = document.getElementById("btn-theme");
  const applyTheme = (t) => {
    document.documentElement.setAttribute("data-theme", t);
    btnTheme.textContent = t === "dark" ? "Tema Terang" : "Tema Gelap";
    state.theme = t; saveState(state);
  };
  applyTheme(state.theme === "dark" ? "dark" : "light");
  btnTheme.addEventListener("click", () => applyTheme(document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark"));
  document.getElementById("btn-print").addEventListener("click", () => window.print());

  // Header
  document.getElementById("hdr-title").textContent = META.title || "Sempro Defense Studio";
  const metaParts = [META.student_name, META.program, META.archetype, META.advisor ? "Pembimbing: " + META.advisor : ""].filter(Boolean);
  document.getElementById("hdr-meta").textContent = metaParts.join(" · ");

  // Tabs
  const tabBtns = Array.from(document.querySelectorAll(".tab-btn"));
  const panels = Array.from(document.querySelectorAll(".tab-panel"));
  const switchTab = (name) => {
    tabBtns.forEach(b => b.setAttribute("aria-selected", String(b.dataset.tab === name)));
    panels.forEach(p => p.classList.toggle("active", p.id === "tab-" + name));
  };
  tabBtns.forEach((b, idx) => {
    b.addEventListener("click", () => switchTab(b.dataset.tab));
    b.addEventListener("keydown", (e) => {
      if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
        e.preventDefault();
        const nextIdx = e.key === "ArrowRight" ? (idx + 1) % tabBtns.length : (idx - 1 + tabBtns.length) % tabBtns.length;
        tabBtns[nextIdx].focus();
        switchTab(tabBtns[nextIdx].dataset.tab);
      }
    });
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      const ms = document.getElementById("mock-stage");
      const mt = document.getElementById("btn-mock-toggle");
      if (ms && !ms.classList.contains("hidden")) {
        ms.classList.add("hidden");
        if (mt) { mt.textContent = "Mulai Mode Mock-Sidang"; mt.focus(); }
      }
    }
  });

  // Blind pitch & scope
  document.getElementById("blind-pitch").textContent = META.blind_pitch_60s || "Ringkasan 60 detik belum diisi.";
  const fillList = (id, arr, empty) => {
    const ul = document.getElementById(id);
    const items = (arr && arr.length) ? arr : [empty];
    items.forEach(t => ul.appendChild(el("li", "", t)));
  };
  fillList("scope-in", META.scope_in, "Belum dicantumkan.");
  fillList("scope-out", META.scope_out, "Belum dicantumkan.");

  // Timer
  const targetSec = Math.max(60, (Number(META.presentation_minutes) || 10) * 60);
  let remaining = targetSec;
  let timerId = null;
  const tDisp = document.getElementById("timer-display");
  const tFill = document.getElementById("timer-fill");
  const tStart = document.getElementById("timer-start");
  const fmtTime = (s) => {
    const neg = s < 0 ? "-" : "";
    const abs = Math.abs(s);
    return neg + String(Math.floor(abs / 60)).padStart(2, "0") + ":" + String(abs % 60).padStart(2, "0");
  };
  const renderTimer = () => {
    tDisp.textContent = fmtTime(remaining);
    const pct = Math.min(100, Math.max(0, ((targetSec - remaining) / targetSec) * 100));
    tFill.style.width = pct + "%";
    tFill.classList.toggle("warn", remaining <= targetSec * 0.2 && remaining > 0);
    tFill.classList.toggle("over", remaining <= 0);
  };
  renderTimer();
  tStart.addEventListener("click", () => {
    if (timerId) {
      clearInterval(timerId); timerId = null; tStart.textContent = "Lanjut";
    } else {
      tStart.textContent = "Jeda";
      timerId = setInterval(() => { remaining -= 1; renderTimer(); }, 1000);
    }
  });
  document.getElementById("timer-reset").addEventListener("click", () => {
    if (timerId) { clearInterval(timerId); timerId = null; }
    remaining = targetSec; tStart.textContent = "Mulai"; renderTimer();
  });

  // Optional Audit Summary
  if (AUDIT && typeof AUDIT.readiness_score === "number") {
    const ac = document.getElementById("audit-container");
    const head = el("div", "section-head");
    head.appendChild(el("h2", "", "Skor Audit Kesiapan Pra-Sempro"));
    head.appendChild(el("p", "section-note", "Metode terdeteksi: " + (AUDIT.detected_method_tag || "-")));
    ac.appendChild(head);
    const box = el("div", "panel");
    const sum = el("div", "audit-summary");
    sum.appendChild(el("div", "audit-score", AUDIT.readiness_score + "/100"));
    const gaps = AUDIT.gaps || [];
    sum.appendChild(el("div", "", gaps.length ? gaps.length + " hal masih perlu dirapikan sebelum Sempro." : "Seluruh 12 indikator kesiapan pra-Sempro lolos."));
    box.appendChild(sum);
    if (gaps.length) {
      const ul = el("ul", "scope-list");
      gaps.forEach(g => ul.appendChild(el("li", "", "[" + g.id + "] " + g.label + ": " + g.fix)));
      box.appendChild(ul);
    }
    ac.appendChild(box);
  }

  // Golden Thread
  const gtBody = document.getElementById("gt-body");
  (PACK.golden_thread || []).forEach(r => {
    const tr = el("tr");
    [r.rm_id, r.research_question, r.objective, r.theory_or_reg, r.variables_or_criteria, r.data_source, r.method, r.expected_output].forEach((v, i) => {
      tr.appendChild(el("td", i === 0 ? "mono" : "", v || "-"));
    });
    gtBody.appendChild(tr);
  });

  // Method Alternatives
  const altBody = document.getElementById("alt-body");
  (PACK.method_alternatives || []).forEach(r => {
    const tr = el("tr");
    [r.chosen_method, r.alternative_method, r.why_chosen, r.trade_off_or_limit].forEach(v => tr.appendChild(el("td", "", v || "-")));
    altBody.appendChild(tr);
  });

  // Populate Archetype filter
  const archSel = document.getElementById("qa-arch");
  (BANK.archetypes || []).forEach(a => {
    const opt = el("option", "", a.label + " (" + a.empirical_share_pct + "%)");
    opt.value = a.id;
    archSel.appendChild(opt);
  });

  // Core Q&A
  const QUESTIONS = PACK.questions || [];
  document.getElementById("cnt-qa").textContent = "(" + QUESTIONS.length + ")";
  const qaList = document.getElementById("qa-list");
  const qSearch = document.getElementById("qa-search");
  const qDiff = document.getElementById("qa-diff");
  const qSec = document.getElementById("qa-sec");
  let allExpanded = false;

  const buildAnswerBlocks = (item) => {
    const body = el("div", "qa-body");
    const b1 = el("div", "qa-block");
    b1.appendChild(el("p", "qa-block-label", "Jawaban Lisan (20-45 Detik)"));
    b1.appendChild(el("p", "", item.answer_oral || "-"));
    body.appendChild(b1);

    const b2 = el("div", "qa-block");
    b2.appendChild(el("p", "qa-block-label", "Bukti Pendukung di Proposal & Literatur"));
    b2.appendChild(el("p", "", item.evidence_anchor || "Belum ditautkan."));
    body.appendChild(b2);

    if (item.pivot_script) {
      const pv = el("div", "pivot-note");
      pv.appendChild(el("strong", "", "Skrip Pivot Anti-Halu: "));
      pv.appendChild(document.createTextNode(item.pivot_script));
      body.appendChild(pv);
    }
    if (item.followup_trap) {
      const tr = el("div", "trap-note");
      tr.appendChild(el("strong", "", "Waspada Pertanyaan Lanjutan: "));
      tr.appendChild(document.createTextNode(item.followup_trap));
      body.appendChild(tr);
    }
    return body;
  };

  const updateProgress = () => {
    const done = QUESTIONS.filter(q => state.mastered[q.id]).length;
    document.getElementById("qa-progress").textContent = "Progres latihan: " + done + "/" + QUESTIONS.length + " dikuasai";
  };

  const getFiltered = () => {
    const s = qSearch.value.trim().toLowerCase();
    const d = qDiff.value;
    const a = archSel.value;
    const sec = qSec.value;
    return QUESTIONS.filter(q => {
      if (d && q.difficulty !== d) return false;
      if (a && q.archetype !== a) return false;
      if (sec && q.section !== sec) return false;
      if (s) {
        const hay = [q.id, q.question, q.answer_oral, q.evidence_anchor, q.followup_trap].join(" ").toLowerCase();
        if (!hay.includes(s)) return false;
      }
      return true;
    });
  };

  const renderQA = () => {
    qaList.innerHTML = "";
    const filtered = getFiltered();
    updateProgress();
    if (!filtered.length) {
      const empty = el("div", "empty-state");
      empty.textContent = "Tidak ada pertanyaan yang cocok dengan filter saat ini. Kosongkan kata kunci atau ubah pilihan filter.";
      qaList.appendChild(empty);
      return;
    }
    filtered.forEach(item => {
      const card = el("article", "qa-card" + (state.mastered[item.id] ? " mastered" : ""));
      const meta = el("div", "qa-meta");
      meta.appendChild(el("span", "tag tag-neutral mono", item.id));
      const dl = DIFF_LABEL[item.difficulty] || [item.difficulty, "tag-neutral"];
      meta.appendChild(el("span", "tag " + dl[1], dl[0]));
      meta.appendChild(el("span", "tag tag-neutral", item.section || "-"));
      const arch = ARCH_MAP[item.archetype];
      if (arch) meta.appendChild(el("span", "tag tag-neutral", arch.label));
      const hl = HONESTY_LABEL[item.honesty_status];
      if (hl) meta.appendChild(el("span", "tag " + hl[1], hl[0]));
      if (item.slide_ref) meta.appendChild(el("span", "tag tag-neutral mono", item.slide_ref));
      card.appendChild(meta);

      card.appendChild(el("h3", "qa-q", item.question));
      const body = buildAnswerBlocks(item);
      if (!allExpanded) body.classList.add("hidden");

      const acts = el("div", "qa-actions");
      const btnToggle = el("button", "btn btn-sm", allExpanded ? "Sembunyikan Jawaban" : "Lihat Jawaban");
      btnToggle.type = "button";
      btnToggle.addEventListener("click", () => {
        const hid = body.classList.toggle("hidden");
        btnToggle.textContent = hid ? "Lihat Jawaban" : "Sembunyikan Jawaban";
      });
      const btnMaster = el("button", "btn btn-sm" + (state.mastered[item.id] ? " btn-active" : ""), state.mastered[item.id] ? "Sudah Dikuasai" : "Tandai Dikuasai");
      btnMaster.type = "button";
      btnMaster.addEventListener("click", () => {
        state.mastered[item.id] = !state.mastered[item.id];
        saveState(state);
        card.classList.toggle("mastered", !!state.mastered[item.id]);
        btnMaster.classList.toggle("btn-active", !!state.mastered[item.id]);
        btnMaster.textContent = state.mastered[item.id] ? "Sudah Dikuasai" : "Tandai Dikuasai";
        updateProgress();
      });
      acts.appendChild(btnToggle);
      acts.appendChild(btnMaster);
      card.appendChild(acts);
      card.appendChild(body);
      qaList.appendChild(card);
    });
  };
  [qSearch, qDiff, archSel, qSec].forEach(c => c.addEventListener("input", renderQA));
  document.getElementById("btn-expand-all").addEventListener("click", (e) => {
    allExpanded = !allExpanded;
    e.currentTarget.textContent = allExpanded ? "Tutup Semua Jawaban" : "Buka Semua Jawaban";
    renderQA();
  });
  renderQA();

  // Mock-Sidang Mode
  const mockStage = document.getElementById("mock-stage");
  const mockToggle = document.getElementById("btn-mock-toggle");
  const mockAnswer = document.getElementById("mock-answer");
  const mockMark = document.getElementById("mock-mark");
  const mockReveal = document.getElementById("mock-reveal");
  let mockCurrent = null;
  const pickMock = () => {
    const pool = getFiltered();
    if (!pool.length) return;
    const unmastered = pool.filter(q => !state.mastered[q.id] && (!mockCurrent || q.id !== mockCurrent.id));
    const src = unmastered.length ? unmastered : pool;
    mockCurrent = src[Math.floor(Math.random() * src.length)];
    const mm = document.getElementById("mock-meta");
    mm.innerHTML = "";
    const dl = DIFF_LABEL[mockCurrent.difficulty] || [mockCurrent.difficulty, "tag-neutral"];
    mm.appendChild(el("span", "tag " + dl[1], dl[0]));
    mm.appendChild(el("span", "tag tag-neutral", mockCurrent.section || "-"));
    const hl = HONESTY_LABEL[mockCurrent.honesty_status];
    if (hl) mm.appendChild(el("span", "tag " + hl[1], hl[0]));
    document.getElementById("mock-question").textContent = mockCurrent.question;
    mockAnswer.innerHTML = "";
    mockAnswer.appendChild(buildAnswerBlocks(mockCurrent));
    mockAnswer.classList.add("hidden");
    mockReveal.textContent = "Tampilkan Jawaban";
    mockMark.textContent = state.mastered[mockCurrent.id] ? "Sudah Dikuasai" : "Tandai Dikuasai";
    mockMark.classList.toggle("btn-active", !!state.mastered[mockCurrent.id]);
  };
  mockToggle.addEventListener("click", () => {
    const hidden = mockStage.classList.toggle("hidden");
    mockToggle.textContent = hidden ? "Mulai Mode Mock-Sidang" : "Tutup Mode Mock-Sidang";
    if (!hidden) pickMock();
  });
  mockReveal.addEventListener("click", () => {
    const hid = mockAnswer.classList.toggle("hidden");
    mockReveal.textContent = hid ? "Tampilkan Jawaban" : "Sembunyikan Jawaban";
  });
  document.getElementById("mock-next").addEventListener("click", pickMock);
  mockMark.addEventListener("click", () => {
    if (!mockCurrent) return;
    state.mastered[mockCurrent.id] = !state.mastered[mockCurrent.id];
    saveState(state);
    mockMark.textContent = state.mastered[mockCurrent.id] ? "Sudah Dikuasai" : "Tandai Dikuasai";
    mockMark.classList.toggle("btn-active", !!state.mastered[mockCurrent.id]);
    renderQA();
  });

  // Universal 72 Core Archive
  const univBody = document.getElementById("univ-body");
  (BANK.core_sempro_patterns || []).forEach(p => {
    const tr = el("tr");
    tr.appendChild(el("td", "mono", p.id));
    const td2 = el("td");
    td2.appendChild(el("div", "", p.section));
    const dl = DIFF_LABEL[p.difficulty] || [p.difficulty, "tag-neutral"];
    td2.appendChild(el("span", "tag " + dl[1], dl[0]));
    tr.appendChild(td2);
    tr.appendChild(el("td", "", (ARCH_MAP[p.archetype] || {}).label || p.archetype));
    tr.appendChild(el("td", "mono", (p.applies_to || []).join(", ")));
    tr.appendChild(el("td", "", p.question_template));
    tr.appendChild(el("td", "", p.probe_goal));
    univBody.appendChild(tr);
  });

  // Dosen Pembahas Tab
  const dc = document.getElementById("dosen-container");
  const panelsEx = (PROFILE && PROFILE.examiner_panels) ? PROFILE.examiner_panels.filter(x => x.name && x.name.trim()) : [];
  if (!panelsEx.length) {
    const empty = el("div", "empty-state");
    empty.appendChild(el("strong", "", "Belum ada profil Dosen Pembahas lokal."));
    empty.appendChild(document.createTextNode(" Jika nama penguji Sempro sudah diumumkan, cukup beri tahu agen AI di chat (contoh: 'Dosen pembahasku Pak/Bu [Nama]'). Agen akan meriset latar belakang akademik publiknya dan menambahkan strategi argumen secara privat di laptopmu."));
    dc.appendChild(empty);
  } else {
    panelsEx.forEach(ex => {
      const card = el("div", "panel");
      card.style.marginBottom = "16px";
      const meta = el("div", "qa-meta");
      meta.appendChild(el("span", "tag tag-neutral", ex.role || "Dosen Pembahas"));
      (ex.questioning_archetypes || []).forEach(id => {
        const a = ARCH_MAP[id];
        meta.appendChild(el("span", "tag tag-biru", a ? a.label : id));
      });
      card.appendChild(meta);
      card.appendChild(el("h3", "", ex.name));
      if (ex.unit_or_prodi) card.appendChild(el("p", "section-note", ex.unit_or_prodi));
      const bg = ex.academic_background_public || {};
      const grid = el("div", "scope-grid");
      const left = el("div");
      left.appendChild(el("p", "qa-block-label", "Latar Belakang Akademik Publik"));
      const ulL = el("ul", "scope-list");
      if (bg.education_or_field) ulL.appendChild(el("li", "", "Bidang: " + bg.education_or_field));
      if ((bg.research_focus || []).length) ulL.appendChild(el("li", "", "Fokus riset: " + bg.research_focus.join("; ")));
      if ((bg.preferred_methods || []).length) ulL.appendChild(el("li", "", "Metode umum: " + bg.preferred_methods.join("; ")));
      if ((bg.key_publications_or_regulations || []).length) ulL.appendChild(el("li", "", "Karya/fokus regulasi: " + bg.key_publications_or_regulations.join("; ")));
      left.appendChild(ulL);
      const right = el("div");
      right.appendChild(el("p", "qa-block-label", "Strategi Argumen & Hal yang Perlu Diwaspadai"));
      const ulR = el("ul", "scope-list");
      (ex.argument_framing_tips || []).forEach(t => ulR.appendChild(el("li", "", "Tips: " + t)));
      (ex.watch_outs || []).forEach(t => ulR.appendChild(el("li", "", "Waspada: " + t)));
      if (ex.style_notes_from_student) ulR.appendChild(el("li", "", "Catatan lokal: " + ex.style_notes_from_student));
      right.appendChild(ulR);
      grid.appendChild(left);
      grid.appendChild(right);
      card.appendChild(grid);
      dc.appendChild(card);
    });
  }

  // Citation Vault
  const vBody = document.getElementById("vault-body");
  const vSearch = document.getElementById("vault-search");
  const renderVault = () => {
    vBody.innerHTML = "";
    const s = vSearch.value.trim().toLowerCase();
    const rows = (PACK.citation_vault || []).filter(v => !s || [v.claim, v.citation, v.pdf_file, v.excerpt, v.used_in].join(" ").toLowerCase().includes(s));
    if (!rows.length) {
      const tr = el("tr");
      const td = el("td", "section-note", "Belum ada entri bukti kutipan yang cocok.");
      td.colSpan = 4; tr.appendChild(td); vBody.appendChild(tr); return;
    }
    rows.forEach(v => {
      const tr = el("tr");
      tr.appendChild(el("td", "", v.claim || "-"));
      const td2 = el("td");
      td2.appendChild(el("div", "", v.citation || "-"));
      td2.appendChild(el("div", "section-note", v.used_in || ""));
      tr.appendChild(td2);
      const td3 = el("td", "mono", (v.pdf_file || "-") + (v.page ? " (" + v.page + ")" : ""));
      tr.appendChild(td3);
      tr.appendChild(el("td", "", v.excerpt || "-"));
      vBody.appendChild(tr);
    });
  };
  vSearch.addEventListener("input", renderVault);
  renderVault();

  // Glossary 30s
  const gg = document.getElementById("glossary-grid");
  (PACK.glossary_30s || []).forEach(g => {
    const it = el("div", "glossary-item");
    it.appendChild(el("h3", "", g.term));
    it.appendChild(el("p", "", g.simple_def));
    if (g.context_in_proposal) it.appendChild(el("p", "ctx", g.context_in_proposal));
    gg.appendChild(it);
  });

  // Bonus Current Issue (Biru)
  const bl = document.getElementById("bonus-list");
  (PACK.bonus_current_issue || []).forEach(b => {
    const c = el("article", "qa-card");
    const m = el("div", "qa-meta");
    m.appendChild(el("span", "tag tag-biru", b.category || "Bonus"));
    if (b.topic) m.appendChild(el("span", "tag tag-neutral", b.topic));
    c.appendChild(m);
    c.appendChild(el("h3", "qa-q", b.question));
    const bd = el("div", "qa-body");
    const p = el("div", "qa-block");
    p.appendChild(el("p", "qa-block-label", "Poin Pembahasan"));
    p.appendChild(el("p", "", b.talking_points || "-"));
    bd.appendChild(p);
    if (b.verify_note) bd.appendChild(el("div", "trap-note", "Catatan cek fakta: " + b.verify_note));
    c.appendChild(bd);
    bl.appendChild(c);
  });

  const uBonus = document.getElementById("univ-bonus-body");
  (BANK.bonus_optional_patterns || []).forEach(p => {
    const tr = el("tr");
    tr.appendChild(el("td", "mono", p.id));
    tr.appendChild(el("td", "", p.section));
    tr.appendChild(el("td", "", p.question_template));
    tr.appendChild(el("td", "", p.answer_framework));
    uBonus.appendChild(tr);
  });

  // Revision Tracker
  const STATUS_CYCLE = { todo: ["Belum", "tag-neutral", "doing"], doing: ["Proses", "tag-kuning", "done"], done: ["Selesai", "tag-hijau", "todo"] };
  const revBody = document.getElementById("rev-body");
  const renderRevs = () => {
    revBody.innerHTML = "";
    if (!state.revisions.length) {
      const tr = el("tr");
      const td = el("td", "section-note", "Belum ada catatan revisi. Tambahkan catatan dari sesi Sempro di formulir atas.");
      td.colSpan = 5; tr.appendChild(td); revBody.appendChild(tr); return;
    }
    state.revisions.forEach((r, idx) => {
      const tr = el("tr");
      tr.appendChild(el("td", "mono", r.section || "Umum"));
      tr.appendChild(el("td", "", r.item || ""));
      tr.appendChild(el("td", "section-note", r.source || "Catatan Sempro"));
      const stInfo = STATUS_CYCLE[r.status] || STATUS_CYCLE.todo;
      const tdSt = el("td");
      const btnSt = el("button", "tag " + stInfo[1], stInfo[0]);
      btnSt.type = "button";
      btnSt.style.cursor = "pointer";
      btnSt.addEventListener("click", () => {
        r.status = stInfo[2]; saveState(state); renderRevs();
      });
      tdSt.appendChild(btnSt);
      tr.appendChild(tdSt);
      const tdDel = el("td");
      const btnDel = el("button", "btn btn-sm", "Hapus");
      btnDel.type = "button";
      btnDel.addEventListener("click", () => {
        state.revisions.splice(idx, 1); saveState(state); renderRevs();
      });
      tdDel.appendChild(btnDel);
      tr.appendChild(tdDel);
      revBody.appendChild(tr);
    });
  };
  document.getElementById("rev-form").addEventListener("submit", (e) => {
    e.preventDefault();
    const txt = document.getElementById("rev-text").value.trim();
    if (!txt) return;
    state.revisions.unshift({
      id: "R" + Date.now().toString(36),
      section: document.getElementById("rev-sec").value,
      item: txt,
      source: "Sidang Sempro",
      status: "todo"
    });
    document.getElementById("rev-text").value = "";
    saveState(state); renderRevs();
  });
  const downloadFile = (name, mime, content) => {
    const blob = new Blob([content], { type: mime });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = name;
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  };
  document.getElementById("rev-export-json").addEventListener("click", () => {
    downloadFile("revisi_sempro.json", "application/json", JSON.stringify({ title: META.title, revisions: state.revisions }, null, 2));
  });
  document.getElementById("rev-export-md").addEventListener("click", () => {
    const lines = ["# Catatan Revisi Sempro", "", "Judul: " + (META.title || "-"), ""];
    state.revisions.forEach(r => {
      const box = r.status === "done" ? "[x]" : (r.status === "doing" ? "[-]" : "[ ]");
      lines.push("- " + box + " **[" + (r.section || "Umum") + "]** " + r.item + " _(" + (r.source || "Sempro") + ")_");
    });
    downloadFile("revisi_sempro.md", "text/markdown;charset=utf-8", lines.join("\n") + "\n");
  });
  renderRevs();
})();
</script>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Build offline interactive Sempro_Defense_Studio.html")
    parser.add_argument("--pack", required=True, help="Path to sempro_defense_pack.json")
    parser.add_argument(
        "--bank",
        default=".agents/skills/sempro-defense-prep/references/sempro_pattern_bank.json",
        help="Path to anonymized sempro_pattern_bank.json",
    )
    parser.add_argument("--profile", default="", help="Optional local dosen_pembahas_profile.json")
    parser.add_argument("--audit", default="", help="Optional sempro_audit_report.json")
    parser.add_argument("--out", default="06. Output PPTX/Sempro_Defense_Studio.html", help="Output HTML path")
    args = parser.parse_args()

    pack_path = pathlib.Path(args.pack)
    if not pack_path.exists():
        print(f"[ERROR] Defense pack not found: {pack_path}", file=sys.stderr)
        sys.exit(1)

    pack = json.loads(pack_path.read_text(encoding="utf-8"))
    bank = load_json_optional(args.bank) or {"archetypes": [], "core_sempro_patterns": [], "bonus_optional_patterns": []}
    profile = load_json_optional(args.profile)
    audit = load_json_optional(args.audit)

    bundle = {"pack": pack, "bank": bank, "profile": profile, "audit": audit}
    html = HTML_TEMPLATE.replace("__STUDIO_DATA__", safe_embed_json(bundle))

    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")
    print(f"BUILT: {out_path} ({len(html)} bytes)")
    print(f"  Core Q&A cards   : {len(pack.get('questions', []))}")
    print(f"  Universal bank   : {len(bank.get('core_sempro_patterns', []))} core + {len(bank.get('bonus_optional_patterns', []))} bonus")
    print(f"  Lecturer profile : {'loaded (local)' if profile else 'empty state (optional)'}")
    print(f"  Audit report     : {'loaded' if audit else 'skipped'}")


if __name__ == "__main__":
    main()
