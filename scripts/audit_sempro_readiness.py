"""Pre-Sempro Golden Thread & Readiness Auditor for AGY Thesis Starter Kit.

Scans thesis_config.json, Blueprint Skripsi.md, Bab I-III drafts, zotero_map.json,
and 01. Literature/ PDFs to report objective readiness gaps before building
Sempro slides and Sempro_Defense_Studio.html. Zero external dependencies.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys


METHOD_KEYWORDS: dict[str, tuple[str, ...]] = {
    "quantitative_causal": (
        "regresi", "data panel", "fixed effect", "random effect", "pooled ols",
        "difference-in-differences", " did ", "propensity score", "instrumental variable",
        "2sls", "system gmm", "gmm", "event study", "uji hausman", "uji chow", "kausal",
        "hipotesis", "var ", "vecm", "ardl", "logit", "probit",
    ),
    "quantitative_descriptive": (
        "kuesioner", "skala likert", "pls-sem", "cb-sem", "smartpls", "amos",
        "validitas dan reliabilitas", "cronbach", "ave ", "rasio keuangan", "slovin",
        "kuantitatif deskriptif",
    ),
    "qualitative": (
        "kualitatif", "studi kasus", "wawancara mendalam", "informan", "triangulasi",
        "nvivo", "coding", "fenomenologi", "etnografi", "reduksi data", "miles dan huberman",
        "kejenuhan data", "data saturation",
    ),
    "mixed_methods": (
        "mixed method", "metode campuran", "explanatory sequential", "exploratory sequential",
        "convergent parallel", "joint display",
    ),
    "descriptive_simulation": (
        "simulasi", "skenario", "counterfactual", "kontrafaktual", "tax expenditure",
        "revenue forgone", "cost-benefit", "analisis sensitivitas", "elastisitas",
        "baseline", "tarif baru", "beban pajak",
    ),
    "descriptive_design": (
        "perancangan sistem", "rancangan sistem", "prototipe", "prototype", "dashboard",
        "sdlc", "waterfall", "agile", "uml", "erd", "bpmn", "pieces", "tam ", "utaut",
        "coso", "cobit", "black-box", "uat", "as-is", "to-be",
    ),
}

PRONOUN_RE = re.compile(r"\b(saya|aku|kami|kita|anda)\b", re.IGNORECASE)
FORBIDDEN_REF_RE = re.compile(
    r"\b(tabel di atas|tabel di bawah|gambar di atas|gambar di bawah|bagan di atas|bagan di bawah)\b",
    re.IGNORECASE,
)
PLACEHOLDER_RE = re.compile(r"(\[TBD\]|\[TODO\]|\[isi\s+[^\]]+\]|\[Nama\s+[^\]]+\]|lorem ipsum)", re.IGNORECASE)


def find_chapter_files(drafts_dir: pathlib.Path) -> dict[str, list[pathlib.Path]]:
    buckets: dict[str, list[pathlib.Path]] = {"bab1": [], "bab2": [], "bab3": [], "blueprint": []}
    if not drafts_dir.exists():
        return buckets
    for p in sorted(drafts_dir.glob("*.md")):
        name = p.name.lower()
        if "blueprint" in name:
            buckets["blueprint"].append(p)
        elif re.match(r"^bab\s*i(?![ivx])\b", name) or name.startswith("bab 1"):
            buckets["bab1"].append(p)
        elif re.match(r"^bab\s*ii(?![ivx])\b", name) or name.startswith("bab 2"):
            buckets["bab2"].append(p)
        elif re.match(r"^bab\s*iii\b", name) or name.startswith("bab 3"):
            buckets["bab3"].append(p)
    return buckets


def read_text_safe(paths: list[pathlib.Path]) -> str:
    chunks = []
    for p in paths:
        try:
            chunks.append(p.read_text(encoding="utf-8", errors="ignore"))
        except OSError:
            pass
    return "\n\n".join(chunks)


def detect_method_tag(config: dict, full_text: str) -> tuple[str, dict[str, int]]:
    low = " " + full_text.lower() + " "
    scores: dict[str, int] = {}
    for tag, kws in METHOD_KEYWORDS.items():
        scores[tag] = sum(1 for kw in kws if kw in low)
    # Use thesis_config archetype as soft tie-breaker
    arch = str(config.get("archetype") or config.get("thesis_type") or "").lower()
    if "mixed" in arch:
        scores["mixed_methods"] += 3
    elif "qualitative" in arch or "kualitatif" in arch:
        scores["qualitative"] += 3
    elif "simulation" in arch or "simulasi" in arch:
        scores["descriptive_simulation"] += 3
    elif "design" in arch or "desain" in arch:
        scores["descriptive_design"] += 3
    elif "quant" in arch or "kuantitatif" in arch:
        scores["quantitative_causal"] += 2
    best = max(scores, key=lambda k: scores[k])
    if scores[best] == 0:
        best = "qualitative" if "kualitatif" in arch else "quantitative_causal"
    return best, scores


def count_words(text: str) -> int:
    return len(re.findall(r"\b\w+\b", text))


def main() -> None:
    parser = argparse.ArgumentParser(description="Pre-Sempro readiness & Golden Thread auditor")
    parser.add_argument("--config", default="thesis_config.json", help="Path to thesis_config.json")
    parser.add_argument("--drafts-dir", default="03. Drafts", help="Drafts directory")
    parser.add_argument("--lit-dir", default="01. Literature", help="Literature PDF directory")
    parser.add_argument("--out", default="", help="Optional JSON report output path")
    args = parser.parse_args()

    cfg_path = pathlib.Path(args.config)
    config: dict = {}
    if cfg_path.exists():
        try:
            config = json.loads(cfg_path.read_text(encoding="utf-8"))
        except Exception as exc:
            print(f"[WARN] Could not parse {cfg_path}: {exc}", file=sys.stderr)

    drafts_dir = pathlib.Path(args.drafts_dir)
    lit_dir = pathlib.Path(args.lit_dir)
    files = find_chapter_files(drafts_dir)

    bab1 = read_text_safe(files["bab1"])
    bab2 = read_text_safe(files["bab2"])
    bab3 = read_text_safe(files["bab3"])
    bp = read_text_safe(files["blueprint"])
    combined = "\n\n".join([bp, bab1, bab2, bab3])

    method_tag, method_scores = detect_method_tag(config, combined)

    checks: list[dict] = []

    def add_check(check_id: str, label: str, passed: bool, weight: int, detail: str, fix: str) -> None:
        checks.append({
            "id": check_id,
            "label": label,
            "status": "pass" if passed else "warn",
            "weight": weight,
            "detail": detail,
            "fix": fix if not passed else "",
        })

    w1, w2, w3 = count_words(bab1), count_words(bab2), count_words(bab3)
    add_check(
        "C01", "Kelengkapan Draf Bab I-III",
        bool(bab1 and bab2 and bab3), 15,
        f"Kata terdeteksi: Bab I ({w1}), Bab II ({w2}), Bab III ({w3}).",
        "Pastikan file Markdown Bab I, Bab II, dan Bab III tersedia di 03. Drafts/ sebelum Sempro.",
    )
    add_check(
        "C02", "Blueprint / Benang Merah Tertulis",
        bool(bp), 8,
        "Blueprint Skripsi.md ditemukan." if bp else "Blueprint Skripsi.md belum ditemukan.",
        "Sinkronkan RM, Tujuan, Data, dan Metode ke 03. Drafts/Blueprint Skripsi.md.",
    )

    has_rm = bool(re.search(r"rumusan masalah|pertanyaan penelitian|\brm\s*1\b", bab1, re.IGNORECASE))
    has_tujuan = bool(re.search(r"tujuan penelitian|tujuan penulisan", bab1, re.IGNORECASE))
    add_check(
        "C03", "Pasangan Rumusan Masalah & Tujuan (Bab I)",
        has_rm and has_tujuan, 10,
        f"Rumusan Masalah: {'Ada' if has_rm else 'Belum'}, Tujuan: {'Ada' if has_tujuan else 'Belum'}.",
        "Pastikan setiap RM di Bab I memiliki pasangan Tujuan 1-ke-1 dengan kata kerja terukur.",
    )

    has_scope = bool(re.search(r"ruang lingkup|batasan masalah|batasan penelitian|tidak mencakup", bab1 + "\n" + bp, re.IGNORECASE))
    add_check(
        "C04", "Batasan Ruang Lingkup Tegas",
        has_scope, 7,
        "Bagian ruang lingkup/batasan terdeteksi." if has_scope else "Batasan ruang lingkup belum eksplisit.",
        "Tambahkan kotak 'Yang Dicakup' dan 'Yang Tidak Dicakup' agar penguji tidak menagih di luar fokus.",
    )

    has_prev = bool(re.search(r"penelitian terdahulu|studi terdahulu|state of the art|tabel\s+ii\.", bab2, re.IGNORECASE))
    add_check(
        "C05", "Peta Penelitian Terdahulu / Gap (Bab II)",
        has_prev, 8,
        "Bagian penelitian terdahulu terdeteksi." if has_prev else "Penelitian terdahulu belum terdeteksi di Bab II.",
        "Tambahkan matriks 4-6 studi terdahulu terdekat beserta pembeda/novelty proposal.",
    )

    has_framework = bool(re.search(r"kerangka pemikiran|kerangka berpikir|kerangka konseptual|alur pikir", bab2 + "\n" + bab1, re.IGNORECASE))
    add_check(
        "C06", "Kerangka Pemikiran / Konseptual",
        has_framework, 7,
        "Bagian kerangka pemikiran terdeteksi." if has_framework else "Kerangka pemikiran belum ditemukan.",
        "Buat bagan alur vektor dari fenomena/regulasi -> teori -> variabel/mekanisme -> output.",
    )

    has_mitigation = bool(re.search(r"mitigasi|kontingensi|rencana cadangan|path b|alternatif data|keterbatasan", bab3 + "\n" + bp, re.IGNORECASE))
    add_check(
        "C07", "Mitigasi Akses Data / Keterbatasan (PER-9 2.4)",
        has_mitigation, 8,
        "Mitigasi data/keterbatasan terdeteksi." if has_mitigation else "Belum terlihat rencana cadangan data (Path B) atau keterbatasan awal.",
        "Siapkan skenario Path A (utama) vs Path B (cadangan publik) di Bab III dan Slide 10.",
    )

    has_alt_method = bool(re.search(r"alasan pemilihan|mengapa memilih|keunggulan metode|dibandingkan dengan|alternatif", bab3 + "\n" + bp, re.IGNORECASE))
    add_check(
        "C08", "Justifikasi Metode vs Alternatif",
        has_alt_method, 7,
        "Narasi alasan pemilihan metode terdeteksi." if has_alt_method else "Belum tampak perbandingan eksplisit terhadap metode alternatif.",
        "Tambahkan 1-2 argumen 'Kenapa metode ini dan bukan alternatifnya?' di Bab III dan Slide 9.",
    )

    fig_refs = len(re.findall(r"(tabel|gambar)\s+(?:i|ii|iii|1|2|3)\.?\d+", combined, re.IGNORECASE))
    src_lines = len(re.findall(r"sumber\s*:", combined, re.IGNORECASE))
    forbidden_refs = FORBIDDEN_REF_RE.findall(combined)
    fig_ok = (fig_refs == 0 or src_lines >= 1) and len(forbidden_refs) == 0
    add_check(
        "C09", "Sumber Grafik/Tabel & Rujukan Bernomor",
        fig_ok, 6,
        f"Rujukan bernomor: {fig_refs}, baris 'Sumber:': {src_lines}, frasa terlarang 'tabel/gambar di atas/bawah': {len(forbidden_refs)}.",
        "Cantumkan 'Sumber:' lengkap pada tiap grafik/tabel dan ganti frasa 'di atas/di bawah' dengan nomor tabel/gambar.",
    )

    zmap_path = drafts_dir / "zotero_map.json"
    zmap_count = 0
    if zmap_path.exists():
        try:
            zm = json.loads(zmap_path.read_text(encoding="utf-8"))
            if isinstance(zm, dict):
                items = zm.get("items") or zm.get("entries") or zm
                zmap_count = len(items) if isinstance(items, (dict, list)) else 0
            elif isinstance(zm, list):
                zmap_count = len(zm)
        except Exception:
            zmap_count = 0
    pdf_count = len(list(lit_dir.glob("*.pdf"))) if lit_dir.exists() else 0
    add_check(
        "C10", "Kesiapan Citation Proof Vault (PDF & Zotero/Mendeley)",
        (zmap_count >= 5 or pdf_count >= 5), 10,
        f"Entri zotero_map.json: {zmap_count}, file PDF di 01. Literature/: {pdf_count}.",
        "Simpan PDF jurnal rujukan utama di 01. Literature/ agar siap dibuka saat penguji meminta bukti kalimat asli.",
    )

    pronouns = PRONOUN_RE.findall(bab1 + "\n" + bab2 + "\n" + bab3)
    em_dashes = (bab1 + bab2 + bab3).count("\u2014")
    add_check(
        "C11", "Kebersihan Bahasa PER-9 & Anti-AI",
        len(pronouns) == 0 and em_dashes == 0, 7,
        f"Kata ganti saya/aku/kami/kita/Anda: {len(pronouns)}, em-dash: {em_dashes}.",
        "Hapus kata ganti orang pertama/kedua dan ganti seluruh em-dash dengan koma/titik/tanda kurung.",
    )

    placeholders = PLACEHOLDER_RE.findall(combined)
    add_check(
        "C12", "Bebas Placeholder Belum Terisi",
        len(placeholders) == 0, 7,
        f"Placeholder terdeteksi: {len(placeholders)}.",
        "Lengkapi atau hapus penanda [TBD]/[TODO]/[isi ...] sebelum pengumpulan dan Sempro.",
    )

    total_weight = sum(c["weight"] for c in checks)
    earned = sum(c["weight"] for c in checks if c["status"] == "pass")
    score = round(earned * 100 / total_weight) if total_weight else 0

    report = {
        "title": config.get("title") or config.get("judul") or "[Judul Belum Diisi]",
        "detected_method_tag": method_tag,
        "method_scores": method_scores,
        "readiness_score": score,
        "word_counts": {"bab1": w1, "bab2": w2, "bab3": w3, "total": w1 + w2 + w3},
        "literature_pdfs": pdf_count,
        "zotero_map_entries": zmap_count,
        "checks": checks,
        "gaps": [c for c in checks if c["status"] != "pass"],
    }

    if args.out:
        out_path = pathlib.Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"=== AUDIT PRA-SEMPRO: {score}/100 ===")
    print(f"Metode terdeteksi : {method_tag}")
    print(f"Total kata Bab I-III: {w1 + w2 + w3} ({w1}/{w2}/{w3})")
    print(f"PDF Literatur / Map : {pdf_count} PDF / {zmap_count} entri")
    print(f"Cek Lolos           : {sum(1 for c in checks if c['status'] == 'pass')}/{len(checks)}")
    if report["gaps"]:
        print("\nTemuan yang perlu dirapikan:")
        for g in report["gaps"]:
            print(f"  - [{g['id']}] {g['label']}: {g['detail']} -> {g['fix']}")
    else:
        print("\nSemua 12 indikator kesiapan pra-Sempro terpenuhi.")


if __name__ == "__main__":
    main()
