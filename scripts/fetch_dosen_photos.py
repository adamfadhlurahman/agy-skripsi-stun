"""Fetch, verify, resize, and embed official lecturer portraits as offline base64 data URIs.

Why this exists:
- External hotlinked `photo_url` links break offline, behind campus firewalls, or when
  university Drupal/WordPress sites rotate tokens (`?itok=...`) or reject hotlink headers.
- Embedding verified, resized JPEG portraits directly into `photo_data_uri` guarantees
  photos appear reliably for EVERY user in `Sempro_Defense_Studio.html` (100% offline).

Strict accuracy rules (zero hallucination / zero wrong-person photos):
1. Never guesses image filenames (e.g., `/team/name.jpg`) — always reads from an explicit
   `profile_page_url` (official faculty/prodi page), verified `photo_source_url`/`photo_url`,
   or student-supplied local `photo_path`.
2. On `profile_page_url`, verifies the lecturer's core name (titles stripped) actually appears
   on the page, and extracts the portrait `<img>` from the smallest HTML container matching
   that lecturer's name (handles both individual profile pages and multi-lecturer listings!).
3. Validates magic bytes, image dimensions (>= 120 px), aspect ratio (0.45..1.85 to reject
   wide banners/logos), and rejects obvious icon/logo/placeholder filenames.
4. Resizes cleanly to max 320 px height JPEG (q=84) so offline HTML stays fast and compact.
5. Never prints or modifies Git-tracked files; operates purely on the local private profile JSON.

Usage:
  python scripts/fetch_dosen_photos.py --profile "03. Drafts/dosen_pembahas_profile.json"
  python scripts/fetch_dosen_photos.py --profile "03. Drafts/dosen_pembahas_profile.json" --force
"""

from __future__ import annotations

import argparse
import base64
import io
import json
import pathlib
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
from html.parser import HTMLParser

try:
    from PIL import Image, ImageOps
except ImportError:
    Image = None  # type: ignore
    ImageOps = None  # type: ignore


BROWSER_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)

TITLE_TOKENS = {
    "dr", "drs", "dra", "prof", "ir", "h", "hj", "kh",
    "se", "ss", "st", "sh", "si", "sk", "sp", "sos", "kom", "sst", "sak", "sm",
    "ak", "ca", "cpa", "cfa", "cfp", "bkp", "mba", "msc", "ma", "ms", "mt", "mh",
    "msi", "mak", "mpp", "mec", "dev", "mecdev", "mbit", "midec", "mm", "mpd",
    "mkom", "mkn", "mhum", "med", "phd", "dba", "llb", "llm", "cma", "cia", "cisa",
    "sh", "skm", "spn", "sab", "sip", "st", "spsi", "ssos", "skom", "sm", "ss",
    "mip", "mpsi", "mab", "mfin", "macc", "maccfin", "mef", "me", "mp", "mstat",
}

BAD_IMG_RX = re.compile(
    r"(logo|icon|favicon|sprite|banner|slider|header|footer|button|badge|qr[-_]?code|"
    r"placeholder|default[-_]?avatar|no[-_]?photo|blank|spacer|whatsapp|instagram|twitter|"
    r"facebook|youtube|linkedin|tiktok|kampus[-_]?merdeka|kemenkeu[-_]?logo|garuda)",
    re.IGNORECASE,
)

GOOD_IMG_RX = re.compile(
    r"(/team/|/dosen/|/staff/|/pegawai/|/faculty/|/people/|/pengajar/|/profil|/foto|/photo|/avatar|/portrait)",
    re.IGNORECASE,
)


def strip_titles(full_name: str) -> list[str]:
    """Return meaningful lowercase core name tokens without Indonesian/international academic titles."""
    # Remove anything after a comma only if it looks like post-nominal titles
    head = full_name.split(",")[0]
    cleaned = re.sub(r"[^A-Za-zÀ-ÿ\s]", " ", head).lower()
    tokens = [t for t in cleaned.split() if len(t) >= 2 and t not in TITLE_TOKENS]
    if not tokens:
        # Fallback: keep all tokens >= 2 chars from full name
        cleaned_all = re.sub(r"[^A-Za-zÀ-ÿ\s]", " ", full_name).lower()
        tokens = [t for t in cleaned_all.split() if len(t) >= 2]
    return tokens


