"""Build self-contained offline interactive Sempro_Defense_Studio.html (v3.6).

Warm editorial cream-and-espresso aesthetic, fully responsive across phones,
tablets, and desktops with built-in multi-device sharing:
- Ambient floating warm mesh orbs, scroll reveals, animated count-ups, SVG progress rings
- Sliding tab indicator (auto-scroll active tab), 3D auto-sizing flashcard flip + swipe
- Tablet & mobile reflow (3-state grids, card-reflow tables, compact transport bar, >=44px targets)
- Multi-device Share modal: 1-click offline HTML download (with optional progress snapshot),
  Web Share API file transfer, Progress Export/Import JSON, and live QR via --serve-qr
- Dedicated synced 'Simulasi Paparan' tab (flexible 5/10/15/20 min, optional WebP/PNG slide previews)
- Optional official schedule card (Zoom / room / session / dress code via pack.meta.schedule)
- Comprehensive Q&A cards (>=50 core + 72 universal + 18 bonus) WITH deep notes & follow-up answers
- Official lecturer portrait support (`photo_data_uri` / `photo_url`) with monogram fallback
- Full 'Kamus Utuh Pra-Sempro' (search, category filters, Mode Baca Utuh + Flashcard 3D, localStorage
  mastery tracking, and verified PDF provenance boxes: PDF_VERIFIED / PDF_SUMMARY / Daftar Pustaka)
- Zero external CDN dependencies, full keyboard accessibility, WCAG AA contrast, @media print PDF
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
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="theme-color" content="#FFFCF7">
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%23C2410C'/%3E%3Ctext x='50%25' y='54%25' dominant-baseline='middle' text-anchor='middle' font-family='system-ui,sans-serif' font-size='36' font-weight='700' fill='white'%3ES%3C/text%3E%3C/svg%3E">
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
    --accent: #C2410C;
    --accent-bright: #EA580C;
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
  html { scroll-behavior: smooth; overflow-x: clip; }
  body {
    margin: 0;
    padding: 0;
    background: var(--bg);
    color: var(--ink);
    font-family: var(--font-sans);
    font-size: 15px;
    line-height: 1.6;
    -webkit-font-smoothing: antialiased;
    overflow-x: clip;
    transition: background 0.35s var(--ease), color 0.35s var(--ease);
  }
  img { max-width: 100%; }
  button, input, select, textarea { font: inherit; color: inherit; }
  button, summary, select, [role="tab"], a[href] { cursor: pointer; }
  button:disabled, select:disabled { cursor: not-allowed; opacity: 0.55; }
  button:focus-visible, a:focus-visible, input:focus-visible, select:focus-visible, textarea:focus-visible, [tabindex]:focus-visible {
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
    background: color-mix(in srgb, var(--bg) 88%, transparent);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border-bottom: 1px solid var(--border);
    padding-top: env(safe-area-inset-top, 0px);
  }
  .topbar-inner {
    max-width: 1240px;
    margin: 0 auto;
    padding: 11px max(18px, env(safe-area-inset-right, 0px)) 11px max(18px, env(safe-area-inset-left, 0px));
    display: flex;
    align-items: center;
    gap: 10px 14px;
    justify-content: space-between;
    flex-wrap: wrap;
  }
  .brand {
    display: flex;
    align-items: center;
    gap: 10px;
    font-weight: 600;
    letter-spacing: -0.02em;
    font-size: 15.5px;
    min-width: 0;
  }
  .brand > div:last-child { min-width: 0; }
  .brand-title-txt { display: block; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .brand-mark {
    width: 34px; height: 34px;
    border-radius: 11px;
    background: linear-gradient(135deg, #EA580C, #B83B00);
    color: #fff;
    display: grid;
    place-items: center;
    font-weight: 700;
    font-size: 15px;
    flex-shrink: 0;
    box-shadow: 0 6px 18px rgba(194, 65, 12, 0.28);
  }
  .brand-sub { font-size: 11px; font-weight: 500; color: var(--ink-muted); letter-spacing: 0.04em; text-transform: uppercase; display: block; line-height: 1.15; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .top-actions { display: flex; gap: 7px; align-items: center; flex-wrap: nowrap; }

  .tab-strip-wrap {
    max-width: 1240px;
    margin: 0 auto;
    padding: 0 max(16px, env(safe-area-inset-right, 0px)) 10px max(16px, env(safe-area-inset-left, 0px));
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
    scrollbar-width: none;
    scroll-padding-inline: 16px;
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
    padding: 24px max(20px, env(safe-area-inset-right, 0px)) 72px max(20px, env(safe-area-inset-left, 0px));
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
    padding: 38px 40px;
    overflow: hidden;
    box-shadow: var(--shadow-md);
    display: grid;
    grid-template-columns: minmax(0, 1.45fr) minmax(0, 0.85fr);
    gap: 28px;
    align-items: center;
  }
  .hero > * { min-width: 0; }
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
  .hero-dot { width: 7px; height: 7px; border-radius: 50%; background: var(--accent-bright); flex-shrink: 0; animation: pulseDot 2s ease-in-out infinite; }
  @keyframes pulseDot {
    0%, 100% { transform: scale(1); opacity: 1; }
    50% { transform: scale(1.4); opacity: 0.55; }
  }
  .hero h1 {
    font-family: var(--font-display);
    font-size: clamp(22px, 3.2vw, 40px);
    font-weight: 300;
    line-height: 1.18;
    letter-spacing: -0.025em;
    margin: 0 0 14px;
    color: var(--ink);
    overflow-wrap: break-word;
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
  .grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }
  .grid-3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }
  .grid-2 > *, .grid-3 > *, .sim-layout > *, .dosen-grid > *, .gloss-grid > * { min-width: 0; }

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
    grid-template-columns: minmax(0, 1.35fr) minmax(0, 0.65fr);
    gap: 18px;
    align-items: start;
  }
  .sim-stage-col { min-width: 0; display: flex; flex-direction: column; }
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
    min-width: 44px; min-height: 38px; padding: 6px 12px; border-radius: 10px;
    border: 1px solid var(--border); background: var(--surface);
    font-size: 12px; font-weight: 600; color: var(--ink-muted);
    white-space: nowrap; flex-shrink: 0;
    transition: all 0.22s var(--ease);
  }
  .sim-dot-btn.active { background: var(--accent); color: var(--accent-ink); border-color: var(--accent); transform: translateY(-2px); }
  .sim-dot-btn.done { background: var(--green-bg); color: var(--green-fg); border-color: var(--green-bd); }
  .sim-meta-row { display: flex; justify-content: space-between; flex-wrap: wrap; gap: 4px 12px; font-size: 12px; opacity: .82; margin-bottom: 6px; }
  .sim-nav-btns { display: flex; gap: 8px; flex-wrap: wrap; justify-content: center; width: 100%; }
  .sim-controls-hint { font-size: 12px; color: var(--ink-muted); margin: 4px 0 0; }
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
    font-size: 12px; color: var(--ink-muted); overflow-wrap: anywhere;
  }

  /* ---------- 3D Flashcard Mode (Auto-Sizing Grid Faces) ---------- */
  .flash-stage { perspective: 1400px; max-width: 780px; margin: 18px auto; }
  .flash-card {
    position: relative; width: 100%; min-height: 320px;
    display: grid;
    transform-style: preserve-3d;
    transition: transform 0.62s var(--ease);
    cursor: pointer;
    touch-action: pan-y;
    user-select: none;
  }
  .flash-card.flipped { transform: rotateY(180deg); }
  .flash-face {
    grid-area: 1 / 1;
    width: 100%;
    backface-visibility: hidden; -webkit-backface-visibility: hidden;
    border-radius: var(--radius-lg); padding: 30px 32px; border: 1px solid var(--border);
    box-shadow: var(--shadow-lg); display: flex; flex-direction: column; justify-content: space-between;
    gap: 14px; overflow-wrap: break-word;
  }
  .flash-front {
    background: linear-gradient(145deg, var(--bg-tint), var(--surface));
    color: var(--ink);
  }
  .flash-back {
    background: var(--espresso);
    color: var(--espresso-ink);
    transform: rotateY(180deg);
    pointer-events: none;
  }
  .flash-card.flipped .flash-front { pointer-events: none; }
  .flash-card.flipped .flash-back { pointer-events: auto; }
  [data-theme="dark"] .flash-back { background: #26150B; color: #FFF6EB; border-color: var(--border-strong); }
  .flash-q { font-family: var(--font-display); font-size: clamp(19px, 2.4vw, 24px); font-weight: 300; line-height: 1.32; letter-spacing: -0.02em; margin: 8px 0; }
  .flash-controls { display: flex; justify-content: center; flex-wrap: wrap; gap: 8px; margin-top: 14px; }
  .flash-hint-touch { font-size: 12px; color: var(--ink-muted); }

  /* ---------- Lecturer Portrait Cards ---------- */
  .dosen-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 18px; }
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
  .gloss-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 290px), 1fr)); gap: 14px; }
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
  .gloss-src-file { font-size: 10.8px; color: var(--ink-muted); overflow-wrap: anywhere; }
  .gloss-src-snip { font-family: var(--font-serif); font-size: 11.3px; color: var(--ink-muted); font-style: italic; margin-top: 1px; line-height: 1.48; overflow-wrap: anywhere; }
  .gloss-foot {
    display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap;
    border-top: 1px dashed var(--border); padding-top: 8px; margin-top: auto; font-size: 11.5px; color: var(--ink-muted);
  }
  .gloss-grid.flash-mode { grid-template-columns: repeat(auto-fill, minmax(min(100%, 260px), 1fr)); }
  .gloss-grid.flash-mode .gloss-card { perspective: 1000px; min-height: 230px; cursor: pointer; display: grid; }
  .gloss-inner { position: relative; width: 100%; display: grid; transform-style: preserve-3d; transition: transform 0.55s var(--ease); }
  .gloss-card.flipped .gloss-inner { transform: rotateY(180deg); }
  .gloss-face {
    grid-area: 1 / 1; width: 100%; backface-visibility: hidden; -webkit-backface-visibility: hidden;
    border-radius: var(--radius); padding: 18px; border: 1px solid var(--border);
    display: flex; flex-direction: column; justify-content: space-between; gap: 10px;
    overflow-wrap: break-word;
  }
  .gloss-front { background: linear-gradient(145deg, var(--surface), var(--bg-cream)); }
  .gloss-back { background: var(--espresso); color: var(--espresso-ink); transform: rotateY(180deg); font-size: 12.6px; line-height: 1.48; pointer-events: none; }
  .gloss-card.flipped .gloss-front { pointer-events: none; }
  .gloss-card.flipped .gloss-back { pointer-events: auto; }
  [data-theme="dark"] .gloss-back { background: #2A170C; color: #FFF6EB; border-color: var(--border-strong); }
  .sim-preview-img { width: 100%; height: auto; border-radius: 14px; display: block; box-shadow: 0 12px 30px rgba(0,0,0,0.35); margin-bottom: 14px; }
  .sched-card {
    background: linear-gradient(120deg, var(--surface), var(--bg-cream));
    border: 1px solid var(--border); border-left: 4px solid #002060;
    border-radius: var(--radius); padding: 18px 22px; margin-top: 18px;
    display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 200px), 1fr)); gap: 12px 18px;
    font-size: 13.5px; overflow-wrap: break-word;
  }
  [data-theme="dark"] .sched-card { border-left-color: #93C5FD; }

  /* ---------- Share / Multi-Device Modal & Toast ---------- */
  .modal-backdrop {
    position: fixed; inset: 0; z-index: 120;
    background: rgba(19, 11, 6, 0.56);
    backdrop-filter: blur(6px); -webkit-backdrop-filter: blur(6px);
    display: grid; place-items: center;
    padding: max(16px, env(safe-area-inset-top, 0px)) max(16px, env(safe-area-inset-right, 0px)) max(16px, env(safe-area-inset-bottom, 0px)) max(16px, env(safe-area-inset-left, 0px));
    overflow-y: auto;
  }
  .modal-backdrop[hidden] { display: none; }
  .modal-card {
    width: min(100%, 560px);
    max-height: calc(100dvh - 36px);
    overflow-y: auto;
    background: var(--surface); color: var(--ink);
    border: 1px solid var(--border); border-radius: var(--radius-lg);
    padding: 24px 24px 20px; box-shadow: var(--shadow-lg);
    animation: panelEnter 0.28s var(--ease) both;
  }
  .modal-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 12px; margin-bottom: 14px; }
  .modal-head h2 { font-family: var(--font-display); font-size: 21px; font-weight: 600; margin: 0; letter-spacing: -0.02em; }
  .modal-close {
    width: 38px; height: 38px; min-width: 38px; border-radius: 999px;
    border: 1px solid var(--border-strong); background: var(--surface-2); color: var(--ink);
    font-size: 18px; line-height: 1; display: grid; place-items: center;
  }
  .share-section {
    border: 1px solid var(--border); background: var(--surface-2);
    border-radius: 16px; padding: 14px 16px; margin-bottom: 12px;
  }
  .share-section h3 { font-size: 13.5px; font-weight: 650; margin: 0 0 6px; color: var(--ink); }
  .share-section p { font-size: 12.8px; color: var(--ink-muted); margin: 0 0 10px; line-height: 1.5; }
  .share-check { display: flex; align-items: center; gap: 8px; font-size: 12.8px; color: var(--ink-soft); margin-bottom: 10px; cursor: pointer; }
  .share-check input { width: 18px; height: 18px; accent-color: var(--accent); flex-shrink: 0; }
  .share-row { display: flex; flex-wrap: wrap; gap: 8px; }
  .share-qr-wrap { text-align: center; background: #FFFFFF; border: 1px solid var(--border); border-radius: 14px; padding: 12px; margin-bottom: 10px; }
  .share-qr-wrap svg { width: min(210px, 60vw); height: auto; display: block; margin: 0 auto; }
  .share-cmd {
    display: block; font-family: var(--font-mono); font-size: 12px;
    background: var(--bg); border: 1px solid var(--border); border-radius: 10px;
    padding: 9px 11px; overflow-wrap: anywhere; margin-bottom: 8px; color: var(--ink-soft);
  }
  .toast {
    position: fixed; left: 50%; bottom: max(20px, env(safe-area-inset-bottom, 0px));
    transform: translate(-50%, 16px); opacity: 0; pointer-events: none; z-index: 150;
    background: var(--espresso); color: var(--espresso-ink);
    padding: 10px 18px; border-radius: 999px; font-size: 13px; font-weight: 500;
    box-shadow: var(--shadow-lg); max-width: calc(100vw - 28px); text-align: center;
    transition: opacity 0.25s var(--ease), transform 0.25s var(--ease);
  }
  .toast.show { opacity: 1; transform: translate(-50%, 0); }

  /* ---------- Responsive (3-State: Desktop >=1080, Tablet 680-1079, Phone <680) ---------- */
  @media (max-width: 1079px) {
    .hero { grid-template-columns: 1fr; padding: 28px 24px; gap: 22px; }
    .dosen-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .grid-3 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .sim-layout { grid-template-columns: 1fr; }
    /* Compact horizontal transport card directly usable right below slide preview */
    .sim-controls-card {
      order: -1;
      display: grid;
      grid-template-columns: auto minmax(0, 1fr);
      grid-template-rows: auto auto;
      gap: 10px 18px;
      align-items: center;
      text-align: left;
      padding: 16px 20px;
    }
    .sim-controls-card .section-kicker { display: none; }
    .sim-ring-box { width: 96px; height: 96px; grid-row: 1 / 3; }
    .sim-ring-box svg { width: 96px; height: 96px; }
    .sim-clock { font-size: 22px; }
    .sim-clock-sub { font-size: 10px; margin-top: 2px; }
    .sim-nav-btns { justify-content: flex-start; }
    .sim-controls-hint { margin: 0; font-size: 11.5px; }
    #btnSimReset { justify-self: start; }
  }
  @media (max-width: 720px) {
    /* Reflow wide tables into stacked labeled cards on phones (zero sideways scroll) */
    .table-wrap { background: transparent; border: none; overflow: visible; }
    .table-wrap table, .table-wrap thead, .table-wrap tbody, .table-wrap tr, .table-wrap td { display: block; width: 100%; }
    .table-wrap thead { display: none; }
    .table-wrap tbody tr {
      background: var(--surface); border: 1px solid var(--border);
      border-radius: var(--radius); padding: 12px 14px; margin-bottom: 10px;
      box-shadow: var(--shadow-sm);
    }
    .table-wrap td {
      padding: 6px 0; border-bottom: 1px dashed var(--border);
      overflow-wrap: anywhere;
    }
    .table-wrap td:last-child { border-bottom: none; padding-bottom: 0; }
    .table-wrap td::before {
      content: attr(data-label);
      display: block; font-size: 10.5px; font-weight: 700; letter-spacing: 0.08em;
      text-transform: uppercase; color: var(--accent); margin-bottom: 2px;
    }
  }
  @media (max-width: 679px) {
    .topbar-inner { padding: 8px 12px; gap: 8px; flex-wrap: nowrap; }
    .brand-mark { width: 30px; height: 30px; border-radius: 9px; font-size: 13.5px; }
    .brand-title-txt { font-size: 14px; }
    .brand-sub { display: none; }
    .top-actions { gap: 5px; flex-shrink: 0; }
    .top-actions .btn-sm { padding: 6px 10px; font-size: 12px; min-height: 38px; }
    .hide-xs { display: none; }
    .tab-strip-wrap { padding: 0 12px 8px; }
    .tab-btn { padding: 8px 12px; font-size: 12.5px; min-height: 40px; }
    main { padding: 16px max(12px, env(safe-area-inset-right, 0px)) 56px max(12px, env(safe-area-inset-left, 0px)); }
    .hero { padding: 20px 16px; border-radius: 20px; gap: 18px; }
    .hero-stats-card { padding: 16px; }
    .hero-ctas .btn { flex: 1 1 auto; justify-content: center; min-height: 44px; }
    .section-head { margin: 22px 0 12px; gap: 10px; }
    .section-head h2 { font-size: 20px; }
    .grid-2, .grid-3, .dosen-grid { grid-template-columns: 1fr; gap: 12px; }
    .card, .qa-card, .gloss-read-card { padding: 15px 14px; border-radius: 16px; }
    .qa-q { font-size: 16px; }
    .pitch-box { padding: 16px 16px; }
    .pitch-text { font-size: 15.5px; }
    .sim-stage { padding: 18px 16px; min-height: auto; border-radius: 20px; }
    .sim-controls-card {
      grid-template-columns: 1fr;
      justify-items: center;
      text-align: center;
      padding: 14px 14px;
      gap: 10px;
    }
    .sim-ring-box { width: 84px; height: 84px; grid-row: auto; }
    .sim-ring-box svg { width: 84px; height: 84px; }
    .sim-clock { font-size: 20px; }
    .sim-nav-btns { justify-content: center; }
    .sim-nav-btns .btn { flex: 1 1 auto; justify-content: center; min-height: 44px; padding: 8px 10px; font-size: 13px; }
    #btnSimReset { justify-self: center; }
    .sim-controls-hint { display: none; }
    .toolbar { padding: 12px; gap: 8px; }
    .toolbar input[type="search"], .gloss-search { flex: 1 1 100%; min-width: 0; font-size: 16px; min-height: 44px; }
    .toolbar select { flex: 1 1 calc(50% - 4px); min-width: 0; font-size: 16px; min-height: 44px; }
    #revSec { flex: 1 1 40%; }
    #btnAddRev { flex: 1 1 55%; justify-content: center; min-height: 44px; }
    .dosen-hero { padding: 18px 16px; gap: 12px; }
    .dosen-photo-wrap { width: 68px; height: 80px; border-radius: 13px; }
    .flash-face { padding: 20px 18px; border-radius: 20px; }
    .flash-controls .btn { flex: 1 1 calc(50% - 4px); justify-content: center; min-height: 44px; }
    .modal-card { padding: 18px 16px; border-radius: 20px; }
    .share-row .btn { flex: 1 1 100%; justify-content: center; min-height: 44px; }
    .studio-footer { padding: 16px 14px max(28px, env(safe-area-inset-bottom, 0px)); }
  }
  @media (pointer: coarse) {
    .btn, .tab-btn, .gloss-cat-btn, .sim-dot-btn, .modal-close { min-height: 44px; }
    .top-actions .btn-sm { min-height: 40px; }
    .qa-head .btn-sm { min-height: 40px; }
  }
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }
    .orb { display: none; }
  }
  .studio-footer {
    max-width: 1240px;
    margin: 36px auto 0;
    padding: 18px max(20px, env(safe-area-inset-right, 0px)) max(34px, env(safe-area-inset-bottom, 0px)) max(20px, env(safe-area-inset-left, 0px));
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
    .topbar, .ambient-wrap, .no-print, .hero-ctas, .toolbar, .flash-controls, .sim-controls-card, .sim-strip, .modal-backdrop, .toast { display: none !important; }
    .panel { display: block !important; page-break-after: always; }
    .reveal { opacity: 1 !important; transform: none !important; }
    body { background: #fff !important; color: #000 !important; font-size: 11px; }
    .table-wrap { border: 1px solid #ccc !important; overflow: visible !important; }
    .table-wrap table { display: table !important; }
    .table-wrap thead { display: table-header-group !important; }
    .table-wrap tbody { display: table-row-group !important; }
    .table-wrap tr { display: table-row !important; border: none !important; box-shadow: none !important; padding: 0 !important; margin: 0 !important; }
    .table-wrap td { display: table-cell !important; padding: 6px 8px !important; border-bottom: 1px solid #ddd !important; }
    .table-wrap td::before { content: none !important; }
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
      <div class="brand-mark" aria-hidden="true">S</div>
      <div>
        <span class="brand-title-txt">Sempro Defense Studio</span>
        <span class="brand-sub" id="brandSub">PKN STAN · Offline Companion</span>
      </div>
    </div>
    <div class="top-actions no-print">
      <button type="button" class="btn btn-sm btn-primary" id="btnShare" aria-haspopup="dialog" aria-controls="shareModal" title="Bagikan, unduh, atau buka di HP">Bagikan<span class="hide-xs"> / HP</span></button>
      <button type="button" class="btn btn-sm" id="btnTheme" aria-label="Ganti tema terang atau gelap" title="Ganti tema terang/gelap">Gelap</button>
      <button type="button" class="btn btn-sm btn-dark hide-xs" onclick="window.print()">Cetak PDF</button>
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
          <button type="button" class="btn btn-primary" onclick="switchTab('simulasi')">Mulai Simulasi Paparan</button>
          <button type="button" class="btn" onclick="switchTab('qa')">Pelajari Bank Q&amp;A</button>
          <button type="button" class="btn" onclick="switchTab('dosen')">Kenali Panel Dosen</button>
          <button type="button" class="btn" onclick="openShareModal()">Buka di HP</button>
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
      <div class="sim-stage-col">
        <div class="sim-stage" id="simStage">
          <div>
            <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
              <span class="sim-code" id="simCode">SLIDE 01</span>
              <span style="font-size:12px;opacity:.82" id="simSection">Pembuka</span>
            </div>
            <h3 class="sim-title" id="simTitle">Memuat slide...</h3>
            <ul class="sim-bullets" id="simBullets"></ul>
          </div>
          <div>
            <div class="sim-meta-row">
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
          <svg viewBox="0 0 176 176" aria-hidden="true"><circle class="sim-ring-bg" cx="88" cy="88" r="78"></circle><circle class="sim-ring-fg" id="simRingFg" cx="88" cy="88" r="78" stroke-dasharray="490.1" stroke-dashoffset="0"></circle></svg>
          <div class="sim-ring-center">
            <div class="sim-clock" id="simSlideClock">01:00</div>
            <div class="sim-clock-sub" id="simTargetLbl">Target 01:00</div>
          </div>
        </div>
        <div class="sim-nav-btns">
          <button type="button" class="btn" id="btnSimPrev">&larr; Sebelum</button>
          <button type="button" class="btn btn-primary" id="btnSimPlay">Mulai</button>
          <button type="button" class="btn" id="btnSimNext">Lanjut &rarr;</button>
        </div>
        <button type="button" class="btn btn-sm" id="btnSimReset">Reset Simulasi</button>
        <p class="sim-controls-hint">Pintasan keyboard: <strong>&larr; / &rarr;</strong> pindah slide, <strong>Spasi</strong> mulai/jeda timer.</p>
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
      <input type="search" id="qaSearch" aria-label="Cari pertanyaan Bank Q&A" placeholder="Cari pertanyaan, konsep, rumus, atau nama penulis...">
      <select id="qaDiff" aria-label="Filter level kesulitan Q&A"><option value="">Semua Level</option><option value="hijau">Hijau (Standar)</option><option value="kuning">Kuning (Kritis)</option><option value="merah">Merah (Killer)</option></select>
      <select id="qaSec" aria-label="Filter bab Q&A"><option value="">Semua Bab</option></select>
      <select id="qaStatus" aria-label="Filter status progres Q&A"><option value="">Semua Progres</option><option value="mastered">Dikuasai</option><option value="review">Perlu Latihan</option><option value="unseen">Belum Ditandai</option></select>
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
      <input type="search" id="arsipSearch" aria-label="Cari pola pertanyaan arsip" placeholder="Cari pola pertanyaan, metode, teori, atau isu terkini...">
      <select id="arsipDiff" aria-label="Filter level pola arsip"><option value="">Semua Level</option><option value="hijau">Hijau</option><option value="kuning">Kuning</option><option value="merah">Merah</option><option value="biru">Biru (Bonus)</option></select>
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
        <input type="search" class="gloss-search" id="glossSearch" aria-label="Cari istilah di Kamus Pra-Sempro" placeholder="Cari istilah, singkatan, atau konsep asing...">
        <button type="button" class="btn btn-sm" id="glossTodoBtn">Belum Dipahami Saja</button>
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
      <input type="search" id="revInput" aria-label="Tulis catatan revisi baru" placeholder="Catat revisi baru dari dosen pembahas saat Sempro berlangsung...">
      <select id="revSec" aria-label="Pilih bab untuk revisi baru"><option>Bab I</option><option>Bab II</option><option>Bab III</option><option>Data / Slide</option></select>
      <button type="button" class="btn btn-primary btn-sm" id="btnAddRev">+ Tambah Catatan</button>
    </div>
    <div id="revList" class="qa-list"></div>
  </section>
</main>

<footer class="studio-footer no-print">
  <span>Data tersimpan lokal di perangkatmu &middot; Bebas dipakai offline</span>
  <span>Opsional: bantu biaya token AI pengembang di <a href="https://saweria.co/adamfadhlurahman" target="_blank" rel="noopener noreferrer">Saweria</a></span>
</footer>

<div class="modal-backdrop no-print" id="shareModal" hidden>
  <div class="modal-card" role="dialog" aria-modal="true" aria-labelledby="shareModalTitle">
    <div class="modal-head">
      <div>
        <div class="section-kicker" style="margin-bottom:2px">Akses HP &amp; Tablet</div>
        <h2 id="shareModalTitle">Bagikan / Buka di Perangkat Lain</h2>
      </div>
      <button type="button" class="modal-close" id="btnCloseShare" aria-label="Tutup jendela bagikan">&times;</button>
    </div>

    <div class="share-section" id="shareQrSection" hidden>
      <h3>Scan QR Wi-Fi Lokal</h3>
      <p>Pastikan HP/tablet berada di jaringan Wi-Fi yang sama dengan laptop, lalu arahkan kamera ke QR ini.</p>
      <div class="share-qr-wrap" id="shareQrBox"></div>
      <div class="share-cmd" id="shareLanUrl"></div>
      <div class="share-row">
        <button type="button" class="btn btn-primary btn-sm" id="btnCopyLanUrl">Salin Tautan Wi-Fi</button>
      </div>
    </div>

    <div class="share-section">
      <h3>1. Unduh / Kirim File HTML Offline</h3>
      <p>Semua materi, foto dosen, dan preview slide ikut tersimpan dalam 1 file. Bisa dikirim lewat WhatsApp, Telegram Saved Messages, Google Drive, atau AirDrop lalu dibuka offline di Chrome/Safari.</p>
      <label class="share-check">
        <input type="checkbox" id="chkIncludeProgress" checked>
        <span>Sertakan progres latihan, kamus &amp; catatan revisi saat ini</span>
      </label>
      <div class="share-row">
        <button type="button" class="btn btn-primary" id="btnDownloadHtml">Unduh File HTML</button>
        <button type="button" class="btn" id="btnNativeShare" hidden>Kirim Langsung</button>
      </div>
    </div>

    <div class="share-section">
      <h3>2. Pindahkan Progres Antar Perangkat (JSON)</h3>
      <p>Sudah latihan di laptop dan mau lanjut di HP (atau sebaliknya)? Ekspor progres kecilnya saja, lalu impor di perangkat tujuan.</p>
      <div class="share-row">
        <button type="button" class="btn" id="btnExportProgress">Export Progres JSON</button>
        <button type="button" class="btn" id="btnImportProgress">Import Progres JSON</button>
        <input type="file" id="inpImportProgress" accept="application/json,.json" hidden>
      </div>
    </div>

    <div class="share-section" id="shareQrHintSection">
      <h3>3. Mau Pakai QR Code dari Laptop (Tanpa Setting)?</h3>
      <p>File <code>file://</code> offline tidak bisa jadi tautan HP secara langsung. Untuk membuka lewat scan QR di Wi-Fi yang sama, minta AI atau jalankan 1 perintah ini di laptop:</p>
      <code class="share-cmd" id="shareCliCmd">python scripts/share_sempro.py "06. Output PPTX/Sempro_Defense_Studio.html"</code>
      <div class="share-row">
        <button type="button" class="btn btn-sm" id="btnCopyCliCmd">Salin Perintah QR</button>
      </div>
    </div>

    <div class="share-row" style="margin-top:4px;justify-content:space-between;align-items:center">
      <button type="button" class="btn btn-sm" onclick="window.print()">Cetak / Simpan PDF</button>
      <button type="button" class="btn btn-sm" id="btnDoneShare">Selesai</button>
    </div>
  </div>
</div>

<div class="toast no-print" id="toast" role="status" aria-live="polite"></div>

<script id="semproSeedState" type="application/json">null</script>
<script>
const PACK = __PACK_JSON__;
const BANK = __BANK_JSON__;
const PROFILE = __PROFILE_JSON__;
const SLIDE_IMGS = __SLIDE_IMGS_JSON__;
const STORAGE_KEY = "sempro_studio_v3_5_" + (PACK.meta?.npm || "default");

function readSeedState() {
  try {
    const el = document.getElementById("semproSeedState");
    if (!el || !el.textContent) return null;
    const parsed = JSON.parse(el.textContent);
    return (parsed && typeof parsed === "object") ? parsed : null;
  } catch (e) { return null; }
}
const _storedState = (() => {
  try { return JSON.parse(localStorage.getItem(STORAGE_KEY) || "null"); } catch (e) { return null; }
})();
const _seedState = readSeedState();
const _baseState = (() => {
  if (_storedState && _seedState) {
    return (Number(_seedState.savedAt || 0) > Number(_storedState.savedAt || 0)) ? _seedState : _storedState;
  }
  return _storedState || _seedState || {};
})();

const state = Object.assign({
  theme: "light",
  qaProgress: {},   // id -> "mastered" | "review"
  glossDone: {},    // term -> true
  revisions: (PACK.revision_checklist || []).map(r => ({...r})),
  simDone: {},
  savedAt: 0
}, _baseState);

function saveState() {
  state.savedAt = Date.now();
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify({
      theme: state.theme,
      qaProgress: state.qaProgress,
      glossDone: state.glossDone,
      revisions: state.revisions,
      simDone: state.simDone,
      savedAt: state.savedAt
    }));
  } catch (e) {}
  updateMasteryUI();
}
let _toastTimer = null;
function showToast(msg) {
  const t = document.getElementById("toast");
  if (!t) return;
  t.textContent = msg;
  t.classList.add("show");
  clearTimeout(_toastTimer);
  _toastTimer = setTimeout(() => t.classList.remove("show"), 2600);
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
  const btn = document.getElementById("btnTheme");
  btn.textContent = t === "dark" ? "Terang" : "Gelap";
  const tc = document.querySelector('meta[name="theme-color"]');
  if (tc) tc.setAttribute("content", t === "dark" ? "#130B06" : "#FFFCF7");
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
  document.querySelectorAll(".tab-btn").forEach(b => {
    const sel = b.dataset.tab === id;
    b.setAttribute("aria-selected", sel ? "true" : "false");
    if (sel && typeof b.scrollIntoView === "function") {
      b.scrollIntoView({ behavior: "smooth", inline: "center", block: "nearest" });
    }
  });
  document.querySelectorAll(".panel").forEach(p => p.classList.toggle("active", p.id === "tab-" + id));
  requestAnimationFrame(moveTabIndicator);
  window.scrollTo({ top: 0, behavior: "smooth" });
  triggerReveals();
}
document.querySelectorAll(".tab-btn").forEach(b => b.addEventListener("click", () => switchTab(b.dataset.tab)));
window.addEventListener("resize", moveTabIndicator);
window.addEventListener("load", moveTabIndicator);
if (document.fonts && document.fonts.ready) document.fonts.ready.then(moveTabIndicator);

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
    <td data-label="RM"><span class="pill pill-info">${esc(g.rm_id)}</span></td>
    <td data-label="Rumusan Masalah">${esc(g.research_question)}</td>
    <td data-label="Tujuan">${esc(g.objective)}</td>
    <td data-label="Variabel / Data"><strong>${esc(g.variables_or_criteria)}</strong><br><span style="font-size:12px;color:var(--ink-muted)">${esc(g.data_source)}</span></td>
    <td data-label="Metode & Output">${esc(g.method)}<br><span style="font-size:12px;color:var(--ink-muted)">&rarr; ${esc(g.expected_output)}</span></td>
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
  const activeDot = document.querySelector(".sim-dot-btn.active");
  if (activeDot && typeof activeDot.scrollIntoView === "function") {
    activeDot.scrollIntoView({ behavior: "smooth", inline: "center", block: "nearest" });
  }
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
    <td data-label="Klaim Kunci"><strong>${esc(v.claim)}</strong></td>
    <td data-label="Sumber & Halaman PDF">${esc(v.citation)}<br><span style="font-size:11.5px;color:var(--ink-muted)">${esc(v.pdf_file)} · ${esc(v.page)}</span></td>
    <td data-label="Cuplikan Terverifikasi" style="font-family:var(--font-serif);font-size:13px">${esc(v.excerpt)}</td>
    <td data-label="Posisi"><span class="pill pill-neutral">${esc(v.used_in)}</span></td>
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
            <button type="button" class="btn btn-sm gloss-toggle-btn ${isDone ? 'btn-primary' : ''}" data-term="${esc(g.term)}">${isDone ? '✓ Sudah Paham' : 'Tandai Paham'}</button>
          </div>
        </article>`;
    }).join("");
    grid.querySelectorAll(".gloss-toggle-btn").forEach(btn => {
      btn.addEventListener("click", () => toggleGlossDone(btn.dataset.term));
    });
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

/* ---------- Multi-Device Share Modal, Export/Import & Touch Swipe ---------- */
let _lastFocusEl = null;
function buildStandaloneHtml(includeProgress) {
  const clone = document.documentElement.cloneNode(true);
  const modalEl = clone.querySelector("#shareModal");
  if (modalEl) modalEl.setAttribute("hidden", "");
  const qrSec = clone.querySelector("#shareQrSection");
  if (qrSec) qrSec.setAttribute("hidden", "");
  const qrBox = clone.querySelector("#shareQrBox");
  if (qrBox) qrBox.innerHTML = "";
  const toastEl = clone.querySelector("#toast");
  if (toastEl) { toastEl.classList.remove("show"); toastEl.textContent = ""; }
  const seedEl = clone.querySelector("#semproSeedState");
  if (seedEl) {
    const snap = includeProgress ? {
      theme: state.theme,
      qaProgress: state.qaProgress,
      glossDone: state.glossDone,
      revisions: state.revisions,
      simDone: state.simDone,
      savedAt: Date.now()
    } : null;
    seedEl.textContent = JSON.stringify(snap).replace(/</g, "\\u003c");
  }
  return "<!DOCTYPE html>\n" + clone.outerHTML;
}
function getShareFileName() {
  const slug = String(PACK.meta?.npm || "offline").replace(/[^A-Za-z0-9_-]/g, "");
  return `Sempro_Defense_Studio_${slug || "offline"}.html`;
}
function openShareModal() {
  _lastFocusEl = document.activeElement;
  const m = document.getElementById("shareModal");
  m.hidden = false;
  document.body.style.overflow = "hidden";
  document.getElementById("btnCloseShare").focus();
}
function closeShareModal() {
  const m = document.getElementById("shareModal");
  if (m.hidden) return;
  m.hidden = true;
  document.body.style.overflow = "";
  if (_lastFocusEl && typeof _lastFocusEl.focus === "function") _lastFocusEl.focus();
}
document.getElementById("btnShare").addEventListener("click", openShareModal);
document.getElementById("btnCloseShare").addEventListener("click", closeShareModal);
document.getElementById("btnDoneShare").addEventListener("click", closeShareModal);
document.getElementById("shareModal").addEventListener("click", e => {
  if (e.target.id === "shareModal") closeShareModal();
});
document.getElementById("btnDownloadHtml").addEventListener("click", () => {
  const inc = document.getElementById("chkIncludeProgress").checked;
  downloadFile(getShareFileName(), buildStandaloneHtml(inc), "text/html;charset=utf-8");
  showToast(inc ? "HTML + progres berhasil diunduh!" : "File HTML offline berhasil diunduh!");
});
document.getElementById("btnCopyCliCmd").addEventListener("click", () => {
  const cmd = document.getElementById("shareCliCmd").textContent;
  navigator.clipboard?.writeText(cmd).then(() => showToast("Perintah QR disalin!"), () => showToast("Salin manual perintah di kotak."));
});
document.getElementById("btnExportProgress").addEventListener("click", () => {
  const payload = {
    schema: "sempro_studio_progress_v1",
    npm: PACK.meta?.npm || "",
    savedAt: Date.now(),
    theme: state.theme,
    qaProgress: state.qaProgress,
    glossDone: state.glossDone,
    revisions: state.revisions,
    simDone: state.simDone
  };
  downloadFile(`sempro_progress_${PACK.meta?.npm || "backup"}.json`, JSON.stringify(payload, null, 2), "application/json");
  showToast("Progres berhasil diekspor!");
});
document.getElementById("btnImportProgress").addEventListener("click", () => document.getElementById("inpImportProgress").click());
document.getElementById("inpImportProgress").addEventListener("change", e => {
  const f = e.target.files && e.target.files[0];
  if (!f) return;
  const reader = new FileReader();
  reader.onload = () => {
    try {
      const data = JSON.parse(String(reader.result || "{}"));
      if (typeof data !== "object" || !data) throw new Error("Format tidak valid");
      if (data.qaProgress && typeof data.qaProgress === "object") state.qaProgress = Object.assign({}, state.qaProgress, data.qaProgress);
      if (data.glossDone && typeof data.glossDone === "object") state.glossDone = Object.assign({}, state.glossDone, data.glossDone);
      if (data.simDone && typeof data.simDone === "object") state.simDone = Object.assign({}, state.simDone, data.simDone);
      if (Array.isArray(data.revisions)) state.revisions = data.revisions;
      if (data.theme === "dark" || data.theme === "light") applyTheme(data.theme);
      saveState(); updateGlossProgress(); renderQA(); renderGlossary(); renderRev(); renderSim();
      showToast("Progres berhasil diimpor!");
    } catch (err) {
      showToast("Gagal membaca file JSON progres.");
    }
    e.target.value = "";
  };
  reader.readAsText(f);
});

// Show Web Share API button when device browser supports sharing HTML files
(() => {
  const btn = document.getElementById("btnNativeShare");
  if (!navigator.share || !navigator.canShare) return;
  try {
    const probe = new File(["ok"], "probe.html", { type: "text/html" });
    if (navigator.canShare({ files: [probe] })) {
      btn.hidden = false;
      btn.addEventListener("click", async () => {
        try {
          const inc = document.getElementById("chkIncludeProgress").checked;
          const file = new File([buildStandaloneHtml(inc)], getShareFileName(), { type: "text/html" });
          await navigator.share({ title: "Sempro Defense Studio", text: meta.title || "Studio latihan Sempro offline", files: [file] });
        } catch (err) {
          if (err && err.name !== "AbortError") showToast("Gagal membuka menu bagikan. Gunakan tombol Unduh HTML.");
        }
      });
    }
  } catch (e) {}
})();

// Auto-display live QR code inside modal when opened via scripts/share_sempro.py
if (location.protocol === "http:" || location.protocol === "https:") {
  fetch("/__share_info.json", { cache: "no-store" })
    .then(r => r.ok ? r.json() : null)
    .then(info => {
      if (!info || !info.qr_svg || !info.lan_url) return;
      document.getElementById("shareQrSection").hidden = false;
      document.getElementById("shareQrBox").innerHTML = info.qr_svg;
      document.getElementById("shareLanUrl").textContent = info.lan_url;
      document.getElementById("btnCopyLanUrl").addEventListener("click", () => {
        navigator.clipboard?.writeText(info.lan_url).then(() => showToast("Tautan Wi-Fi disalin!"), () => showToast("Salin tautan secara manual."));
      });
    })
    .catch(() => {});
}

// Swipe left/right on mobile 3D Flashcard
(() => {
  const fc = document.getElementById("flashCard");
  let sx = 0, sy = 0;
  fc.addEventListener("touchstart", e => {
    if (!e.touches.length) return;
    sx = e.touches[0].clientX; sy = e.touches[0].clientY;
  }, { passive: true });
  fc.addEventListener("touchend", e => {
    if (!e.changedTouches.length) return;
    const dx = e.changedTouches[0].clientX - sx;
    const dy = e.changedTouches[0].clientY - sy;
    if (Math.abs(dx) > 65 && Math.abs(dx) > Math.abs(dy) * 1.4) {
      if (dx < 0) { flashIdx++; renderFlash(); }
      else { flashIdx--; renderFlash(); }
    }
  }, { passive: true });
})();

/* ---------- Keyboard Shortcuts ---------- */
document.addEventListener("keydown", e => {
  const modalOpen = !document.getElementById("shareModal").hidden;
  if (e.key === "Escape" && modalOpen) { closeShareModal(); return; }
  if (modalOpen) return;
  const tag = document.activeElement ? document.activeElement.tagName : "";
  if (["INPUT","TEXTAREA","SELECT"].includes(tag)) return;
  if (e.code === "Space" && ["BUTTON","A"].includes(tag)) return;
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
    parser = argparse.ArgumentParser(description="Build offline interactive Sempro_Defense_Studio.html (v3.6)")
    parser.add_argument("--pack", required=True, help="Path to sempro_defense_pack.json")
    parser.add_argument("--bank", required=True, help="Path to sempro_pattern_bank.json")
    parser.add_argument("--profile", default="", help="Optional path to private dosen_pembahas_profile.json")
    parser.add_argument("--slides-dir", default="", help="Optional directory of slide_01.webp/png previews")
    parser.add_argument("--skip-photo-fetch", action="store_true", help="Do not auto-fetch missing lecturer photos at build time")
    parser.add_argument("--out", required=True, help="Output HTML path")
    parser.add_argument("--serve-qr", action="store_true", help="Start local Wi-Fi QR server after building so phone/tablet can scan")
    parser.add_argument("--port", type=int, default=8765, help="Preferred port for --serve-qr (default: 8765)")
    parser.add_argument("--no-open", action="store_true", help="Do not auto-open browser when --serve-qr is set")
    args = parser.parse_args()

    pack_p = pathlib.Path(args.pack)
    bank_p = pathlib.Path(args.bank)
    out_p = pathlib.Path(args.out)
    if not pack_p.exists():
        print(f"[ERROR] Pack file not found: {pack_p}", file=sys.stderr)
        return 1
    if not bank_p.exists():
        print(f"[ERROR] Bank file not found: {bank_p}", file=sys.stderr)
        return 1

    build_studio(pack_p, bank_p, out_p, args.profile, args.slides_dir, args.skip_photo_fetch)
    if args.serve_qr:
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
        import share_sempro
        return share_sempro.serve_html_with_qr(out_p, port=args.port, open_browser=not args.no_open)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
