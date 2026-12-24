"""Build self-contained offline interactive Sempro_Defense_Studio.html (v3.5).

Warm editorial cream-and-espresso aesthetic:
- Ambient floating warm mesh orbs, scroll reveals, animated count-ups, SVG progress rings
- Sliding tab indicator, 3D flashcard flip, smooth accordions, dark/light warm theme
- Dedicated synced 'Simulasi Paparan' tab (flexible 5/10/15/20 min, optional WebP/PNG slide previews)
- Optional official schedule card (Zoom / room / session / dress code via pack.meta.schedule)
- Comprehensive Q&A cards (>=50 core + 72 universal + 18 bonus) WITH deep notes & follow-up answers
- Official lecturer portrait support (`photo_data_uri` / `photo_url`) with monogram fallback
- Full 'Kamus Utuh Pra-Sempro' (search, category filters, Mode Baca Utuh + Flashcard 3D, localStorage
  mastery tracking, and verified PDF provenance boxes: PDF_VERIFIED / PDF_SUMMARY / Daftar Pustaka)
- Zero external CDN dependencies, full keyboard accessibility, @media print PDF
"""

from __future__ import annotations

import argparse
import base64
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
    --bg: #FFFCF7;
    --bg-tint: #FFECCE;
    --bg-cream: #FFF3E0;
    --surface: #FFFFFF;
    --surface-2: #FBF3E7;
    --ink: #1E0D01;
    --ink-soft: #3B2314;
    --ink-muted: #664D3B;
    --border: #EADBC5;
    --border-strong: #D9C3A3;
    --accent: #D94600;
    --accent-bright: #FC5800;
    --accent-soft: #FFF0E6;
    --accent-ink: #FFFFFF;
    --espresso: #1E0D01;
    --espresso-2: #2D1607;
    --espresso-ink: #FFFCF7;
    --green-bg: #E7F6EC;
    --green-fg: #14532D;
    --green-bd: #B6DEC2;
    --amber-bg: #FEF4D8;
    --amber-fg: #7C4403;
    --amber-bd: #ECD08B;
    --red-bg: #FDECEA;
    --red-fg: #8B1A1A;
    --red-bd: #EAB7B2;
    --blue-bg: #EBF2FE;
    --blue-fg: #1E3A8A;
    --blue-bd: #BDD2F6;
    --shadow-sm: 0 2px 10px rgba(30, 13, 1, 0.05);
    --shadow-md: 0 12px 32px rgba(30, 13, 1, 0.08);
    --shadow-lg: 0 22px 60px rgba(30, 13, 1, 0.14);
    --radius-sm: 10px;
    --radius: 18px;
    --radius-lg: 26px;
    --ease: cubic-bezier(0.22, 1, 0.36, 1);
    --font-display: "Segoe UI Variable Display", "Segoe UI", -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif;
    --font-sans: "Segoe UI Variable Text", "Segoe UI", -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif;
    --font-serif: Georgia, "Times New Roman", serif;
    --font-mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  }
  [data-theme="dark"] {
    --bg: #130B06;
    --bg-tint: #231309;
    --bg-cream: #1C1008;
    --surface: #1B110B;
    --surface-2: #26180F;
    --ink: #FFF6EB;
    --ink-soft: #EEDBC4;
    --ink-muted: #B89D84;
    --border: #3A2517;
    --border-strong: #533622;
    --accent: #FF7530;
    --accent-bright: #FF8848;
    --accent-soft: #311A0C;
    --accent-ink: #160902;
    --espresso: #FFF4E4;
    --espresso-2: #26150B;
    --espresso-ink: #1E0D01;
    --green-bg: #112A1B;
    --green-fg: #86EFAC;
    --green-bd: #1F5135;
    --amber-bg: #2D1F08;
    --amber-fg: #FCD34D;
    --amber-bd: #6B4911;
    --red-bg: #321413;
    --red-fg: #FCA5A5;
    --red-bd: #712B29;
    --blue-bg: #132240;
    --blue-fg: #93C5FD;
    --blue-bd: #244075;
    --shadow-sm: 0 2px 10px rgba(0, 0, 0, 0.25);
    --shadow-md: 0 14px 36px rgba(0, 0, 0, 0.35);
    --shadow-lg: 0 24px 64px rgba(0, 0, 0, 0.5);
  }

  * { box-sizing: border-box; }
  html { scroll-behavior: smooth; }
  body {
    margin: 0;
    padding: 0;
    background: var(--bg);
    color: var(--ink);
    font-family: var(--font-sans);
    font-size: 15px;
    line-height: 1.6;
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
    transition: background 0.35s var(--ease), color 0.35s var(--ease);
  }
  button, input, select, textarea { font: inherit; color: inherit; }
  button, summary, select, [role="tab"] { cursor: pointer; }
  button:focus-visible, input:focus-visible, select:focus-visible, textarea:focus-visible, [tabindex]:focus-visible {
    outline: 2px solid var(--accent-bright);
    outline-offset: 2px;
  }

  /* ---------- Ambient Floating Gradient Orbs ---------- */
  .ambient-wrap {
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;
    overflow: hidden;
  }
  .orb {
    position: absolute;
    border-radius: 50%;
    filter: blur(85px);
    opacity: 0.42;
    animation: floatOrb 18s ease-in-out infinite alternate;
  }
  [data-theme="dark"] .orb { opacity: 0.16; }
  .orb-1 { width: 520px; height: 520px; top: -160px; right: -120px; background: radial-gradient(circle, #FFD49A, #FF9E5E 65%, transparent); }
  .orb-2 { width: 420px; height: 420px; bottom: -120px; left: -100px; background: radial-gradient(circle, #FFE5BC, #FFC18E 70%, transparent); animation-delay: -6s; animation-duration: 22s; }
  @keyframes floatOrb {
    0% { transform: translate3d(0, 0, 0) scale(1); }
    50% { transform: translate3d(-28px, 34px, 0) scale(1.06); }
    100% { transform: translate3d(24px, -22px, 0) scale(0.97); }
  }

  /* ---------- Header & Sliding Tabs ---------- */
  .topbar {
    position: sticky;
    top: 0;
    z-index: 50;
    background: color-mix(in srgb, var(--bg) 82%, transparent);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border-bottom: 1px solid var(--border);
  }
  .topbar-inner {
    max-width: 1240px;
    margin: 0 auto;
    padding: 12px 22px;
    display: flex;
    align-items: center;
    gap: 14px;
    justify-content: space-between;
    flex-wrap: wrap;
  }
  .brand {
    display: flex;
    align-items: center;
    gap: 10px;
    font-weight: 600;
    letter-spacing: -0.02em;
    font-size: 16px;
  }
  .brand-mark {
    width: 34px; height: 34px;
    border-radius: 11px;
    background: linear-gradient(135deg, var(--accent-bright), #D94600);
    color: #fff;
    display: grid;
    place-items: center;
    font-weight: 700;
    font-size: 15px;
    box-shadow: 0 6px 18px rgba(252, 88, 0, 0.28);
  }
  .brand-sub { font-size: 11px; font-weight: 500; color: var(--ink-muted); letter-spacing: 0.04em; text-transform: uppercase; display: block; line-height: 1.1; }
  .top-actions { display: flex; gap: 8px; align-items: center; }

  .tab-strip-wrap {
    max-width: 1240px;
    margin: 0 auto;
    padding: 0 18px 10px;
    overflow-x: auto;
    scrollbar-width: none;
  }
  .tab-strip-wrap::-webkit-scrollbar { display: none; }
  .tabs {
    position: relative;
    display: inline-flex;
    align-items: center;
    gap: 2px;
    background: var(--surface-2);
    border: 1px solid var(--border);
    padding: 4px;
    border-radius: 999px;
    min-width: max-content;
  }
  .tab-indicator {
    position: absolute;
    top: 4px; left: 4px;
    height: calc(100% - 8px);
    background: var(--ink);
    border-radius: 999px;
    transition: transform 0.38s var(--ease), width 0.38s var(--ease);
    z-index: 0;
    pointer-events: none;
  }
  [data-theme="dark"] .tab-indicator { background: var(--accent); }
  .tab-btn {
    position: relative;
    z-index: 1;
    border: none;
    background: transparent;
    padding: 8px 15px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 500;
    color: var(--ink-muted);
    white-space: nowrap;
    transition: color 0.25s var(--ease);
    display: inline-flex;
    align-items: center;
    gap: 6px;
  }
  .tab-btn[aria-selected="true"] { color: var(--bg); }
  [data-theme="dark"] .tab-btn[aria-selected="true"] { color: #160902; font-weight: 600; }
  .tab-btn:hover:not([aria-selected="true"]) { color: var(--ink); }
  .tab-count {
    font-size: 11px;
    padding: 1px 7px;
    border-radius: 999px;
    background: color-mix(in srgb, currentColor 12%, transparent);
    font-variant-numeric: tabular-nums;
  }

  /* ---------- Buttons ---------- */
  .btn {
    border: 1px solid var(--border-strong);
    background: var(--surface);
    color: var(--ink);
    padding: 8px 14px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 500;
    display: inline-flex;
    align-items: center;
    gap: 7px;
    transition: transform 0.22s var(--ease), background 0.22s var(--ease), border-color 0.22s var(--ease), box-shadow 0.22s var(--ease);
  }
  .btn:hover { transform: translateY(-1px); border-color: var(--accent); box-shadow: var(--shadow-sm); }
  .btn:active { transform: translateY(0) scale(0.98); }
  .btn-primary {
    background: var(--accent);
    color: var(--accent-ink);
    border-color: var(--accent);
    box-shadow: 0 8px 22px rgba(217, 70, 0, 0.24);
  }
  .btn-primary:hover { background: var(--accent-bright); border-color: var(--accent-bright); box-shadow: 0 12px 26px rgba(252, 88, 0, 0.32); }
  .btn-dark {
    background: var(--espresso);
    color: var(--espresso-ink);
    border-color: var(--espresso);
  }
  .btn-sm { padding: 5px 12px; font-size: 12px; }
  .btn-active { background: var(--accent-soft); border-color: var(--accent); color: var(--accent); }

  /* ---------- Main Layout & Animations ---------- */
  main {
    position: relative;
    z-index: 1;
    max-width: 1240px;
    margin: 0 auto;
    padding: 26px 22px 80px;
  }
  .panel { display: none; }
  .panel.active {
    display: block;
    animation: panelEnter 0.48s var(--ease) both;
  }
  @keyframes panelEnter {
    from { opacity: 0; transform: translateY(14px); }
    to { opacity: 1; transform: translateY(0); }
  }
  .reveal {
    opacity: 0;
    transform: translateY(20px);
    transition: opacity 0.65s var(--ease), transform 0.65s var(--ease);
  }
  .reveal.in { opacity: 1; transform: translateY(0); }

  /* ---------- Hero (Ample-Inspired Warm Editorial) ---------- */
  .hero {
    position: relative;
    border-radius: var(--radius-lg);
    background: linear-gradient(135deg, var(--bg-tint) 0%, var(--bg-cream) 55%, var(--surface) 100%);
    border: 1px solid var(--border);
    padding: 40px 42px;
    overflow: hidden;
    box-shadow: var(--shadow-md);
    display: grid;
    grid-template-columns: 1.45fr 0.85fr;
    gap: 32px;
    align-items: center;
  }
  .hero-kicker {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--accent);
    background: color-mix(in srgb, var(--surface) 78%, transparent);
    border: 1px solid var(--border);
    padding: 5px 12px;
    border-radius: 999px;
    margin-bottom: 16px;
  }
  .hero-dot { width: 7px; height: 7px; border-radius: 50%; background: var(--accent-bright); animation: pulseDot 2s ease-in-out infinite; }
  @keyframes pulseDot {
    0%, 100% { transform: scale(1); opacity: 1; }
    50% { transform: scale(1.4); opacity: 0.55; }
  }
  .hero h1 {
    font-family: var(--font-display);
    font-size: clamp(26px, 3.2vw, 40px);
    font-weight: 300;
    line-height: 1.15;
    letter-spacing: -0.028em;
    margin: 0 0 14px;
    color: var(--ink);
  }
  .hero-meta { font-size: 14px; color: var(--ink-muted); margin: 0 0 22px; }
  .hero-meta strong { color: var(--ink); font-weight: 600; }
  .hero-ctas { display: flex; flex-wrap: wrap; gap: 10px; }

  .hero-stats-card {
    background: var(--espresso);
    color: var(--espresso-ink);
    border-radius: var(--radius);
    padding: 24px;
    display: flex;
    flex-direction: column;
    gap: 18px;
    box-shadow: var(--shadow-lg);
  }
  [data-theme="dark"] .hero-stats-card { background: #26150B; color: #FFF6EB; border: 1px solid var(--border-strong); }
  .ring-row { display: flex; align-items: center; gap: 16px; }
  .ring-wrap { position: relative; width: 76px; height: 76px; flex-shrink: 0; }
  .ring-wrap svg { width: 76px; height: 76px; transform: rotate(-90deg); }
  .ring-bg { fill: none; stroke: rgba(255,255,255,0.16); stroke-width: 7; }
  .ring-fg { fill: none; stroke: var(--accent-bright); stroke-width: 7; stroke-linecap: round; transition: stroke-dashoffset 1s var(--ease); }
  .ring-label {
    position: absolute; inset: 0; display: grid; place-items: center;
    font-size: 17px; font-weight: 700; font-variant-numeric: tabular-nums;
  }
  .stat-mini-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 10px;
  }
  .stat-mini {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 12px;
    padding: 10px 12px;
  }
  .stat-mini-num { font-size: 22px; font-weight: 400; letter-spacing: -0.02em; font-variant-numeric: tabular-nums; line-height: 1.1; }
  .stat-mini-lbl { font-size: 11px; opacity: 0.72; margin-top: 3px; }

  /* ---------- Cards & Section Headers ---------- */
  .section-head {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    gap: 16px;
    margin: 28px 0 14px;
    flex-wrap: wrap;
  }
  .section-head h2 {
    font-family: var(--font-display);
    font-size: 24px;
    font-weight: 300;
    letter-spacing: -0.02em;
    margin: 0;
  }
  .section-kicker {
    font-size: 11px; font-weight: 700; letter-spacing: 0.1em;
    text-transform: uppercase; color: var(--accent); margin-bottom: 4px;
  }
  .card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 22px;
    box-shadow: var(--shadow-sm);
    transition: transform 0.28s var(--ease), box-shadow 0.28s var(--ease), border-color 0.28s var(--ease);
  }
  .card-hover:hover { transform: translateY(-3px); box-shadow: var(--shadow-md); border-color: var(--border-strong); }
  .grid-2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; }
  .grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }

  /* ---------- Pills / Badges ---------- */
  .pill {
    display: inline-flex; align-items: center; gap: 5px;
    padding: 3px 10px; border-radius: 999px; font-size: 11px; font-weight: 600;
    border: 1px solid transparent; letter-spacing: 0.01em;
  }
  .pill-hijau, .pill-strong { background: var(--green-bg); color: var(--green-fg); border-color: var(--green-bd); }
  .pill-kuning, .pill-warn { background: var(--amber-bg); color: var(--amber-fg); border-color: var(--amber-bd); }
  .pill-merah, .pill-gap { background: var(--red-bg); color: var(--red-fg); border-color: var(--red-bd); }
  .pill-biru, .pill-info { background: var(--blue-bg); color: var(--blue-fg); border-color: var(--blue-bd); }
  .pill-neutral { background: var(--surface-2); color: var(--ink-muted); border-color: var(--border); }

  /* ---------- Blind Pitch ---------- */
  .pitch-box {
    background: linear-gradient(120deg, var(--bg-cream), var(--surface));
    border: 1px solid var(--border);
    border-left: 4px solid var(--accent-bright);
    border-radius: var(--radius);
    padding: 22px 26px;
  }
  .pitch-text { font-family: var(--font-serif); font-size: 17px; line-height: 1.72; color: var(--ink); margin: 8px 0 0; }

  /* ---------- Tables ---------- */
  .table-wrap { overflow-x: auto; border-radius: var(--radius); border: 1px solid var(--border); background: var(--surface); }
  table { width: 100%; border-collapse: collapse; font-size: 13.5px; }
  th {
    text-align: left; font-size: 11px; letter-spacing: 0.08em; text-transform: uppercase;
    padding: 12px 14px; background: var(--surface-2); color: var(--ink-muted);
    border-bottom: 1px solid var(--border); font-weight: 700;
  }
  td { padding: 12px 14px; border-bottom: 1px solid var(--border); vertical-align: top; }
  tr:last-child td { border-bottom: none; }
  tbody tr { transition: background 0.18s; }
  tbody tr:hover { background: color-mix(in srgb, var(--bg-tint) 35%, transparent); }

  /* ---------- SIMULASI PAPARAN (Dedicated Rehearsal Studio) ---------- */
  .sim-layout {
    display: grid;
    grid-template-columns: 1.35fr 0.65fr;
    gap: 18px;
    align-items: start;
  }
  .sim-stage {
    background: linear-gradient(145deg, #1E0D01 0%, #311707 100%);
    color: #FFFCF7;
    border-radius: var(--radius-lg);
    padding: 32px;
    box-shadow: var(--shadow-lg);
    min-height: 360px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    position: relative;
    overflow: hidden;
  }
  .sim-stage::after {
    content: "";
    position: absolute; width: 280px; height: 280px; right: -80px; bottom: -100px;
    background: radial-gradient(circle, rgba(252,88,0,0.35), transparent 70%);
    pointer-events: none;
  }
  .sim-code { font-size: 12px; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; color: #FF9C66; }
  .sim-title { font-family: var(--font-display); font-size: clamp(22px, 2.5vw, 30px); font-weight: 300; line-height: 1.22; letter-spacing: -0.02em; margin: 10px 0 18px; }
  .sim-bullets { list-style: none; padding: 0; margin: 0 0 22px; display: flex; flex-direction: column; gap: 10px; }
  .sim-bullets li {
    display: flex; gap: 10px; align-items: flex-start; font-size: 14.5px; color: rgba(255,252,247,0.9);
  }
  .sim-bullets li::before {
    content: ""; width: 8px; height: 8px; border-radius: 50%; background: var(--accent-bright); margin-top: 8px; flex-shrink: 0;
  }
  .sim-progress-track { width: 100%; height: 6px; background: rgba(255,255,255,0.14); border-radius: 999px; overflow: hidden; }
  .sim-progress-fill { height: 100%; background: linear-gradient(90deg, #FF9C66, #FC5800); border-radius: 999px; transition: width 0.5s var(--ease); }

  .sim-controls-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius-lg);
    padding: 24px;
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    gap: 14px;
    box-shadow: var(--shadow-md);
  }
  .sim-ring-box { position: relative; width: 168px; height: 168px; }
  .sim-ring-box svg { width: 168px; height: 168px; transform: rotate(-90deg); }
  .sim-ring-bg { fill: none; stroke: var(--surface-2); stroke-width: 10; }
  .sim-ring-fg { fill: none; stroke: var(--accent-bright); stroke-width: 10; stroke-linecap: round; transition: stroke-dashoffset 0.45s linear, stroke 0.3s; }
  .sim-ring-center {
    position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center;
  }
  .sim-clock { font-size: 36px; font-weight: 300; letter-spacing: -0.03em; font-variant-numeric: tabular-nums; line-height: 1; }
  .sim-clock-sub { font-size: 11px; color: var(--ink-muted); margin-top: 5px; font-variant-numeric: tabular-nums; }

  .sim-strip {
    display: flex; gap: 6px; overflow-x: auto; padding: 12px 2px 4px; scrollbar-width: thin;
  }
  .sim-dot-btn {
    min-width: 44px; padding: 6px 12px; border-radius: 10px;
    border: 1px solid var(--border); background: var(--surface);
    font-size: 12px; font-weight: 600; color: var(--ink-muted);
    white-space: nowrap; flex-shrink: 0;
    transition: all 0.22s var(--ease);
  }
  .sim-dot-btn.active { background: var(--accent); color: #fff; border-color: var(--accent); transform: translateY(-2px); }
  .sim-dot-btn.done { background: var(--green-bg); color: var(--green-fg); border-color: var(--green-bd); }
  .script-box {
    background: var(--surface-2); border: 1px solid var(--border); border-radius: var(--radius);
    padding: 18px 22px; margin-top: 14px; font-family: var(--font-serif); font-size: 16px; line-height: 1.75;
    transition: all 0.3s var(--ease);
  }

  /* ---------- Filters & Search ---------- */
  .toolbar {
    display: flex; flex-wrap: wrap; gap: 10px; align-items: center;
    background: var(--surface); border: 1px solid var(--border);
    padding: 14px 16px; border-radius: var(--radius); margin-bottom: 18px;
    box-shadow: var(--shadow-sm);
  }
  .toolbar input[type="search"] {
    flex: 1; min-width: 220px; padding: 8px 14px; border-radius: 999px;
    border: 1px solid var(--border-strong); background: var(--bg); font-size: 13.5px;
  }
  .toolbar select {
    padding: 8px 12px; border-radius: 999px; border: 1px solid var(--border-strong); background: var(--bg); font-size: 13px;
  }

  /* ---------- Q&A Cards (Rich Learning Presentation) ---------- */
  .qa-list { display: flex; flex-direction: column; gap: 14px; }
  .qa-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 20px 22px;
    box-shadow: var(--shadow-sm);
    transition: border-color 0.25s var(--ease), box-shadow 0.25s var(--ease), transform 0.25s var(--ease);
    position: relative;
  }
  .qa-card:hover { border-color: var(--border-strong); box-shadow: var(--shadow-md); }
  .qa-card.mastered { border-left: 4px solid #16A34A; }
  .qa-card.review { border-left: 4px solid var(--accent-bright); }
  .qa-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 12px; flex-wrap: wrap; }
  .qa-tags { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
  .qa-q {
    font-family: var(--font-display);
    font-size: 18px; font-weight: 500; line-height: 1.38;
    margin: 12px 0 12px; color: var(--ink); letter-spacing: -0.01em;
  }
  .ans-block {
    background: var(--bg-cream);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 14px 18px;
    margin-bottom: 10px;
  }
  .ans-lbl {
    font-size: 10.5px; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase;
    color: var(--accent); margin-bottom: 6px; display: block;
  }
  .ans-text { margin: 0; font-size: 14.5px; line-height: 1.68; color: var(--ink-soft); }

  details.deep-box {
    border: 1px solid var(--border); border-radius: 14px; background: var(--surface);
    margin-top: 10px; overflow: hidden;
  }
  details.deep-box summary {
    padding: 10px 16px; font-size: 13px; font-weight: 600; color: var(--ink);
    list-style: none; display: flex; justify-content: space-between; align-items: center;
    background: var(--surface-2); transition: background 0.2s;
  }
  details.deep-box summary::-webkit-details-marker { display: none; }
  details.deep-box summary::after { content: "+"; font-size: 16px; font-weight: 400; color: var(--accent); transition: transform 0.25s var(--ease); }
  details.deep-box[open] summary::after { transform: rotate(45deg); }
  .deep-body { padding: 14px 16px; font-size: 14px; line-height: 1.68; color: var(--ink-soft); animation: panelEnter 0.28s var(--ease); }

  .fu-box {
    margin-top: 10px;
    border-radius: 14px;
    background: var(--amber-bg);
    border: 1px solid var(--amber-bd);
    padding: 12px 16px;
  }
  .fu-q { font-size: 13.5px; font-weight: 600; color: var(--amber-fg); margin: 0 0 6px; }
  .fu-a { font-size: 13.5px; line-height: 1.62; color: var(--ink-soft); margin: 0; }

  .qa-foot {
    margin-top: 12px; padding-top: 10px; border-top: 1px dashed var(--border);
    display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;
    font-size: 12px; color: var(--ink-muted);
  }

  /* ---------- 3D Flashcard Mode ---------- */
  .flash-stage { perspective: 1400px; max-width: 780px; margin: 18px auto; }
  .flash-card {
    position: relative; width: 100%; min-height: 360px;
    transform-style: preserve-3d;
    transition: transform 0.65s var(--ease);
    cursor: pointer;
  }
  .flash-card.flipped { transform: rotateY(180deg); }
  .flash-face {
    position: absolute; inset: 0; backface-visibility: hidden; -webkit-backface-visibility: hidden;
    border-radius: var(--radius-lg); padding: 34px; border: 1px solid var(--border);
    box-shadow: var(--shadow-lg); display: flex; flex-direction: column; justify-content: space-between;
    overflow-y: auto;
  }
  .flash-front {
    background: linear-gradient(145deg, var(--bg-tint), var(--surface));
    color: var(--ink);
  }
  .flash-back {
    background: var(--espresso);
    color: var(--espresso-ink);
    transform: rotateY(180deg);
  }
  [data-theme="dark"] .flash-back { background: #26150B; color: #FFF6EB; border-color: var(--border-strong); }
  .flash-q { font-family: var(--font-display); font-size: 24px; font-weight: 300; line-height: 1.3; letter-spacing: -0.02em; margin: 16px 0; }
  .flash-controls { display: flex; justify-content: center; flex-wrap: wrap; gap: 10px; margin-top: 14px; }

  /* ---------- Lecturer Portrait Cards ---------- */
  .dosen-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
  .dosen-card {
    background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius-lg);
    overflow: hidden; box-shadow: var(--shadow-sm); display: flex; flex-direction: column;
    transition: transform 0.35s var(--ease), box-shadow 0.35s var(--ease), border-color 0.35s var(--ease);
  }
  .dosen-card:hover { transform: translateY(-5px); box-shadow: var(--shadow-lg); border-color: var(--accent); }
  .dosen-hero {
    background: linear-gradient(145deg, #1E0D01 0%, #3A1C0A 100%);
    padding: 24px 22px 20px; color: #FFFCF7; display: flex; gap: 16px; align-items: center;
  }
  .dosen-photo-wrap {
    width: 82px; height: 96px; border-radius: 16px; overflow: hidden; flex-shrink: 0;
    border: 2px solid rgba(255, 196, 128, 0.55); box-shadow: 0 10px 24px rgba(0,0,0,0.35);
    background: linear-gradient(135deg, #FC5800, #8B3400);
    display: grid; place-items: center; font-size: 26px; font-weight: 600; color: #fff;
  }
  .dosen-photo-wrap img { width: 100%; height: 100%; object-fit: cover; object-position: center top; display: block; }
  .dosen-role { font-size: 10.5px; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; color: #FFA26E; margin-bottom: 4px; }
  .dosen-name { font-size: 16px; font-weight: 600; line-height: 1.25; margin: 0 0 4px; }
  .dosen-unit { font-size: 12px; opacity: 0.78; line-height: 1.35; }
  .dosen-body { padding: 18px 20px 22px; display: flex; flex-direction: column; gap: 12px; font-size: 13.5px; }
  .dosen-sub { font-size: 10.5px; font-weight: 700; letter-spacing: 0.09em; text-transform: uppercase; color: var(--accent); margin-bottom: 4px; }
  .dosen-body ul { margin: 0; padding-left: 17px; display: flex; flex-direction: column; gap: 5px; }
  .chip-row { display: flex; flex-wrap: wrap; gap: 5px; }
  .chip { font-size: 11px; padding: 3px 9px; border-radius: 999px; background: var(--surface-2); border: 1px solid var(--border); color: var(--ink-soft); }

  /* ---------- Kamus Utuh Pra-Sempro (Read Mode + Flashcard 3D + Provenance) ---------- */
  .gloss-toolbar {
    display: flex; flex-direction: column; gap: 10px;
    background: var(--surface); border: 1px solid var(--border);
    padding: 14px 16px; border-radius: var(--radius); margin-bottom: 16px;
    box-shadow: var(--shadow-sm);
  }
  .gloss-toolbar-row { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }
  .gloss-search {
    flex: 1; min-width: 210px; padding: 8px 14px; border-radius: 999px;
    border: 1px solid var(--border-strong); background: var(--bg); font-size: 13.5px;
  }
  .gloss-cat-row { display: flex; flex-wrap: wrap; gap: 6px; }
  .gloss-cat-btn {
    border: 1px solid var(--border); background: var(--surface-2); color: var(--ink-muted);
    padding: 5px 12px; border-radius: 999px; font-size: 12px; font-weight: 500;
    transition: all 0.2s var(--ease);
  }
  .gloss-cat-btn.active { background: var(--ink); color: var(--bg); border-color: var(--ink); }
  [data-theme="dark"] .gloss-cat-btn.active { background: var(--accent); color: #160902; border-color: var(--accent); }
  .gloss-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(310px, 1fr)); gap: 14px; }
  .gloss-read-card {
    background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
    padding: 18px 20px; display: flex; flex-direction: column; gap: 10px;
    box-shadow: var(--shadow-sm); transition: border-color 0.22s var(--ease), box-shadow 0.22s var(--ease);
  }
  .gloss-read-card:hover { border-color: var(--border-strong); box-shadow: var(--shadow-md); }
  .gloss-read-card.done { border-left: 4px solid #16A34A; }
  .gloss-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; }
  .gloss-term { font-size: 17px; font-weight: 650; line-height: 1.28; letter-spacing: -0.015em; color: var(--ink); }
  .gloss-pron { font-size: 11.5px; color: var(--ink-muted); font-style: italic; margin-top: 2px; }
  .gloss-sec-lbl {
    font-size: 10px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase;
    color: var(--accent); margin-bottom: 2px;
  }
  .gloss-def { font-size: 13.8px; line-height: 1.56; color: var(--ink-soft); }
  .gloss-analogy {
    background: var(--bg-cream); border: 1px solid var(--border); border-left: 3px solid var(--accent-bright);
    border-radius: 10px; padding: 9px 12px; font-size: 13px; line-height: 1.5; color: var(--ink-soft);
  }
  .gloss-why { font-size: 12.6px; line-height: 1.48; color: var(--ink-muted); }
  .gloss-src-box {
    background: color-mix(in srgb, var(--surface-2) 82%, #002060 4%);
    border: 1px solid var(--border); border-radius: 10px; padding: 8px 10px;
    font-size: 11.8px; line-height: 1.44; display: flex; flex-direction: column; gap: 5px;
  }
  .gloss-prop-loc { font-weight: 700; color: #002060; font-size: 11.3px; }
  [data-theme="dark"] .gloss-prop-loc { color: #93C5FD; }
  .gloss-src-item { border-left: 2.5px solid #0F766E; padding-left: 7px; color: var(--ink-soft); }
  .gloss-src-item.sum { border-left-color: #B45309; }
  .gloss-src-item.unv { border-left-color: #94A3B8; }
  .gloss-badge-ok { color: #0F766E; font-weight: 700; }
  .gloss-badge-sum { color: #B45309; font-weight: 700; }
  [data-theme="dark"] .gloss-badge-ok { color: #5EEAD4; }
  [data-theme="dark"] .gloss-badge-sum { color: #FCD34D; }
  .gloss-src-file { font-size: 10.8px; color: var(--ink-muted); word-break: break-word; }
  .gloss-src-snip { font-family: var(--font-serif); font-size: 11.3px; color: var(--ink-muted); font-style: italic; margin-top: 1px; line-height: 1.48; }
  .gloss-foot {
    display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap;
    border-top: 1px dashed var(--border); padding-top: 8px; margin-top: auto; font-size: 11.5px; color: var(--ink-muted);
  }
  .gloss-grid.flash-mode { grid-template-columns: repeat(auto-fill, minmax(275px, 1fr)); }
  .gloss-grid.flash-mode .gloss-card { perspective: 1000px; height: 278px; cursor: pointer; }
  .gloss-inner { position: relative; width: 100%; height: 100%; transform-style: preserve-3d; transition: transform 0.55s var(--ease); }
  .gloss-card.flipped .gloss-inner { transform: rotateY(180deg); }
  .gloss-face {
    position: absolute; inset: 0; backface-visibility: hidden; -webkit-backface-visibility: hidden;
    border-radius: var(--radius); padding: 18px; border: 1px solid var(--border);
    display: flex; flex-direction: column; justify-content: space-between; overflow-y: auto;
  }
  .gloss-front { background: linear-gradient(145deg, var(--surface), var(--bg-cream)); }
  .gloss-back { background: var(--espresso); color: var(--espresso-ink); transform: rotateY(180deg); font-size: 12.6px; line-height: 1.48; }
  [data-theme="dark"] .gloss-back { background: #2A170C; color: #FFF6EB; border-color: var(--border-strong); }
  .sim-preview-img { width: 100%; border-radius: 14px; display: block; box-shadow: 0 12px 30px rgba(0,0,0,0.35); margin-bottom: 14px; }
  .sched-card {
    background: linear-gradient(120deg, var(--surface), var(--bg-cream));
    border: 1px solid var(--border); border-left: 4px solid #002060;
    border-radius: var(--radius); padding: 18px 22px; margin-top: 18px;
    display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px 18px;
    font-size: 13.5px;
  }
  [data-theme="dark"] .sched-card { border-left-color: #93C5FD; }

  /* ---------- Responsive ---------- */
  @media (max-width: 980px) {
    .hero { grid-template-columns: 1fr; padding: 28px 24px; }
    .sim-layout { grid-template-columns: 1fr; }
    .dosen-grid { grid-template-columns: 1fr; }
    .grid-3 { grid-template-columns: 1fr; }
  }
  @media (max-width: 680px) {
    .grid-2 { grid-template-columns: 1fr; }
    main { padding: 18px 14px 64px; }
    .flash-face { padding: 22px; }
  }
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }
    .orb { display: none; }
  }
  .studio-footer {
    max-width: 1180px;
    margin: 36px auto 0;
    padding: 18px 20px 34px;
    border-top: 1px solid var(--border);
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 8px 18px;
    font-size: 12.5px;
    color: var(--ink-muted);
  }
  .studio-footer a {
    color: var(--accent);
    text-decoration: underline;
    text-underline-offset: 2px;
    font-weight: 600;
  }
  @media print {
    .topbar, .ambient-wrap, .no-print, .hero-ctas, .toolbar, .flash-controls, .sim-controls-card, .sim-strip { display: none !important; }
    .panel { display: block !important; page-break-after: always; }
    .reveal { opacity: 1 !important; transform: none !important; }
    body { background: #fff !important; color: #000 !important; font-size: 11px; }
    .card, .qa-card, .dosen-card, .hero { box-shadow: none !important; border: 1px solid #ccc !important; break-inside: avoid; }
    details.deep-box { border: 1px solid #ddd !important; }
    details.deep-box > div { display: block !important; }
  }
</style>
</head>
<body>
<div class="ambient-wrap" aria-hidden="true">
  <div class="orb orb-1"></div>
  <div class="orb orb-2"></div>
</div>

<header class="topbar">
  <div class="topbar-inner">
    <div class="brand">
      <div class="brand-mark">S</div>
      <div>
        <span>Sempro Defense Studio</span>
        <span class="brand-sub" id="brandSub">PKN STAN · Offline Companion</span>
      </div>
    </div>
    <div class="top-actions no-print">
      <button class="btn btn-sm" id="btnTheme" title="Ganti tema terang/gelap">Mode Gelap</button>
      <button class="btn btn-sm btn-dark" onclick="window.print()">Cetak PDF</button>
    </div>
  </div>
  <div class="tab-strip-wrap no-print">
    <nav class="tabs" role="tablist" id="tabBar">
      <div class="tab-indicator" id="tabIndicator"></div>
      <button class="tab-btn" role="tab" data-tab="ringkasan" aria-selected="true">Ringkasan</button>
      <button class="tab-btn" role="tab" data-tab="simulasi" aria-selected="false">Simulasi <span class="tab-count" id="cntMin">20'</span></button>
      <button class="tab-btn" role="tab" data-tab="qa" aria-selected="false">Bank Q&amp;A <span class="tab-count" id="cntQA">0</span></button>
      <button class="tab-btn" role="tab" data-tab="arsip" aria-selected="false">Pola Arsip <span class="tab-count" id="cntArsip">90</span></button>
      <button class="tab-btn" role="tab" data-tab="dosen" aria-selected="false">Panel Dosen</button>
      <button class="tab-btn" role="tab" data-tab="bukti" aria-selected="false">Bukti &amp; Kamus</button>
      <button class="tab-btn" role="tab" data-tab="revisi" aria-selected="false">Revisi</button>
    </nav>
  </div>
</header>

<main>
  <!-- TAB 1: RINGKASAN -->
  <section id="tab-ringkasan" class="panel active" role="tabpanel">
    <div class="hero">
      <div>
        <div class="hero-kicker"><span class="hero-dot"></span><span id="heroProgram">Seminar Proposal</span></div>
        <h1 id="heroTitle">Judul Proposal</h1>
        <p class="hero-meta" id="heroMeta"></p>
        <div class="hero-ctas">
          <button class="btn btn-primary" onclick="switchTab('simulasi')">Mulai Simulasi Paparan</button>
          <button class="btn" onclick="switchTab('qa')">Pelajari Bank Q&amp;A</button>
          <button class="btn" onclick="switchTab('dosen')">Kenali Panel Dosen</button>
        </div>
      </div>
      <div class="hero-stats-card">
        <div class="ring-row">
          <div class="ring-wrap">
            <svg viewBox="0 0 80 80"><circle class="ring-bg" cx="40" cy="40" r="34"></circle><circle class="ring-fg" id="masteryRing" cx="40" cy="40" r="34" stroke-dasharray="213.6" stroke-dashoffset="213.6"></circle></svg>
            <div class="ring-label" id="masteryPct">0%</div>
          </div>
          <div>
            <div style="font-size:12px;opacity:.7;text-transform:uppercase;letter-spacing:.08em;font-weight:700">Progres Latihan</div>
            <div style="font-size:15px;font-weight:500;margin-top:2px" id="masterySub">0 dari 0 pertanyaan dikuasai</div>
          </div>
        </div>
        <div class="stat-mini-grid">
          <div class="stat-mini"><div class="stat-mini-num" data-count="0" id="stQA">0</div><div class="stat-mini-lbl">Q&amp;A Inti Lengkap</div></div>
          <div class="stat-mini"><div class="stat-mini-num" data-count="0" id="stArsip">0</div><div class="stat-mini-lbl">Pola Bank + Jawaban</div></div>
          <div class="stat-mini"><div class="stat-mini-num" id="stMin">20'</div><div class="stat-mini-lbl">Target Paparan</div></div>
          <div class="stat-mini"><div class="stat-mini-num" data-count="0" id="stVault">0</div><div class="stat-mini-lbl">Bukti Kutipan PDF</div></div>
        </div>
      </div>
    </div>

    <div id="schedWrap"></div>

    <div class="section-head reveal">
      <div><div class="section-kicker">Latihan Pembuka</div><h2>Blind Pitch 60 Detik</h2></div>
      <button class="btn btn-sm" id="btnPitchTimer">Hitung Mundur 60 dtk</button>
    </div>
    <div class="pitch-box reveal">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap">
        <span class="pill pill-neutral">Ucapkan tanpa membaca slide</span>
        <span id="pitchClock" style="font-family:var(--font-mono);font-size:14px;font-weight:700;color:var(--accent)">01:00</span>
      </div>
      <p class="pitch-text" id="pitchText"></p>
    </div>

    <div class="section-head reveal">
      <div><div class="section-kicker">Koherensi Proposal</div><h2>Matriks Benang Merah (RM ↔ Tujuan ↔ Metode)</h2></div>
    </div>
    <div class="table-wrap reveal">
      <table>
        <thead><tr><th>RM</th><th>Rumusan Masalah</th><th>Tujuan</th><th>Variabel / Data</th><th>Metode &amp; Output</th></tr></thead>
        <tbody id="gtBody"></tbody>
      </table>
    </div>

    <div class="section-head reveal">
      <div><div class="section-kicker">Pembelaan Metodologis</div><h2>Mengapa Metode Ini, Bukan Alternatif Lain?</h2></div>
    </div>
    <div class="grid-2 reveal" id="methodAltGrid"></div>

    <div class="section-head reveal">
      <div><div class="section-kicker">Batas Studi</div><h2>Scope In &amp; Scope Out</h2></div>
    </div>
    <div class="grid-2 reveal">
      <div class="card"><div class="section-kicker" style="color:var(--green-fg)">Termasuk (Scope In)</div><ul id="scopeInList" style="margin:8px 0 0;padding-left:18px"></ul></div>
      <div class="card"><div class="section-kicker" style="color:var(--red-fg)">Di Luar Cakupan (Scope Out)</div><ul id="scopeOutList" style="margin:8px 0 0;padding-left:18px"></ul></div>
    </div>

    <div class="section-head reveal">
      <div><div class="section-kicker">Khusus Mahasiswa (Tidak Ditampilkan di Slide)</div><h2>Catatan Kesiapan Internal</h2></div>
    </div>
    <details class="deep-box reveal">
      <summary>Buka ringkasan internal &amp; daftar pengingat pra-Bab IV</summary>
      <div class="deep-body">
        <p id="internalNotes" style="margin-top:0"></p>
        <ul id="internalReminders" style="padding-left:18px;margin-bottom:0"></ul>
      </div>
    </details>
  </section>

  <!-- TAB 2: SIMULASI PAPARAN -->
  <section id="tab-simulasi" class="panel" role="tabpanel">
    <div class="section-head" style="margin-top:0">
      <div><div class="section-kicker">Sinkron Dengan Deck Presentasi</div><h2>Simulasi Paparan Sempro</h2></div>
      <div style="display:flex;gap:8px;flex-wrap:wrap">
        <button class="btn btn-sm" id="btnToggleScript">Sembunyikan Skrip (Mode Hafal)</button>
        <span class="pill pill-info" id="simPaceBadge">Siap mulai</span>
      </div>
    </div>
    <div class="sim-layout">
      <div>
        <div class="sim-stage" id="simStage">
          <div>
            <div style="display:flex;justify-content:space-between;align-items:center;gap:10px">
              <span class="sim-code" id="simCode">SLIDE 01</span>
              <span style="font-size:12px;opacity:.75" id="simSection">Pembuka</span>
            </div>
            <h3 class="sim-title" id="simTitle">Memuat slide...</h3>
            <ul class="sim-bullets" id="simBullets"></ul>
          </div>
          <div>
            <div style="display:flex;justify-content:space-between;font-size:12px;opacity:.75;margin-bottom:6px">
              <span id="simNextCue">Berikutnya: -</span>
              <span id="simGlobalTxt">00:00 / 20:00</span>
            </div>
            <div class="sim-progress-track"><div class="sim-progress-fill" id="simGlobalBar" style="width:0%"></div></div>
          </div>
        </div>
        <div class="script-box" id="simScriptBox">
          <span class="ans-lbl">Naskah Tutur Oral (Pacing Sesuai Speaker Notes Slide)</span>
          <div id="simScript"></div>
        </div>
      </div>

      <div class="sim-controls-card">
        <div class="section-kicker">Timer Slide Saat Ini</div>
        <div class="sim-ring-box">
          <svg viewBox="0 0 176 176"><circle class="sim-ring-bg" cx="88" cy="88" r="78"></circle><circle class="sim-ring-fg" id="simRingFg" cx="88" cy="88" r="78" stroke-dasharray="490.1" stroke-dashoffset="0"></circle></svg>
          <div class="sim-ring-center">
            <div class="sim-clock" id="simSlideClock">01:00</div>
            <div class="sim-clock-sub" id="simTargetLbl">Target 01:00</div>
          </div>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;justify-content:center">
          <button class="btn" id="btnSimPrev">← Sebelum</button>
          <button class="btn btn-primary" id="btnSimPlay">Mulai</button>
          <button class="btn" id="btnSimNext">Lanjut →</button>
        </div>
        <button class="btn btn-sm" id="btnSimReset">Reset Seluruh Simulasi</button>
        <p style="font-size:12px;color:var(--ink-muted);margin:4px 0 0">Pintasan keyboard: <strong>← / →</strong> pindah slide, <strong>Spasi</strong> mulai/jeda timer.</p>
      </div>
    </div>
    <div class="sim-strip" id="simStrip"></div>
  </section>

  <!-- TAB 3: BANK Q&A INTI -->
  <section id="tab-qa" class="panel" role="tabpanel">
    <div class="section-head" style="margin-top:0">
      <div><div class="section-kicker">Pertanyaan Spesifik Proposalmu</div><h2 id="qaHeading">Bank Q&amp;A Inti</h2></div>
      <div style="display:flex;gap:8px;flex-wrap:wrap">
        <button class="btn btn-sm btn-active" id="modeListBtn">Mode Baca</button>
        <button class="btn btn-sm" id="modeFlashBtn">Flashcard 3D</button>
        <button class="btn btn-sm" id="modeMockBtn">Mock-Sidang Acak</button>
      </div>
    </div>

    <div class="toolbar no-print">
      <input type="search" id="qaSearch" placeholder="Cari pertanyaan, konsep, rumus, atau nama penulis...">
      <select id="qaDiff"><option value="">Semua Level</option><option value="hijau">Hijau (Standar)</option><option value="kuning">Kuning (Kritis)</option><option value="merah">Merah (Killer)</option></select>
      <select id="qaSec"><option value="">Semua Bab</option></select>
      <select id="qaStatus"><option value="">Semua Progres</option><option value="mastered">Dikuasai</option><option value="review">Perlu Latihan</option><option value="unseen">Belum Ditandai</option></select>
    </div>

    <div id="qaListView" class="qa-list"></div>

    <div id="qaFlashView" style="display:none">
      <div style="text-align:center;font-size:13px;color:var(--ink-muted)" id="flashCounter">1 / 1</div>
      <div class="flash-stage">
        <div class="flash-card" id="flashCard">
          <div class="flash-face flash-front">
            <div class="qa-tags" id="flashTags"></div>
            <div class="flash-q" id="flashQ">Pertanyaan</div>
            <div style="font-size:12.5px;color:var(--ink-muted)">Klik kartu atau tekan <strong>Spasi</strong> untuk melihat jawaban lengkap &amp; follow-up</div>
          </div>
          <div class="flash-face flash-back">
            <div>
              <span class="ans-lbl" style="color:#FFA26E">Jawaban Tutur</span>
              <p id="flashA" style="font-size:14.5px;line-height:1.65;margin:0 0 12px"></p>
              <div style="background:rgba(255,255,255,0.08);border-radius:12px;padding:12px 14px;font-size:13px">
                <strong style="color:#FCD34D;display:block;margin-bottom:4px" id="flashFUQ">Follow-up:</strong>
                <span id="flashFUA" style="opacity:.9"></span>
              </div>
            </div>
            <div style="font-size:11.5px;opacity:.7;margin-top:12px" id="flashAnchor"></div>
          </div>
        </div>
      </div>
      <div class="flash-controls">
        <button class="btn" id="flashPrev">← Sebelum</button>
        <button class="btn" id="flashShuffle">Acak (Mock)</button>
        <button class="btn btn-sm" id="flashMarkReview" style="border-color:var(--accent);color:var(--accent)">Perlu Latihan</button>
        <button class="btn btn-sm btn-primary" id="flashMarkDone">Sudah Dikuasai</button>
        <button class="btn" id="flashNext">Lanjut →</button>
      </div>
    </div>
  </section>

  <!-- TAB 4: POLA ARSIP (72 + 18) -->
  <section id="tab-arsip" class="panel" role="tabpanel">
    <div class="section-head" style="margin-top:0">
      <div><div class="section-kicker">Bank Universal Teranonimisasi</div><h2>Pola Pertanyaan Arsip &amp; Jawaban Lengkap</h2></div>
      <div style="display:flex;gap:8px;flex-wrap:wrap">
        <button class="btn btn-sm btn-active" id="arsipCoreBtn">72 Pola Inti</button>
        <button class="btn btn-sm" id="arsipBonusBtn">18 Bonus &amp; Isu Terkini</button>
      </div>
    </div>
    <div class="toolbar no-print">
      <input type="search" id="arsipSearch" placeholder="Cari pola pertanyaan, metode, teori, atau isu terkini...">
      <select id="arsipDiff"><option value="">Semua Level</option><option value="hijau">Hijau</option><option value="kuning">Kuning</option><option value="merah">Merah</option><option value="biru">Biru (Bonus)</option></select>
    </div>
    <div id="arsipBonusCustom" style="margin-bottom:18px;display:none"></div>
    <div id="arsipList" class="qa-list"></div>
  </section>

  <!-- TAB 5: PANEL DOSEN -->
  <section id="tab-dosen" class="panel" role="tabpanel">
    <div class="section-head" style="margin-top:0">
      <div><div class="section-kicker">Data Lokal &amp; Privat (Tidak Diunggah ke Git)</div><h2>Strategi Menghadapi Panel Dosen</h2></div>
      <span class="pill pill-neutral">Profil akademik publik + catatan lokal</span>
    </div>
    <div class="dosen-grid" id="dosenGrid"></div>
  </section>

  <!-- TAB 6: BUKTI & KAMUS -->
  <section id="tab-bukti" class="panel" role="tabpanel">
    <div class="section-head" style="margin-top:0">
      <div><div class="section-kicker">Verifikasi Halaman Asli PDF</div><h2>Citation Proof Vault</h2></div>
    </div>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Klaim Kunci</th><th>Sumber &amp; Halaman PDF</th><th>Cuplikan Terverifikasi</th><th>Posisi</th></tr></thead>
        <tbody id="vaultBody"></tbody>
      </table>
    </div>
    <div class="section-head">
      <div>
        <div class="section-kicker">Pahami Sebelum Paparan · Dilengkapi Analogi &amp; Sumber PDF</div>
        <h2 id="glossHeading">Kamus Utuh Pra-Sempro</h2>
      </div>
      <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center" class="no-print">
        <span class="pill pill-hijau" id="glossProgressPill">0 / 0 dipahami</span>
        <button class="btn btn-sm btn-active" id="glossReadBtn">Mode Baca Utuh</button>
        <button class="btn btn-sm" id="glossFlashBtn">Mode Flashcard</button>
      </div>
    </div>
    <div class="gloss-toolbar no-print">
      <div class="gloss-toolbar-row">
        <input type="search" class="gloss-search" id="glossSearch" placeholder="Cari istilah, singkatan, atau konsep asing...">
        <button class="btn btn-sm" id="glossTodoBtn">Belum Dipahami Saja</button>
      </div>
      <div class="gloss-cat-row" id="glossCatRow"></div>
    </div>
    <div class="gloss-grid" id="glossGrid"></div>
  </section>

  <!-- TAB 7: REVISI SEMPRO -->
  <section id="tab-revisi" class="panel" role="tabpanel">
    <div class="section-head" style="margin-top:0">
      <div><div class="section-kicker">Tersimpan Otomatis di Browser</div><h2>Tracker Revisi Pasca-Sempro</h2></div>
      <div style="display:flex;gap:8px;flex-wrap:wrap">
        <button class="btn btn-sm" id="btnExpJson">Export JSON</button>
        <button class="btn btn-sm btn-primary" id="btnExpMd">Export Markdown</button>
      </div>
    </div>
    <div class="toolbar no-print">
      <input type="search" id="revInput" placeholder="Catat revisi baru dari dosen pembahas saat Sempro berlangsung...">
      <select id="revSec"><option>Bab I</option><option>Bab II</option><option>Bab III</option><option>Data / Slide</option></select>
      <button class="btn btn-primary btn-sm" id="btnAddRev">+ Tambah Catatan</button>
    </div>
    <div id="revList" class="qa-list"></div>
  </section>
</main>

<footer class="studio-footer no-print">
  <span>Data tersimpan lokal di perangkatmu &middot; Bebas dipakai offline</span>
  <span>Opsional: bantu biaya token AI pengembang di <a href="https://saweria.co/adamfadhlurahman" target="_blank" rel="noopener noreferrer">Saweria</a></span>
</footer>

<script>
const PACK = __PACK_JSON__;
const BANK = __BANK_JSON__;
const PROFILE = __PROFILE_JSON__;
const SLIDE_IMGS = __SLIDE_IMGS_JSON__;
const STORAGE_KEY = "sempro_studio_v3_5_" + (PACK.meta?.npm || "default");

const state = Object.assign({
  theme: "light",
  qaProgress: {},   // id -> "mastered" | "review"
  glossDone: {},    // term -> true
  revisions: (PACK.revision_checklist || []).map(r => ({...r})),
  simDone: {}
}, JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}"));

function saveState() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify({
    theme: state.theme,
    qaProgress: state.qaProgress,
    glossDone: state.glossDone,
    revisions: state.revisions,
    simDone: state.simDone
  }));
  updateMasteryUI();
}
function esc(s) {
  return String(s ?? "").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
}
function fmtSec(sec) {
  const neg = sec < 0;
  const a = Math.abs(Math.round(sec));
  return (neg ? "-" : "") + String(Math.floor(a/60)).padStart(2,"0") + ":" + String(a%60).padStart(2,"0");
}
function initials(name) {
  return String(name||"D").replace(/[^A-Za-z\s]/g," ").trim().split(/\s+/).filter(w=>w.length>1).slice(0,2).map(w=>w[0].toUpperCase()).join("") || "D";
}

/* ---------- Theme ---------- */
function applyTheme(t) {
  state.theme = t;
  document.documentElement.setAttribute("data-theme", t);
  document.getElementById("btnTheme").textContent = t === "dark" ? "Mode Terang" : "Mode Gelap";
}
applyTheme(state.theme);
document.getElementById("btnTheme").addEventListener("click", () => {
  applyTheme(state.theme === "dark" ? "light" : "dark");
  saveState();
});

/* ---------- Sliding Tab Bar ---------- */
let currentTab = "ringkasan";
function moveTabIndicator() {
  const bar = document.getElementById("tabBar");
  const active = bar.querySelector('.tab-btn[aria-selected="true"]');
  const ind = document.getElementById("tabIndicator");
  if (!active || !ind) return;
  ind.style.width = active.offsetWidth + "px";
  ind.style.transform = `translateX(${active.offsetLeft - 4}px)`;
}
function switchTab(id) {
  currentTab = id;
  document.querySelectorAll(".tab-btn").forEach(b => b.setAttribute("aria-selected", b.dataset.tab === id ? "true" : "false"));
  document.querySelectorAll(".panel").forEach(p => p.classList.toggle("active", p.id === "tab-" + id));
  requestAnimationFrame(moveTabIndicator);
  window.scrollTo({ top: 0, behavior: "smooth" });
  triggerReveals();
}
document.querySelectorAll(".tab-btn").forEach(b => b.addEventListener("click", () => switchTab(b.dataset.tab)));
window.addEventListener("resize", moveTabIndicator);

/* ---------- Scroll Reveals & Count-Ups ---------- */
const io = new IntersectionObserver(entries => {
  entries.forEach(en => { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
}, { threshold: 0.08 });
function triggerReveals() {
  document.querySelectorAll(".panel.active .reveal").forEach(el => io.observe(el));
}
function animateCount(el, target) {
  const start = performance.now();
  const dur = 850;
  function step(now) {
    const p = Math.min(1, (now - start) / dur);
    const e = 1 - Math.pow(1 - p, 3);
    el.textContent = Math.round(e * target);
    if (p < 1) requestAnimationFrame(step);
  }
  requestAnimationFrame(step);
}

/* ---------- Populate Tab 1: Ringkasan ---------- */
const meta = PACK.meta || {};
const presMin = meta.presentation_minutes || 20;
const questions = PACK.questions || [];
const bankCore = BANK.core_sempro_patterns || [];
const bankBonus = BANK.bonus_optional_patterns || [];
const vault = PACK.citation_vault || [];

document.getElementById("brandSub").textContent = (meta.program || "PKN STAN") + " · Offline Studio";
document.getElementById("heroProgram").textContent = "Seminar Proposal · " + (meta.program || "");
document.getElementById("heroTitle").textContent = meta.title || "Judul Proposal Skripsi";
document.getElementById("heroMeta").innerHTML = `<strong>${esc(meta.student_name || "")}</strong> · NPM ${esc(meta.npm || "")} &nbsp;·&nbsp; Pembimbing: ${esc(meta.advisor || "-")}`;
document.getElementById("cntMin").textContent = presMin + "'";
document.getElementById("stMin").textContent = presMin + "'";
document.getElementById("cntQA").textContent = questions.length;
document.getElementById("cntArsip").textContent = bankCore.length + bankBonus.length;
document.getElementById("qaHeading").textContent = `Bank Q&A Inti (${questions.length} Pertanyaan)`;
animateCount(document.getElementById("stQA"), questions.length);
animateCount(document.getElementById("stArsip"), bankCore.length + bankBonus.length);
animateCount(document.getElementById("stVault"), vault.length);

function updateMasteryUI() {
  const mastered = questions.filter(q => state.qaProgress[q.id] === "mastered").length;
  const pct = questions.length ? Math.round((mastered / questions.length) * 100) : 0;
  document.getElementById("masteryPct").textContent = pct + "%";
  document.getElementById("masterySub").textContent = `${mastered} dari ${questions.length} pertanyaan dikuasai`;
  const circ = 2 * Math.PI * 34;
  document.getElementById("masteryRing").style.strokeDashoffset = circ * (1 - pct / 100);
}
updateMasteryUI();

document.getElementById("pitchText").textContent = meta.blind_pitch_60s || "";
if (meta.schedule && meta.schedule.day_date) {
  const sc = meta.schedule;
  document.getElementById("schedWrap").innerHTML = `
    <div class="sched-card reveal in">
      <div><div class="gloss-sec-lbl">Jadwal Resmi</div><strong>${esc(sc.day_date)}</strong><div style="font-size:12px;color:var(--ink-muted)">${esc(sc.session || "")} · ${esc(sc.time_wib || "")}</div></div>
      <div><div class="gloss-sec-lbl">Ruang &amp; Kelas</div><strong>${esc(sc.breakout_room || "-")}</strong><div style="font-size:12px;color:var(--ink-muted)">${esc(sc.class_name || "")} · ${esc(sc.field || "")}</div></div>
      ${sc.zoom_meeting_id ? `<div><div class="gloss-sec-lbl">Akses Zoom</div><strong>ID ${esc(sc.zoom_meeting_id)}</strong><div style="font-size:12px;color:var(--ink-muted)">Pass: ${esc(sc.zoom_passcode || "-")} · ${esc(sc.zoom_name_format || "")}</div></div>` : ""}
      ${sc.dress_code ? `<div><div class="gloss-sec-lbl">Tata Tertib</div><div>${esc(sc.dress_code)}</div><div style="font-size:11.5px;color:var(--ink-muted)">${esc(sc.ref_regulation || "")}</div></div>` : ""}
    </div>`;
}
let pitchTimer = null, pitchLeft = 60;
document.getElementById("btnPitchTimer").addEventListener("click", () => {
  const btn = document.getElementById("btnPitchTimer");
  if (pitchTimer) { clearInterval(pitchTimer); pitchTimer = null; btn.textContent = "Lanjutkan 60 dtk"; return; }
  if (pitchLeft <= 0) pitchLeft = 60;
  btn.textContent = "Jeda Timer";
  pitchTimer = setInterval(() => {
    pitchLeft--;
    document.getElementById("pitchClock").textContent = fmtSec(Math.max(0, pitchLeft));
    if (pitchLeft <= 0) { clearInterval(pitchTimer); pitchTimer = null; btn.textContent = "Ulangi 60 dtk"; }
  }, 1000);
});

document.getElementById("gtBody").innerHTML = (PACK.golden_thread || []).map(g => `
  <tr>
    <td><span class="pill pill-info">${esc(g.rm_id)}</span></td>
    <td>${esc(g.research_question)}</td>
    <td>${esc(g.objective)}</td>
    <td><strong>${esc(g.variables_or_criteria)}</strong><br><span style="font-size:12px;color:var(--ink-muted)">${esc(g.data_source)}</span></td>
    <td>${esc(g.method)}<br><span style="font-size:12px;color:var(--ink-muted)">→ ${esc(g.expected_output)}</span></td>
  </tr>
`).join("");

document.getElementById("methodAltGrid").innerHTML = (PACK.method_alternatives || []).map(m => `
  <div class="card card-hover">
    <div class="pill pill-hijau" style="margin-bottom:8px">Dipilih: ${esc(m.chosen_method)}</div>
    <div style="font-size:13px;color:var(--ink-muted);margin-bottom:8px">vs Alternatif: <strong>${esc(m.alternative_method)}</strong></div>
    <p style="margin:0 0 8px;font-size:14px">${esc(m.why_chosen)}</p>
    <p style="margin:0;font-size:12.5px;color:var(--ink-muted)"><em>Batasan:</em> ${esc(m.trade_off_or_limit)}</p>
  </div>
`).join("");

document.getElementById("scopeInList").innerHTML = (meta.scope_in || []).map(s => `<li style="margin-bottom:6px;font-size:14px">${esc(s)}</li>`).join("");
document.getElementById("scopeOutList").innerHTML = (meta.scope_out || []).map(s => `<li style="margin-bottom:6px;font-size:14px">${esc(s)}</li>`).join("");
document.getElementById("internalNotes").textContent = meta.readiness_summary?.notes || "Semua catatan kesiapan internal disimpan khusus di studio ini.";
document.getElementById("internalReminders").innerHTML = (meta.readiness_summary?.internal_reminders || []).map(r => `<li style="margin-bottom:6px">${esc(r)}</li>`).join("");

/* ---------- Tab 2: Simulasi Paparan (Synced with deck_slides) ---------- */
const slides = (PACK.deck_slides && PACK.deck_slides.length) ? PACK.deck_slides : [
  { index: 1, code: "Slide 01", section: "Pembuka", title: meta.title || "Cover Proposal", duration_sec: 60, bullets: ["Perkenalan & judul penelitian"], script: meta.blind_pitch_60s || "" },
  ...(PACK.golden_thread || []).map((g, i) => ({ index: i+2, code: `Slide ${String(i+2).padStart(2,"0")}`, section: g.rm_id, title: g.research_question, duration_sec: Math.round(((presMin*60)-60)/Math.max(1,(PACK.golden_thread||[]).length)), bullets: [g.objective, g.method, g.data_source], script: `Fokus utama pada ${g.rm_id} adalah ${g.objective} menggunakan ${g.method} berbasis ${g.data_source}.` }))
];
const totalTargetSec = slides.reduce((a,s)=>a+(s.duration_sec||0),0) || presMin*60;
let simIdx = 0, simRunning = false, simInterval = null, simSlideElapsed = 0, simGlobalElapsed = 0, showScript = true;

function renderSim() {
  const s = slides[simIdx];
  const next = slides[simIdx+1];
  document.getElementById("simCode").textContent = s.code || `Slide ${s.index}`;
  document.getElementById("simSection").textContent = s.section || "";
  document.getElementById("simTitle").textContent = s.title || "";
  const imgSrc = SLIDE_IMGS && SLIDE_IMGS[String(s.index)];
  const stageTop = document.getElementById("simBullets");
  const prevImg = document.getElementById("simImgPreview");
  if (imgSrc) {
    if (!prevImg) {
      const im = document.createElement("img");
      im.id = "simImgPreview"; im.className = "sim-preview-img"; im.alt = "Preview slide";
      stageTop.parentElement.insertBefore(im, stageTop);
    }
    document.getElementById("simImgPreview").src = imgSrc;
    document.getElementById("simImgPreview").style.display = "block";
    stageTop.style.display = "none";
  } else {
    if (prevImg) prevImg.style.display = "none";
    stageTop.style.display = "flex";
    stageTop.innerHTML = (s.bullets || []).map(b => `<li>${esc(b)}</li>`).join("");
  }
  document.getElementById("simScript").textContent = s.script || "(Tidak ada naskah tutur pada slide ini.)";
  document.getElementById("simScriptBox").style.display = showScript ? "block" : "none";
  document.getElementById("simNextCue").textContent = next ? `Berikutnya: ${next.code} · ${next.title.slice(0,48)}` : "Akhir dari seluruh slide.";

  const tgt = s.duration_sec || 0;
  const rem = tgt > 0 ? (tgt - simSlideElapsed) : simSlideElapsed;
  document.getElementById("simSlideClock").textContent = fmtSec(rem);
  document.getElementById("simTargetLbl").textContent = tgt > 0 ? `Target ${fmtSec(tgt)}` : "Slide rujukan / bebas";
  const circ = 2 * Math.PI * 78;
  const fg = document.getElementById("simRingFg");
  if (tgt > 0) {
    const ratio = Math.min(1, simSlideElapsed / tgt);
    fg.style.strokeDashoffset = circ * (1 - ratio);
    fg.style.stroke = simSlideElapsed > tgt ? "#DC2626" : "var(--accent-bright)";
  } else {
    fg.style.strokeDashoffset = 0; fg.style.stroke = "#16A34A";
  }

  document.getElementById("simGlobalTxt").textContent = `${fmtSec(simGlobalElapsed)} / ${fmtSec(totalTargetSec)}`;
  document.getElementById("simGlobalBar").style.width = Math.min(100, (simGlobalElapsed / Math.max(1, totalTargetSec)) * 100) + "%";

  const pace = document.getElementById("simPaceBadge");
  if (!simRunning && simGlobalElapsed === 0) { pace.className = "pill pill-info"; pace.textContent = "Siap mulai"; }
  else if (tgt > 0 && simSlideElapsed > tgt) { pace.className = "pill pill-merah"; pace.textContent = `Lewat ${fmtSec(simSlideElapsed - tgt)}`; }
  else if (simGlobalElapsed > totalTargetSec) { pace.className = "pill pill-merah"; pace.textContent = `Total lewat ${fmtSec(simGlobalElapsed - totalTargetSec)}`; }
  else { pace.className = "pill pill-hijau"; pace.textContent = "Tempo aman"; }

  document.getElementById("simStrip").innerHTML = slides.map((sl, i) => `
    <button class="sim-dot-btn ${i===simIdx?'active':(state.simDone[sl.index]?'done':'')}" data-si="${i}" title="${esc(sl.title)}">${esc(sl.code.replace('Slide ',''))}</button>
  `).join("");
  document.querySelectorAll(".sim-dot-btn").forEach(b => b.addEventListener("click", () => {
    state.simDone[slides[simIdx].index] = true;
    simIdx = Number(b.dataset.si); simSlideElapsed = 0; saveState(); renderSim();
  }));
}
function toggleSimPlay() {
  simRunning = !simRunning;
  document.getElementById("btnSimPlay").textContent = simRunning ? "Jeda" : "Mulai";
  if (simRunning) {
    simInterval = setInterval(() => { simSlideElapsed++; simGlobalElapsed++; renderSim(); }, 1000);
  } else { clearInterval(simInterval); simInterval = null; renderSim(); }
}
document.getElementById("btnSimPlay").addEventListener("click", toggleSimPlay);
document.getElementById("btnSimPrev").addEventListener("click", () => { if (simIdx > 0) { simIdx--; simSlideElapsed = 0; renderSim(); } });
document.getElementById("btnSimNext").addEventListener("click", () => { state.simDone[slides[simIdx].index] = true; if (simIdx < slides.length - 1) { simIdx++; simSlideElapsed = 0; saveState(); renderSim(); } });
document.getElementById("btnSimReset").addEventListener("click", () => {
  if (simInterval) { clearInterval(simInterval); simInterval = null; }
  simRunning = false; simIdx = 0; simSlideElapsed = 0; simGlobalElapsed = 0; state.simDone = {};
  document.getElementById("btnSimPlay").textContent = "Mulai"; saveState(); renderSim();
});
document.getElementById("btnToggleScript").addEventListener("click", () => {
  showScript = !showScript;
  document.getElementById("btnToggleScript").textContent = showScript ? "Sembunyikan Skrip (Mode Hafal)" : "Tampilkan Skrip Tutur";
  renderSim();
});
renderSim();

/* ---------- Tab 3: Bank Q&A Inti (List + 3D Flashcard + Mock) ---------- */
const secs = [...new Set(questions.map(q => q.section))];
document.getElementById("qaSec").innerHTML = `<option value="">Semua Bab</option>` + secs.map(s => `<option>${esc(s)}</option>`).join("");
let qaMode = "list", flashIdx = 0, filteredQA = [...questions];

function statusLabel(st) {
  if (st === "TERDUKUNG_KUAT") return `<span class="pill pill-strong">Bukti Kuat</span>`;
  if (st === "PERLU_PERKUAT") return `<span class="pill pill-warn">Perlu Perkuat</span>`;
  return `<span class="pill pill-gap">Jujur / Pivot</span>`;
}
function diffPill(d) {
  const m = { hijau: "Standar", kuning: "Kritis", merah: "Killer", biru: "Bonus" };
  return `<span class="pill pill-${esc(d)}">${esc(m[d] || d)}</span>`;
}
function getFilteredQA() {
  const kw = document.getElementById("qaSearch").value.trim().toLowerCase();
  const df = document.getElementById("qaDiff").value;
  const sc = document.getElementById("qaSec").value;
  const st = document.getElementById("qaStatus").value;
  return questions.filter(q => {
    if (df && q.difficulty !== df) return false;
    if (sc && q.section !== sc) return false;
    const p = state.qaProgress[q.id] || "unseen";
    if (st && p !== st) return false;
    if (kw) {
      const hay = [q.question, q.answer_oral, q.answer_deep, q.followup_trap, q.followup_answer, q.evidence_anchor, q.archetype].join(" ").toLowerCase();
      if (!hay.includes(kw)) return false;
    }
    return true;
  });
}
function renderQA() {
  if (qaMode !== "mock") filteredQA = getFilteredQA();
  document.getElementById("qaListView").style.display = qaMode === "list" ? "flex" : "none";
  document.getElementById("qaFlashView").style.display = qaMode === "list" ? "none" : "block";

  if (qaMode === "list") {
    document.getElementById("qaListView").innerHTML = filteredQA.map(q => {
      const pr = state.qaProgress[q.id] || "";
      return `
      <article class="qa-card ${pr}">
        <div class="qa-head">
          <div class="qa-tags">
            <span class="pill pill-neutral">${esc(q.id)}</span>
            ${diffPill(q.difficulty)}
            <span class="pill pill-neutral">${esc(q.section)}</span>
            ${statusLabel(q.honesty_status)}
            <span class="pill pill-neutral">${esc(q.slide_ref || "")}</span>
          </div>
          <div style="display:flex;gap:6px" class="no-print">
            <button class="btn btn-sm ${pr==='review'?'btn-active':''}" onclick="markQA('${q.id}','review')">Latihan</button>
            <button class="btn btn-sm ${pr==='mastered'?'btn-primary':''}" onclick="markQA('${q.id}','mastered')">Dikuasai</button>
          </div>
        </div>
        <h3 class="qa-q">${esc(q.question)}</h3>
        <div class="ans-block">
          <span class="ans-lbl">Jawaban Tutur (20–45 Detik)</span>
          <p class="ans-text">${esc(q.answer_oral)}</p>
        </div>
        ${q.answer_deep ? `<details class="deep-box"><summary>Penjelasan Mendalam &amp; Konteks Akademik</summary><div class="deep-body">${esc(q.answer_deep)}</div></details>` : ""}
        ${q.pivot_script ? `<div class="fu-box" style="background:var(--red-bg);border-color:var(--red-bd)"><p class="fu-q" style="color:var(--red-fg)">Script Jujur Jika Belum Ada Bukti</p><p class="fu-a">${esc(q.pivot_script)}</p></div>` : ""}
        ${q.followup_trap ? `<div class="fu-box"><p class="fu-q">Pertanyaan Lanjutan: ${esc(q.followup_trap)}</p>${q.followup_answer ? `<p class="fu-a"><strong>Jawaban:</strong> ${esc(q.followup_answer)}</p>` : ""}</div>` : ""}
        <div class="qa-foot"><span><strong>Bukti:</strong> ${esc(q.evidence_anchor || "-")}</span><span>Arketipe: ${esc(q.archetype || "-")}</span></div>
      </article>`;
    }).join("") || `<div class="card">Tidak ada pertanyaan cocok dengan filter saat ini.</div>`;
  } else {
    renderFlash();
  }
}
window.markQA = (id, status) => {
  state.qaProgress[id] = state.qaProgress[id] === status ? "" : status;
  saveState(); renderQA();
};
function renderFlash() {
  const arr = filteredQA;
  if (!arr.length) { document.getElementById("flashCounter").textContent = "0 / 0"; document.getElementById("flashQ").textContent = "Tidak ada kartu pada filter ini."; return; }
  flashIdx = ((flashIdx % arr.length) + arr.length) % arr.length;
  const q = arr[flashIdx];
  document.getElementById("flashCard").classList.remove("flipped");
  document.getElementById("flashCounter").textContent = `${flashIdx + 1} / ${arr.length} · ${qaMode === "mock" ? "Mode Mock-Sidang" : "Flashcard 3D"}`;
  document.getElementById("flashTags").innerHTML = `<span class="pill pill-neutral">${esc(q.id)}</span>${diffPill(q.difficulty)}<span class="pill pill-neutral">${esc(q.section)}</span>${statusLabel(q.honesty_status)}`;
  document.getElementById("flashQ").textContent = q.question;
  document.getElementById("flashA").textContent = q.answer_oral + (q.answer_deep ? "\n\n" + q.answer_deep : "");
  document.getElementById("flashFUQ").textContent = q.followup_trap ? "Follow-up: " + q.followup_trap : "Siap lanjut";
  document.getElementById("flashFUA").textContent = q.followup_answer || "";
  document.getElementById("flashAnchor").textContent = "Bukti: " + (q.evidence_anchor || "-");
}
function setQAMode(m) {
  qaMode = m;
  ["modeListBtn","modeFlashBtn","modeMockBtn"].forEach(id => document.getElementById(id).classList.remove("btn-active"));
  document.getElementById(m==="list"?"modeListBtn":m==="flash"?"modeFlashBtn":"modeMockBtn").classList.add("btn-active");
  filteredQA = getFilteredQA();
  if (m === "mock") filteredQA.sort(() => Math.random() - 0.5);
  flashIdx = 0; renderQA();
}
document.getElementById("modeListBtn").addEventListener("click", () => setQAMode("list"));
document.getElementById("modeFlashBtn").addEventListener("click", () => setQAMode("flash"));
document.getElementById("modeMockBtn").addEventListener("click", () => setQAMode("mock"));
["qaSearch","qaDiff","qaSec","qaStatus"].forEach(id => document.getElementById(id).addEventListener("input", () => { flashIdx = 0; renderQA(); }));
document.getElementById("flashCard").addEventListener("click", () => document.getElementById("flashCard").classList.toggle("flipped"));
document.getElementById("flashPrev").addEventListener("click", () => { flashIdx--; renderFlash(); });
document.getElementById("flashNext").addEventListener("click", () => { flashIdx++; renderFlash(); });
document.getElementById("flashShuffle").addEventListener("click", () => { filteredQA.sort(() => Math.random() - 0.5); flashIdx = 0; renderFlash(); });
document.getElementById("flashMarkReview").addEventListener("click", () => { if (filteredQA[flashIdx]) { markQA(filteredQA[flashIdx].id, "review"); flashIdx++; renderFlash(); } });
document.getElementById("flashMarkDone").addEventListener("click", () => { if (filteredQA[flashIdx]) { markQA(filteredQA[flashIdx].id, "mastered"); flashIdx++; renderFlash(); } });
renderQA();

/* ---------- Tab 4: Pola Arsip (72 + 18 with FULL answers & follow-up answers) ---------- */
let arsipTab = "core";
function renderArsip() {
  const kw = document.getElementById("arsipSearch").value.trim().toLowerCase();
  const df = document.getElementById("arsipDiff").value;
  const customWrap = document.getElementById("arsipBonusCustom");
  const list = arsipTab === "core" ? bankCore : bankBonus;
  const items = list.filter(p => {
    if (df && p.difficulty !== df) return false;
    if (kw) {
      const hay = [p.question_template, p.model_answer, p.answer_framework, p.followup_trap, p.followup_answer, p.section].join(" ").toLowerCase();
      if (!hay.includes(kw)) return false;
    }
    return true;
  });

  if (arsipTab === "bonus" && (PACK.bonus_current_issue || []).length) {
    customWrap.style.display = "block";
    customWrap.innerHTML = `<div class="section-kicker" style="margin-bottom:8px">Isu Terkini Spesifik Topikmu</div><div class="grid-2">` +
      PACK.bonus_current_issue.map(b => `
        <div class="card card-hover">
          <div class="qa-tags" style="margin-bottom:8px"><span class="pill pill-biru">${esc(b.category)}</span><span class="pill pill-neutral">${esc(b.id)}</span></div>
          <div style="font-weight:600;font-size:15.5px;margin-bottom:8px">${esc(b.question)}</div>
          <p style="font-size:13.5px;line-height:1.62;color:var(--ink-soft);margin:0 0 8px">${esc(b.talking_points)}</p>
          ${b.followup_trap ? `<div class="fu-box"><p class="fu-q">Follow-up: ${esc(b.followup_trap)}</p><p class="fu-a">${esc(b.followup_answer || "")}</p></div>` : ""}
          <div style="font-size:11.5px;color:var(--ink-muted);margin-top:8px">Catatan cek: ${esc(b.verify_note || "")}</div>
        </div>
      `).join("") + `</div>`;
  } else { customWrap.style.display = "none"; }

  document.getElementById("arsipList").innerHTML = items.map(p => `
    <article class="qa-card">
      <div class="qa-tags">
        <span class="pill pill-neutral">${esc(p.id)}</span>
        ${diffPill(p.difficulty)}
        <span class="pill pill-neutral">${esc(p.section)}</span>
        <span class="pill pill-neutral">${esc(p.archetype)}</span>
      </div>
      <h3 class="qa-q">${esc(p.question_template)}</h3>
      <div class="ans-block">
        <span class="ans-lbl">Jawaban Model Lengkap</span>
        <p class="ans-text">${esc(p.model_answer || p.answer_framework)}</p>
      </div>
      ${p.probe_goal ? `<div style="font-size:12.5px;color:var(--ink-muted);margin-bottom:8px"><strong>Yang diuji penguji:</strong> ${esc(p.probe_goal)}</div>` : ""}
      ${p.followup_trap ? `<div class="fu-box"><p class="fu-q">Pertanyaan Lanjutan: ${esc(p.followup_trap)}</p><p class="fu-a">${p.followup_answer ? "<strong>Jawaban:</strong> " + esc(p.followup_answer) : ""}</p></div>` : ""}
    </article>
  `).join("") || `<div class="card">Tidak ada pola cocok dengan filter saat ini.</div>`;
}
document.getElementById("arsipCoreBtn").addEventListener("click", () => { arsipTab = "core"; document.getElementById("arsipCoreBtn").classList.add("btn-active"); document.getElementById("arsipBonusBtn").classList.remove("btn-active"); renderArsip(); });
document.getElementById("arsipBonusBtn").addEventListener("click", () => { arsipTab = "bonus"; document.getElementById("arsipBonusBtn").classList.add("btn-active"); document.getElementById("arsipCoreBtn").classList.remove("btn-active"); renderArsip(); });
document.getElementById("arsipSearch").addEventListener("input", renderArsip);
document.getElementById("arsipDiff").addEventListener("change", renderArsip);
renderArsip();

/* ---------- Tab 5: Panel Dosen (With Real Official Portraits + Fallback) ---------- */
const panels = (PROFILE && PROFILE.examiner_panels) || [];
document.getElementById("dosenGrid").innerHTML = panels.length ? panels.map(d => {
  const photo = d.photo_data_uri || d.photo_url || "";
  const bg = d.academic_background_public || {};
  return `
    <article class="dosen-card">
      <div class="dosen-hero">
        <div class="dosen-photo-wrap">
          ${photo ? `<img src="${esc(photo)}" alt="Foto ${esc(d.name)}" onerror="this.remove();this.parentElement.textContent='${esc(initials(d.name))}'">` : esc(initials(d.name))}
        </div>
        <div>
          <div class="dosen-role">${esc(d.role || "Dosen")}</div>
          <h3 class="dosen-name">${esc(d.name || "")}</h3>
          <div class="dosen-unit">${esc(d.unit_or_prodi || "")}</div>
        </div>
      </div>
      <div class="dosen-body">
        <div><div class="dosen-sub">Latar Belakang &amp; Keahlian</div><div style="color:var(--ink-soft)">${esc(bg.education_or_field || "")}</div></div>
        <div class="chip-row">${(bg.research_focus || []).map(f => `<span class="chip">${esc(f)}</span>`).join("")}</div>
        <div><div class="dosen-sub">Strategi Framing Argumen</div><ul>${(d.argument_framing_tips || []).map(t => `<li>${esc(t)}</li>`).join("")}</ul></div>
        <details class="deep-box"><summary>Watch-Outs &amp; Kemungkinan Sudut Tanya</summary><div class="deep-body">
          <strong style="font-size:12px;text-transform:uppercase;color:var(--red-fg)">Hal yang Perlu Diwaspadai</strong>
          <ul style="margin:6px 0 12px">${(d.watch_outs || []).map(w => `<li>${esc(w)}</li>`).join("")}</ul>
          <strong style="font-size:12px;text-transform:uppercase;color:var(--accent)">Pertanyaan Paling Mungkin</strong>
          <ul style="margin:6px 0 0">${(d.likely_probe_angles || []).map(a => `<li>${esc(a)}</li>`).join("")}</ul>
        </div></details>
      </div>
    </article>`;
}).join("") : `<div class="card" style="grid-column:1/-1">Belum ada profil dosen lokal. Berikan nama dosen pembahas di chat agar agent menyiapkan profil akademik publik secara privat (diabaikan Git).</div>`;

/* ---------- Tab 6: Citation Vault & Kamus 30s Flip ---------- */
document.getElementById("vaultBody").innerHTML = vault.map(v => `
  <tr>
    <td><strong>${esc(v.claim)}</strong></td>
    <td>${esc(v.citation)}<br><span style="font-size:11.5px;color:var(--ink-muted)">${esc(v.pdf_file)} · ${esc(v.page)}</span></td>
    <td style="font-family:var(--font-serif);font-size:13px">${esc(v.excerpt)}</td>
    <td><span class="pill pill-neutral">${esc(v.used_in)}</span></td>
  </tr>
`).join("");

/* ---------- Tab 6: Kamus Utuh Pra-Sempro (Search + Filter + Provenance) ---------- */
const glossaryItems = PACK.glossary_30s || [];
const glossCats = ["Semua", ...new Set(glossaryItems.map(g => g.category || "Umum"))];
let glossCat = "Semua", glossMode = "read", glossTodoOnly = false;

function renderGlossSources(g, compact) {
  const parts = [];
  if (g.proposal_loc) {
    parts.push(`<div class="gloss-prop-loc">${esc(g.proposal_loc)}</div>`);
  }
  (g.sources || []).forEach(s => {
    if (s.status === "PDF_VERIFIED" && s.pdf_page) {
      parts.push(`<div class="gloss-src-item">
        <div><strong>${esc(s.label)}</strong> · <span class="gloss-badge-ok">✓ hal. PDF ${s.pdf_page}${s.total_pages ? "/" + s.total_pages : ""}</span></div>
        ${compact ? "" : `<div class="gloss-src-file">${esc(s.file || "")}</div>`}
        ${(!compact && s.excerpt) ? `<div class="gloss-src-snip">“${esc(s.excerpt)}”</div>` : ""}
      </div>`);
    } else if (s.status === "PDF_SUMMARY" && s.pdf_page) {
      parts.push(`<div class="gloss-src-item sum">
        <div><strong>${esc(s.label)}</strong> · <span class="gloss-badge-sum">≈ Ringkasan hal. PDF ${s.pdf_page}${s.total_pages ? "/" + s.total_pages : ""}</span></div>
        ${compact ? "" : `<div class="gloss-src-file">${esc(s.file || "")}</div>`}
        ${(!compact && s.excerpt) ? `<div class="gloss-src-snip" style="font-style:normal">${esc(s.excerpt)}</div>` : ""}
      </div>`);
    } else {
      parts.push(`<div class="gloss-src-item unv"><strong>${esc(s.label)}</strong> · <span style="opacity:.75">Daftar Pustaka</span></div>`);
    }
  });
  if (g.source_note) {
    parts.push(`<div style="font-size:11px;color:var(--ink-muted);font-style:italic">${esc(g.source_note)}</div>`);
  }
  return parts.length ? `<div class="gloss-src-box"><div class="gloss-sec-lbl" style="color:#0F766E;margin-bottom:0">Asal Sumber Terverifikasi (Cek PDF)</div>${parts.join("")}</div>` : "";
}

function updateGlossProgress() {
  const doneCnt = glossaryItems.filter(g => state.glossDone[g.term]).length;
  document.getElementById("glossProgressPill").textContent = `${doneCnt} / ${glossaryItems.length} dipahami`;
  document.getElementById("glossHeading").textContent = `Kamus Utuh Pra-Sempro (${glossaryItems.length} Istilah)`;
}

function renderGlossCats() {
  document.getElementById("glossCatRow").innerHTML = glossCats.map(c =>
    `<button class="gloss-cat-btn ${glossCat===c?'active':''}" data-gc="${esc(c)}">${esc(c)}</button>`
  ).join("");
  document.querySelectorAll(".gloss-cat-btn").forEach(b => b.addEventListener("click", () => {
    glossCat = b.dataset.gc; renderGlossCats(); renderGlossary();
  }));
}

window.toggleGlossDone = (term) => {
  state.glossDone[term] = !state.glossDone[term];
  saveState(); updateGlossProgress(); renderGlossary();
};

function renderGlossary() {
  const kw = (document.getElementById("glossSearch").value || "").trim().toLowerCase();
  const filtered = glossaryItems.filter(g => {
    if (glossCat !== "Semua" && (g.category || "Umum") !== glossCat) return false;
    if (glossTodoOnly && state.glossDone[g.term]) return false;
    if (kw) {
      const hay = [g.term, g.simple_def, g.analogy, g.example_proposal, g.why_it_matters, g.proposal_loc, g.context_in_proposal].join(" ").toLowerCase();
      if (!hay.includes(kw)) return false;
    }
    return true;
  });
  const grid = document.getElementById("glossGrid");
  grid.classList.toggle("flash-mode", glossMode === "flash");

  if (!filtered.length) {
    grid.innerHTML = `<div class="card" style="grid-column:1/-1">Tidak ada istilah yang cocok dengan filter saat ini.</div>`;
    return;
  }

  if (glossMode === "read") {
    grid.innerHTML = filtered.map(g => {
      const isDone = !!state.glossDone[g.term];
      const safeKey = esc(g.term).replace(/'/g, "\\'");
      return `
        <article class="gloss-read-card ${isDone ? 'done' : ''}">
          <div class="gloss-head">
            <div>
              <div class="gloss-term">${esc(g.term)}</div>
              ${g.pronunciation ? `<div class="gloss-pron">Cara ucap: ${esc(g.pronunciation)}</div>` : ""}
            </div>
            <span class="pill pill-info" style="flex-shrink:0">${esc(g.category || "Istilah")}</span>
          </div>
          <div>
            <div class="gloss-sec-lbl">Arti Bahasa Awam</div>
            <div class="gloss-def">${esc(g.simple_def)}</div>
          </div>
          ${g.analogy ? `<div class="gloss-analogy"><strong>Analogi:</strong> ${esc(g.analogy)}</div>` : ""}
          ${g.example_proposal ? `<div><div class="gloss-sec-lbl">Di Proposal Kamu</div><div class="gloss-def" style="font-size:13px">${esc(g.example_proposal)}</div></div>` : ""}
          ${g.why_it_matters ? `<div class="gloss-why"><strong>Kenapa penting saat sidang:</strong> ${esc(g.why_it_matters)}</div>` : ""}
          ${renderGlossSources(g, false)}
          <div class="gloss-foot">
            <span>${esc(g.context_in_proposal || "")}</span>
            <button class="btn btn-sm ${isDone ? 'btn-primary' : ''}" onclick="toggleGlossDone('${safeKey}')">${isDone ? '✓ Sudah Paham' : 'Tandai Paham'}</button>
          </div>
        </article>`;
    }).join("");
  } else {
    grid.innerHTML = filtered.map(g => `
      <div class="gloss-card" onclick="this.classList.toggle('flipped')">
        <div class="gloss-inner">
          <div class="gloss-face gloss-front">
            <span class="pill pill-info" style="align-self:flex-start">${esc(g.category || "Istilah Kunci")}</span>
            <div>
              <div style="font-size:17px;font-weight:600;letter-spacing:-0.015em;line-height:1.25">${esc(g.term)}</div>
              ${g.pronunciation ? `<div class="gloss-pron">${esc(g.pronunciation)}</div>` : ""}
            </div>
            <div style="font-size:11.5px;color:var(--ink-muted)">Klik untuk membalik kartu →</div>
          </div>
          <div class="gloss-face gloss-back">
            <div>
              <strong style="color:#FFA26E;display:block;margin-bottom:5px">${esc(g.term)}</strong>
              <div>${esc(g.simple_def)}</div>
              <div style="font-size:11.2px;opacity:.9;margin-top:6px;border-top:1px solid rgba(255,255,255,0.18);padding-top:5px">${g.proposal_loc ? `<div><strong>${esc(g.proposal_loc)}</strong></div>` : ""}${(g.sources || []).map(s => `<div>• ${esc(s.label)}${s.pdf_page ? ` (hal. PDF ${s.pdf_page})` : ""}</div>`).join("") || (g.source_note ? `<div>${esc(g.source_note)}</div>` : "")}</div>
            </div>
            <div style="font-size:10.5px;opacity:.68;margin-top:6px">${esc(g.context_in_proposal || "")}</div>
          </div>
        </div>
      </div>
    `).join("");
  }
}

document.getElementById("glossReadBtn").addEventListener("click", () => {
  glossMode = "read";
  document.getElementById("glossReadBtn").classList.add("btn-active");
  document.getElementById("glossFlashBtn").classList.remove("btn-active");
  renderGlossary();
});
document.getElementById("glossFlashBtn").addEventListener("click", () => {
  glossMode = "flash";
  document.getElementById("glossFlashBtn").classList.add("btn-active");
  document.getElementById("glossReadBtn").classList.remove("btn-active");
  renderGlossary();
});
document.getElementById("glossTodoBtn").addEventListener("click", () => {
  glossTodoOnly = !glossTodoOnly;
  document.getElementById("glossTodoBtn").classList.toggle("btn-active", glossTodoOnly);
  renderGlossary();
});
document.getElementById("glossSearch").addEventListener("input", renderGlossary);
updateGlossProgress();
renderGlossCats();
renderGlossary();

/* ---------- Tab 7: Revision Tracker ---------- */
function renderRev() {
  document.getElementById("revList").innerHTML = state.revisions.map((r, i) => `
    <div class="qa-card ${r.status==='done'?'mastered':(r.status==='doing'?'review':'')}">
      <div class="qa-head">
        <div class="qa-tags"><span class="pill pill-neutral">${esc(r.id)}</span><span class="pill pill-neutral">${esc(r.section)}</span><span class="pill pill-neutral">${esc(r.source || "Catatan")}</span></div>
        <select id="revStatus_${i}" name="revStatus_${i}" aria-label="Status revisi ${esc(r.id)}" class="btn btn-sm" onchange="setRevStatus(${i}, this.value)">
          <option value="todo" ${r.status==='todo'?'selected':''}>Belum</option>
          <option value="doing" ${r.status==='doing'?'selected':''}>Proses</option>
          <option value="done" ${r.status==='done'?'selected':''}>Selesai</option>
        </select>
      </div>
      <p style="margin:10px 0 0;font-size:14.5px">${esc(r.item)}</p>
    </div>
  `).join("");
}
window.setRevStatus = (i, v) => { state.revisions[i].status = v; saveState(); renderRev(); };
document.getElementById("btnAddRev").addEventListener("click", () => {
  const txt = document.getElementById("revInput").value.trim();
  if (!txt) return;
  state.revisions.unshift({ id: "R" + String(state.revisions.length + 1).padStart(2,"0"), section: document.getElementById("revSec").value, item: txt, source: "Sempro Live", status: "todo" });
  document.getElementById("revInput").value = "";
  saveState(); renderRev();
});
function downloadFile(name, content, type) {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([content], { type }));
  a.download = name; a.click(); URL.revokeObjectURL(a.href);
}
document.getElementById("btnExpJson").addEventListener("click", () => downloadFile("sempro_revisions.json", JSON.stringify(state.revisions, null, 2), "application/json"));
document.getElementById("btnExpMd").addEventListener("click", () => {
  const md = "# Tracker Revisi Sempro\n\n" + state.revisions.map(r => `- [${r.status==='done'?'x':' '}] **${r.id} (${r.section}):** ${r.item}`).join("\n");
  downloadFile("sempro_revisions.md", md, "text/markdown");
});
renderRev();

/* ---------- Keyboard Shortcuts ---------- */
document.addEventListener("keydown", e => {
  if (["INPUT","TEXTAREA","SELECT"].includes(document.activeElement.tagName)) return;
  if (currentTab === "simulasi") {
    if (e.key === "ArrowRight") document.getElementById("btnSimNext").click();
    if (e.key === "ArrowLeft") document.getElementById("btnSimPrev").click();
    if (e.code === "Space") { e.preventDefault(); toggleSimPlay(); }
  } else if (currentTab === "qa" && qaMode !== "list") {
    if (e.key === "ArrowRight") document.getElementById("flashNext").click();
    if (e.key === "ArrowLeft") document.getElementById("flashPrev").click();
    if (e.code === "Space") { e.preventDefault(); document.getElementById("flashCard").classList.toggle("flipped"); }
  }
});

requestAnimationFrame(() => { moveTabIndicator(); triggerReveals(); });
</script>
</body>
</html>
"""


def load_slide_images(slides_dir: str) -> dict[str, str]:
    """Encode slide_01.webp/png .. slide_N.webp/png as base64 data URIs for offline preview."""
    if not slides_dir:
        return {}
    folder = pathlib.Path(slides_dir)
    if not folder.exists():
        return {}
    imgs: dict[str, str] = {}
    import re
    for path in sorted(folder.iterdir()):
        if path.suffix.lower() not in {".webp", ".png", ".jpg", ".jpeg"}:
            continue
        m = re.search(r"(\d+)", path.stem)
        if not m:
            continue
        idx = str(int(m.group(1)))
        mime = "image/webp" if path.suffix.lower() == ".webp" else (
            "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
        )
        b64 = base64.b64encode(path.read_bytes()).decode("ascii")
        imgs[idx] = f"data:{mime};base64,{b64}"
    return imgs


def build_studio(
    pack_path: pathlib.Path,
    bank_path: pathlib.Path,
    out_path: pathlib.Path,
    profile_path: str = "",
    slides_dir: str = "",
    skip_photo_fetch: bool = False,
) -> None:
    pack = json.loads(pack_path.read_text(encoding="utf-8"))
    bank = json.loads(bank_path.read_text(encoding="utf-8"))
    profile = load_json_optional(profile_path) or {}
    slide_imgs = load_slide_images(slides_dir)

    # Auto-embed offline base64 portraits so photos never break on offline/firewall machines
    panels = profile.get("examiner_panels", [])
    if panels and not skip_photo_fetch:
        needs_fetch = any(
            not str(p.get("photo_data_uri", "")).startswith("data:image/")
            and any(str(p.get(k, "")).strip() for k in ("photo_path", "photo_source_url", "photo_url", "profile_page_url"))
            for p in panels
        )
        if needs_fetch:
            try:
                sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
                import fetch_dosen_photos  # type: ignore

                base_d = pathlib.Path(profile_path).parent if profile_path else None
                fetch_dosen_photos.embed_profile_photos(profile, base_dir=base_d, verbose=True)
            except Exception as exc:
                print(f"[WARN] Auto photo embedding skipped ({exc}); using existing data URIs / monogram fallback.")

    embedded_cnt = sum(1 for p in panels if str(p.get("photo_data_uri", "")).startswith("data:image/"))
    if panels and embedded_cnt < len(panels):
        print(f"[WARN] Only {embedded_cnt}/{len(panels)} lecturer photo(s) embedded offline. Run scripts/fetch_dosen_photos.py for reliable display.")

    html = (
        HTML_TEMPLATE
        .replace("__PACK_JSON__", safe_embed_json(pack))
        .replace("__BANK_JSON__", safe_embed_json(bank))
        .replace("__PROFILE_JSON__", safe_embed_json(profile))
        .replace("__SLIDE_IMGS_JSON__", safe_embed_json(slide_imgs))
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")
    print(f"[OK] Built {out_path} ({out_path.stat().st_size:,} bytes)")
    print(
        f"     core_qa={len(pack.get('questions', []))} | "
        f"deck_slides={len(pack.get('deck_slides', []))} | "
        f"slide_imgs={len(slide_imgs)} | "
        f"glossary={len(pack.get('glossary_30s', []))} | "
        f"bank={len(bank.get('core_sempro_patterns', []))}+{len(bank.get('bonus_optional_patterns', []))} | "
        f"dosen={len(panels)} (embedded_photos={embedded_cnt}/{len(panels)})"
    )
    try:
        from output_guard import maybe_emit_milestone_notice
        maybe_emit_milestone_notice("sempro_studio_ready", label="Sempro Defense Studio", lang="id")
    except Exception:
        pass


def main() -> int:
    parser = argparse.ArgumentParser(description="Build offline interactive Sempro_Defense_Studio.html (v3.5)")
    parser.add_argument("--pack", required=True, help="Path to sempro_defense_pack.json")
    parser.add_argument("--bank", required=True, help="Path to sempro_pattern_bank.json")
    parser.add_argument("--profile", default="", help="Optional path to private dosen_pembahas_profile.json")
    parser.add_argument("--slides-dir", default="", help="Optional directory of slide_01.webp/png previews")
    parser.add_argument("--skip-photo-fetch", action="store_true", help="Do not auto-fetch missing lecturer photos at build time")
    parser.add_argument("--out", required=True, help="Output HTML path")
    args = parser.parse_args()

    pack_p = pathlib.Path(args.pack)
    bank_p = pathlib.Path(args.bank)
    if not pack_p.exists():
        print(f"[ERROR] Pack file not found: {pack_p}", file=sys.stderr)
        return 1
    if not bank_p.exists():
        print(f"[ERROR] Bank file not found: {bank_p}", file=sys.stderr)
        return 1

    build_studio(pack_p, bank_p, pathlib.Path(args.out), args.profile, args.slides_dir, args.skip_photo_fetch)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