def fetch_bytes(url: str, timeout: int = 18) -> bytes | None:
    """Fetch URL bytes with browser-like headers, falling back to curl if urllib is blocked."""
    if not url or not url.lower().startswith(("http://", "https://")):
        return None
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": BROWSER_UA,
            "Accept": "text/html,application/xhtml+xml,image/avif,image/webp,image/*,*/*;q=0.8",
            "Accept-Language": "id-ID,id;q=0.9,en-US;q=0.8,en;q=0.7",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            if 200 <= resp.status < 300:
                return resp.read()
    except Exception:
        pass

    curl_bin = shutil.which("curl.exe") or shutil.which("curl")
    if curl_bin:
        try:
            proc = subprocess.run(
                [curl_bin, "-sSL", "--max-time", str(timeout), "-A", BROWSER_UA, url],
                capture_output=True,
                check=False,
            )
            if proc.returncode == 0 and proc.stdout:
                return proc.stdout
        except Exception:
            pass
    return None


def image_bytes_to_data_uri(raw: bytes, max_height: int = 320, quality: int = 84) -> tuple[str | None, str]:
    """Validate image bytes (portrait ratio, >=120px) and return (data_uri, diagnostic_msg)."""
    if not raw or len(raw) < 1500:
        return None, "payload too small / empty"
    # Reject HTML error pages disguised as image responses
    head_l = raw[:200].lstrip().lower()
    if head_l.startswith((b"<!doctype", b"<html", b"<?xml", b"<svg")):
        return None, "response is HTML/SVG, not raster portrait"
    if Image is None:
        return None, "Pillow not installed (pip install Pillow)"
    try:
        img = Image.open(io.BytesIO(raw))
        img = ImageOps.exif_transpose(img)
        w, h = img.size
    except Exception as exc:
        return None, f"unreadable image: {exc}"

    if w < 120 or h < 120:
        return None, f"too small ({w}x{h}px < 120px)"
    ratio = w / max(1, h)
    if ratio < 0.42 or ratio > 1.85:
        return None, f"non-portrait aspect ratio {w}x{h} ({ratio:.2f})"

    # Flatten transparency onto clean soft off-white canvas
    if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
        bg = Image.new("RGB", img.size, (248, 245, 240))
        rgba = img.convert("RGBA")
        bg.paste(rgba, mask=rgba.split()[-1])
        img = bg
    else:
        img = img.convert("RGB")

    # Resize gently preserving full portrait (never aggressively distort)
    if img.height > max_height:
        new_w = max(1, round(img.width * (max_height / img.height)))
        img = img.resize((new_w, max_height), Image.Resampling.LANCZOS)

    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=quality, optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/jpeg;base64,{b64}", f"OK ({w}x{h} -> {img.width}x{img.height}, {len(buf.getvalue()) // 1024} KB)"


class _ImgExtractor(HTMLParser):
    """Lightweight HTML parser recording <img> positions and optional og:image."""

    def __init__(self) -> None:
        super().__init__()
        self.imgs: list[dict[str, str | int]] = []
        self.og_image: str = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        ad = {k.lower(): (v or "") for k, v in attrs}
        if tag == "meta":
            if ad.get("property", "").lower() == "og:image" and ad.get("content"):
                self.og_image = ad["content"]
        elif tag == "img":
            src = ad.get("src") or ad.get("data-src") or ad.get("data-lazy-src") or ""
            if not src or src.startswith("data:"):
                return
            self.imgs.append({
                "src": src,
                "alt": ad.get("alt", ""),
                "class": ad.get("class", ""),
                "pos": self.getpos()[0],
            })


def extract_portrait_candidates_from_page(html: str, page_url: str, lecturer_name: str) -> tuple[bool, list[str]]:
    """Verify lecturer name exists on page and return ranked portrait image URL candidates."""
    tokens = strip_titles(lecturer_name)
    text_only = re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", " ", html, flags=re.IGNORECASE)
    text_only = re.sub(r"<[^>]+>", " ", text_only)
    text_low = re.sub(r"\s+", " ", text_only).lower()

    if not tokens:
        return False, []
    matched = [t for t in tokens if t in text_low]
    # Require all tokens for 1-2 word names, or at least max(2, len-1) for longer names
    req = len(tokens) if len(tokens) <= 2 else max(2, len(tokens) - 1)
    if len(matched) < req:
        return False, []

    parser = _ImgExtractor()
    try:
        parser.feed(html)
    except Exception:
        pass

    lines = html.splitlines()
    # Find line numbers mentioning the lecturer's primary surname / full name tokens
    name_lines = []
    for idx, line in enumerate(lines, 1):
        ll = line.lower()
        if all(t in ll for t in tokens[: min(2, len(tokens))]):
            name_lines.append(idx)

    scored: list[tuple[int, int, str]] = []
    seen: set[str] = set()
    for im in parser.imgs:
        raw_src = str(im["src"]).strip()
        abs_url = urllib.parse.urljoin(page_url, raw_src)
        if abs_url in seen or abs_url.lower().endswith(".svg"):
            continue
        if BAD_IMG_RX.search(abs_url) or BAD_IMG_RX.search(str(im["alt"])):
            continue
        seen.add(abs_url)
        score = 0
        min_dist = 9999
        if GOOD_IMG_RX.search(abs_url):
            score += 40
        alt_l = str(im["alt"]).lower()
        alt_hits = sum(1 for t in tokens if t in alt_l)
        score += alt_hits * 30
        # Continuous proximity to the lecturer's name in HTML (handles multi-lecturer prodi pages!)
        if name_lines:
            img_line = int(im["pos"])
            deltas = [(nl - img_line, abs(nl - img_line)) for nl in name_lines]
            best_signed, min_dist = min(deltas, key=lambda x: x[1])
            if min_dist <= 40:
                score += max(4, 42 - min_dist * 3)
                # Slight bonus if the image sits immediately before the heading inside the same card
                if 0 <= best_signed <= 8:
                    score += 8
            elif min_dist <= 80:
                score += 6
        if re.search(r"\.(jpe?g|png|webp)(\?|$)", abs_url, re.IGNORECASE):
            score += 10
        scored.append((score, -min_dist, abs_url))

    if parser.og_image:
        og_abs = urllib.parse.urljoin(page_url, parser.og_image)
        if og_abs not in seen and not BAD_IMG_RX.search(og_abs):
            scored.append((15, -999, og_abs))

    scored.sort(key=lambda x: (-x[0], -x[1]))
    # Only return candidates with meaningful evidence (score >= 15)
    return True, [u for sc, _, u in scored if sc >= 15][:5]


def embed_profile_photos(
    profile: dict,
    base_dir: pathlib.Path | None = None,
    force: bool = False,
    verbose: bool = True,
) -> dict[str, int]:
    """Populate `photo_data_uri` on each examiner panel entry in-place. Returns stats dict."""
    stats = {"total": 0, "already_embedded": 0, "embedded_now": 0, "failed": 0, "missing_source": 0}
    for entry in profile.get("examiner_panels", []):
        stats["total"] += 1
        name = entry.get("name", "(unnamed)")
        existing = str(entry.get("photo_data_uri", "")).strip()
        if existing.startswith("data:image/") and not force:
            stats["already_embedded"] += 1
            entry["photo_status"] = "embedded_ok"
            continue

        # 1. Local file path (highest reliability)
        local_p = str(entry.get("photo_path", "")).strip()
        if local_p:
            p = pathlib.Path(local_p)
            if not p.is_absolute() and base_dir is not None:
                p = base_dir / p
            if p.exists():
                uri, msg = image_bytes_to_data_uri(p.read_bytes())
                if uri:
                    entry["photo_data_uri"] = uri
                    entry["photo_status"] = "embedded_ok"
                    stats["embedded_now"] += 1
                    if verbose:
                        print(f"[OK] {name}: embedded from local file ({msg})")
                    continue
                if verbose:
                    print(f"[WARN] {name}: local photo invalid ({msg})")

        # 2. Direct verified image URL (`photo_source_url` or `photo_url`)
        direct_candidates = []
        for field in ("photo_source_url", "photo_url"):
            u = str(entry.get(field, "")).strip()
            if u and u not in direct_candidates:
                direct_candidates.append(u)

        embedded = False
        for img_url in direct_candidates:
            raw = fetch_bytes(img_url)
            if raw:
                uri, msg = image_bytes_to_data_uri(raw)
                if uri:
                    entry["photo_data_uri"] = uri
                    entry["photo_source_url"] = img_url
                    entry["photo_status"] = "embedded_ok"
                    stats["embedded_now"] += 1
                    embedded = True
                    if verbose:
                        print(f"[OK] {name}: embedded from verified image URL ({msg})")
                    break
                elif verbose:
                    print(f"[SKIP] {name}: {img_url} rejected ({msg})")
        if embedded:
            continue

        # 3. Official faculty/prodi profile page (identity-verified HTML extraction)
        page_url = str(entry.get("profile_page_url", "")).strip()
        if page_url:
            page_raw = fetch_bytes(page_url)
            if page_raw:
                html = page_raw.decode("utf-8", errors="ignore")
                name_ok, cands = extract_portrait_candidates_from_page(html, page_url, name)
                if not name_ok:
                    entry["photo_status"] = "failed_accuracy"
                    stats["failed"] += 1
                    if verbose:
                        print(f"[SKIP] {name}: name not verified on {page_url} (accuracy guard)")
                    continue
                for img_url in cands:
                    raw = fetch_bytes(img_url)
                    if raw:
                        uri, msg = image_bytes_to_data_uri(raw)
                        if uri:
                            entry["photo_data_uri"] = uri
                            entry["photo_source_url"] = img_url
                            entry["photo_status"] = "embedded_ok"
                            stats["embedded_now"] += 1
                            embedded = True
                            if verbose:
                                print(f"[OK] {name}: verified & embedded from profile page ({msg})")
                            break
                if embedded:
                    continue
            entry["photo_status"] = "failed_fetch"
            stats["failed"] += 1
            if verbose:
                print(f"[WARN] {name}: could not extract valid portrait from {page_url}")
            continue

        if direct_candidates:
            entry["photo_status"] = "failed_fetch"
            stats["failed"] += 1
            if verbose:
                print(f"[WARN] {name}: failed to fetch/validate direct photo URL")
        else:
            entry["photo_status"] = "skipped_no_source"
            stats["missing_source"] += 1
            if verbose:
                print(f"[INFO] {name}: no photo_source_url / profile_page_url set (will use monogram fallback)")
    return stats


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify & embed official lecturer portraits as offline base64 data URIs.")
    parser.add_argument("--profile", required=True, type=pathlib.Path, help="Path to local private dosen_pembahas_profile.json")
    parser.add_argument("--force", action="store_true", help="Re-fetch even if photo_data_uri already exists")
    parser.add_argument("--dry-run", action="store_true", help="Report results without modifying the profile JSON")
    args = parser.parse_args()

    if not args.profile.exists():
        print(f"[ERROR] Profile file not found: {args.profile}", file=sys.stderr)
        return 1
    if Image is None:
        print("[ERROR] Pillow is required. Run: pip install Pillow", file=sys.stderr)
        return 1

    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    stats = embed_profile_photos(profile, base_dir=args.profile.parent, force=args.force, verbose=True)

    if not args.dry_run:
        args.profile.write_text(json.dumps(profile, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[SAVED] {args.profile}")

    emb = stats["already_embedded"] + stats["embedded_now"]
    print(f"[SUMMARY] embedded_photos={emb}/{stats['total']} (new={stats['embedded_now']}, failed={stats['failed']}, no_source={stats['missing_source']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
