"""Zero-dependency local Wi-Fi QR server for Sempro_Defense_Studio.html.

Shares ONLY the target HTML file on the local Wi-Fi network (never exposes other
directories) and renders a standards-compliant QR code (Byte mode, pure Python
stdlib, zero pip installs) both as a crisp browser page (/__share) and compact
terminal art so phones/tablets can scan and open the studio in one step.

Usage:
    python scripts/share_sempro.py "06. Output PPTX/Sempro_Defense_Studio.html"
    python scripts/share_sempro.py "06. Output PPTX/Sempro_Defense_Studio.html" --port 8765 --no-open
"""

from __future__ import annotations

import argparse
import html
import http.server
import json
import pathlib
import socket
import sys
import urllib.parse
import webbrowser

# ---------------------------------------------------------------------------
# Pure-Python Standards-Compliant QR Code Encoder (Versions 1..10, Byte Mode)
# ---------------------------------------------------------------------------
# RS total codewords and EC codewords per block for (version, ec_level)
# Supports EC Level "M" (up to 213 bytes at v10) and "L" (up to 271 bytes at v10).
_CAP_M = {
    1: (16, 10, 1, 16, 0, 0),
    2: (28, 16, 1, 28, 0, 0),
    3: (44, 26, 1, 44, 0, 0),
    4: (64, 18, 2, 32, 0, 0),
    5: (86, 24, 2, 43, 0, 0),
    6: (108, 16, 4, 27, 0, 0),
    7: (124, 18, 4, 31, 0, 0),
    8: (154, 22, 2, 38, 2, 39),
    9: (182, 22, 3, 36, 2, 37),
    10: (216, 26, 4, 43, 1, 44),
}
_ALIGN_POS = {
    1: [],
    2: [6, 18],
    3: [6, 22],
    4: [6, 26],
    5: [6, 30],
    6: [6, 34],
    7: [6, 22, 38],
    8: [6, 24, 42],
    9: [6, 26, 46],
    10: [6, 28, 50],
}

# GF(256) with primitive polynomial 0x11D
_EXP = [0] * 512
_LOG = [0] * 256
_x = 1
for _i in range(255):
    _EXP[_i] = _x
    _LOG[_x] = _i
    _x <<= 1
    if _x & 0x100:
        _x ^= 0x11D
for _i in range(255, 512):
    _EXP[_i] = _EXP[_i - 255]


def _gf_mul(a: int, b: int) -> int:
    if a == 0 or b == 0:
        return 0
    return _EXP[_LOG[a] + _LOG[b]]


def _rs_gen_poly(degree: int) -> list[int]:
    g = [1]
    for i in range(degree):
        ng = [0] * (len(g) + 1)
        root = _EXP[i]
        for j, coef in enumerate(g):
            ng[j] ^= coef
            ng[j + 1] ^= _gf_mul(coef, root)
        g = ng
    return g


def _rs_encode(data: list[int], ec_len: int) -> list[int]:
    gen = _rs_gen_poly(ec_len)
    buf = data + [0] * ec_len
    for i in range(len(data)):
        factor = buf[i]
        if factor != 0:
            for j in range(1, len(gen)):
                buf[i + j] ^= _gf_mul(gen[j], factor)
    return buf[len(data):]


def _format_bits(ec_bits: int, mask: int) -> int:
    # ec_bits: M=0b00, L=0b01, H=0b10, Q=0b11
    data = (ec_bits << 3) | mask
    rem = data << 10
    for i in range(4, -1, -1):
        if rem & (1 << (i + 10)):
            rem ^= 0x537 << i
    return ((data << 10) | rem) ^ 0x5412


def _version_bits(version: int) -> int:
    rem = version << 12
    for i in range(5, -1, -1):
        if rem & (1 << (i + 12)):
            rem ^= 0x1F25 << i
    return (version << 12) | rem


def _choose_version_m(byte_len: int) -> int:
    for v in range(1, 11):
        total_data, _, _, _, _, _ = _CAP_M[v]
        count_bits = 8 if v <= 9 else 16
        needed_bits = 4 + count_bits + byte_len * 8
        if (needed_bits + 7) // 8 <= total_data:
            return v
    raise ValueError(f"URL too long for QR v1-v10 ({byte_len} bytes)")


def _encode_codewords(payload: bytes, version: int) -> list[int]:
    total_data, ec_len, g1_blocks, g1_len, g2_blocks, g2_len = _CAP_M[version]
    count_bits = 8 if version <= 9 else 16
    bits: list[int] = []

    def push(val: int, n: int) -> None:
        for i in range(n - 1, -1, -1):
            bits.append((val >> i) & 1)

    push(0b0100, 4)  # Byte mode
    push(len(payload), count_bits)
    for b in payload:
        push(b, 8)
    # Terminator up to 4 bits
    term = min(4, total_data * 8 - len(bits))
    push(0, term)
    # Pad to byte boundary
    while len(bits) % 8 != 0:
        bits.append(0)
    data = [int("".join(str(b) for b in bits[i:i + 8]), 2) for i in range(0, len(bits), 8)]
    pad_bytes = (0xEC, 0x11)
    idx = 0
    while len(data) < total_data:
        data.append(pad_bytes[idx % 2])
        idx += 1

    # Split into RS blocks & interleave
    data_blocks: list[list[int]] = []
    ec_blocks: list[list[int]] = []
    pos = 0
    for _ in range(g1_blocks):
        blk = data[pos:pos + g1_len]
        pos += g1_len
        data_blocks.append(blk)
        ec_blocks.append(_rs_encode(blk, ec_len))
    for _ in range(g2_blocks):
        blk = data[pos:pos + g2_len]
        pos += g2_len
        data_blocks.append(blk)
        ec_blocks.append(_rs_encode(blk, ec_len))

    out: list[int] = []
    max_d = max(len(b) for b in data_blocks)
    for i in range(max_d):
        for blk in data_blocks:
            if i < len(blk):
                out.append(blk[i])
    for i in range(ec_len):
        for blk in ec_blocks:
            out.append(blk[i])
    return out


def _place_finder(grid: list[list[int | None]], reserved: list[list[bool]], r0: int, c0: int) -> None:
    size = len(grid)
    for dr in range(-1, 8):
        for dc in range(-1, 8):
            r, c = r0 + dr, c0 + dc
            if not (0 <= r < size and 0 <= c < size):
                continue
            if 0 <= dr <= 6 and 0 <= dc <= 6:
                is_dark = dr in (0, 6) or dc in (0, 6) or (2 <= dr <= 4 and 2 <= dc <= 4)
            else:
                is_dark = False
            grid[r][c] = 1 if is_dark else 0
            reserved[r][c] = True


def _place_alignment(grid: list[list[int | None]], reserved: list[list[bool]], r0: int, c0: int) -> None:
    for dr in range(-2, 3):
        for dc in range(-2, 3):
            r, c = r0 + dr, c0 + dc
            is_dark = max(abs(dr), abs(dc)) in (0, 2)
            grid[r][c] = 1 if is_dark else 0
            reserved[r][c] = True


def _mask_cond(mask: int, r: int, c: int) -> bool:
    if mask == 0:
        return (r + c) % 2 == 0
    if mask == 1:
        return r % 2 == 0
    if mask == 2:
        return c % 3 == 0
    if mask == 3:
        return (r + c) % 3 == 0
    if mask == 4:
        return (r // 2 + c // 3) % 2 == 0
    if mask == 5:
        return (r * c) % 2 + (r * c) % 3 == 0
    if mask == 6:
        return ((r * c) % 2 + (r * c) % 3) % 2 == 0
    return ((r + c) % 2 + (r * c) % 3) % 2 == 0


def _write_format(grid: list[list[int]], version: int, mask: int) -> None:
    size = len(grid)
    fb = _format_bits(0b00, mask)  # EC level M
    coords_a = [
        (8, 0), (8, 1), (8, 2), (8, 3), (8, 4), (8, 5), (8, 7), (8, 8),
        (7, 8), (5, 8), (4, 8), (3, 8), (2, 8), (1, 8), (0, 8),
    ]
    coords_b = [
        (size - 1, 8), (size - 2, 8), (size - 3, 8), (size - 4, 8),
        (size - 5, 8), (size - 6, 8), (size - 7, 8),
        (8, size - 8), (8, size - 7), (8, size - 6), (8, size - 5),
        (8, size - 4), (8, size - 3), (8, size - 2), (8, size - 1),
    ]
    for i in range(15):
        bit = (fb >> (14 - i)) & 1
        ra, ca = coords_a[i]
        rb, cb = coords_b[i]
        grid[ra][ca] = bit
        grid[rb][cb] = bit


def _penalty(grid: list[list[int]]) -> int:
    n = len(grid)
    score = 0
    # Rule 1: runs of same color >= 5
    for r in range(n):
        run = 1
        for c in range(1, n):
            if grid[r][c] == grid[r][c - 1]:
                run += 1
            else:
                if run >= 5:
                    score += run - 2
                run = 1
        if run >= 5:
            score += run - 2
    for c in range(n):
        run = 1
        for r in range(1, n):
            if grid[r][c] == grid[r - 1][c]:
                run += 1
            else:
                if run >= 5:
                    score += run - 2
                run = 1
        if run >= 5:
            score += run - 2
    # Rule 2: 2x2 blocks
    for r in range(n - 1):
        for c in range(n - 1):
            v = grid[r][c]
            if v == grid[r][c + 1] == grid[r + 1][c] == grid[r + 1][c + 1]:
                score += 3
    # Rule 3: finder-like patterns
    pat1 = [1, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0]
    pat2 = [0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 1]
    for r in range(n):
        row = grid[r]
        for c in range(n - 10):
            seg = row[c:c + 11]
            if seg == pat1 or seg == pat2:
                score += 40
    for c in range(n):
        col = [grid[r][c] for r in range(n)]
        for r in range(n - 10):
            seg = col[r:r + 11]
            if seg == pat1 or seg == pat2:
                score += 40
    # Rule 4: dark ratio
    dark = sum(sum(row) for row in grid)
    pct = (dark * 100) / (n * n)
    score += int(abs(pct - 50) // 5) * 10
    return score


def make_qr_matrix(text: str) -> list[list[int]]:
    """Return a 2D matrix of 0 (light) and 1 (dark) modules using QR EC level M."""
    payload = text.encode("utf-8")
    version = _choose_version_m(len(payload))
    size = 17 + 4 * version
    grid: list[list[int | None]] = [[None] * size for _ in range(size)]
    reserved: list[list[bool]] = [[False] * size for _ in range(size)]

    # Finder patterns + separators
    _place_finder(grid, reserved, 0, 0)
    _place_finder(grid, reserved, 0, size - 7)
    _place_finder(grid, reserved, size - 7, 0)

    # Timing patterns
    for i in range(8, size - 8):
        val = 1 if i % 2 == 0 else 0
        grid[6][i] = val
        reserved[6][i] = True
        grid[i][6] = val
        reserved[i][6] = True

    # Alignment patterns
    pos = _ALIGN_POS[version]
    for r in pos:
        for c in pos:
            if (r == 6 and c == 6) or (r == 6 and c == pos[-1]) or (r == pos[-1] and c == 6):
                continue
            _place_alignment(grid, reserved, r, c)

    # Reserve format info areas & dark module
    for i in range(9):
        reserved[8][i] = True
        reserved[i][8] = True
    for i in range(8):
        reserved[8][size - 1 - i] = True
        reserved[size - 1 - i][8] = True
    grid[4 * version + 9][8] = 1
    reserved[4 * version + 9][8] = True

    # Version info for v >= 7
    if version >= 7:
        vb = _version_bits(version)
        for i in range(18):
            bit = (vb >> i) & 1
            r = i // 3
            c = size - 11 + (i % 3)
            grid[r][c] = bit
            reserved[r][c] = True
            grid[c][r] = bit
            reserved[c][r] = True

    # Place data + EC bits in zigzag columns
    codewords = _encode_codewords(payload, version)
    bitstream: list[int] = []
    for cw in codewords:
        for i in range(7, -1, -1):
            bitstream.append((cw >> i) & 1)

    bidx = 0
    col = size - 1
    upward = True
    while col > 0:
        if col == 6:
            col -= 1
        rows = range(size - 1, -1, -1) if upward else range(size)
        for r in rows:
            for dc in (0, -1):
                c = col + dc
                if not reserved[r][c]:
                    grid[r][c] = bitstream[bidx] if bidx < len(bitstream) else 0
                    bidx += 1
        upward = not upward
        col -= 2

    # Evaluate all 8 masks and pick the lowest penalty
    best_grid: list[list[int]] | None = None
    best_score = 10**9
    for mask in range(8):
        cand = [[int(grid[r][c] or 0) for c in range(size)] for r in range(size)]
        for r in range(size):
            for c in range(size):
                if not reserved[r][c] and _mask_cond(mask, r, c):
                    cand[r][c] ^= 1
        _write_format(cand, version, mask)
        sc = _penalty(cand)
        if sc < best_score:
            best_score = sc
            best_grid = cand
    assert best_grid is not None
    return best_grid


def render_qr_svg(text: str, box_size: int = 8, border: int = 4, fg: str = "#1E0D01", bg: str = "#FFFFFF") -> str:
    m = make_qr_matrix(text)
    n = len(m)
    dim = (n + border * 2) * box_size
    rects = [
        f'<rect x="{(c + border) * box_size}" y="{(r + border) * box_size}" width="{box_size}" height="{box_size}"/>'
        for r in range(n) for c in range(n) if m[r][c]
    ]
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {dim} {dim}" '
        f'width="{dim}" height="{dim}" role="img" aria-label="QR Code {html.escape(text)}" '
        f'shape-rendering="crispEdges">'
        f'<rect width="100%" height="100%" fill="{bg}"/>'
        f'<g fill="{fg}">{"".join(rects)}</g></svg>'
    )


def render_qr_ascii(text: str, border: int = 2) -> str:
    m = make_qr_matrix(text)
    n = len(m)
    pad = [[0] * (n + border * 2) for _ in range(border)]
    full = pad + [[0] * border + row + [0] * border for row in m] + pad
    if len(full) % 2 == 1:
        full.append([0] * len(full[0]))
    lines = []
    for r in range(0, len(full), 2):
        line = []
        for c in range(len(full[0])):
            top, bot = full[r][c], full[r + 1][c]
            if top and bot:
                line.append("\u2588")  # full block
            elif top and not bot:
                line.append("\u2580")  # upper half
            elif not top and bot:
                line.append("\u2584")  # lower half
            else:
                line.append(" ")
        lines.append("".join(line))
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Local Wi-Fi IP Detection & Minimal Single-File HTTP Server
# ---------------------------------------------------------------------------
def get_lan_ip() -> str:
    for probe in (("10.255.255.255", 1), ("8.8.8.8", 80)):
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            s.connect(probe)
            ip = s.getsockname()[0]
            if ip and not ip.startswith("127."):
                return ip
        except OSError:
            pass
        finally:
            s.close()
    try:
        ip = socket.gethostbyname(socket.gethostname())
        if ip and not ip.startswith("127."):
            return ip
    except OSError:
        pass
    return "127.0.0.1"


def _bind_server(handler_cls: type[http.server.BaseHTTPRequestHandler], preferred_port: int) -> tuple[http.server.ThreadingHTTPServer, int]:
    for port in range(preferred_port, preferred_port + 20):
        try:
            srv = http.server.ThreadingHTTPServer(("0.0.0.0", port), handler_cls)
            return srv, port
        except OSError:
            continue
    srv = http.server.ThreadingHTTPServer(("0.0.0.0", 0), handler_cls)
    return srv, srv.server_address[1]


def _build_share_page(lan_url: str, local_url: str, file_name: str, qr_svg: str, is_loopback: bool) -> bytes:
    warn = ""
    if is_loopback:
        warn = (
            '<div class="warn">Wi-Fi LAN IP tidak terdeteksi. Pastikan laptop terhubung ke Wi-Fi '
            'atau gunakan tombol Unduh / Kirim Langsung di dalam Studio.</div>'
        )
    page = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Scan QR · Buka di HP</title>
<style>
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; min-height: 100dvh; display: grid; place-items: center;
    padding: 20px; background: #FFFCF7; color: #1E0D01;
    font-family: "Segoe UI Variable Text", "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif;
  }}
  .card {{
    width: min(100%, 480px); background: #FFFFFF; border: 1px solid #EADBC5;
    border-radius: 24px; padding: 28px 24px; text-align: center;
    box-shadow: 0 20px 54px rgba(30, 13, 1, 0.12);
  }}
  .kicker {{
    display: inline-block; font-size: 11px; font-weight: 700; letter-spacing: .1em;
    text-transform: uppercase; color: #C2410C; background: #FFF0E6;
    border: 1px solid #F7C7A8; padding: 4px 12px; border-radius: 999px; margin-bottom: 12px;
  }}
  h1 {{ font-size: 24px; font-weight: 600; letter-spacing: -.02em; margin: 0 0 8px; }}
  p {{ font-size: 14px; color: #664D3B; line-height: 1.55; margin: 0 0 18px; }}
  .qr-box {{
    display: inline-block; padding: 14px; background: #FFFFFF;
    border: 1px solid #EADBC5; border-radius: 18px; margin-bottom: 16px;
  }}
  .qr-box svg {{ width: min(260px, 68vw); height: auto; display: block; }}
  .url-box {{
    background: #FBF3E7; border: 1px solid #EADBC5; border-radius: 12px;
    padding: 10px 12px; font-family: ui-monospace, Consolas, monospace;
    font-size: 13px; word-break: break-all; margin-bottom: 14px;
  }}
  .btns {{ display: flex; flex-wrap: wrap; gap: 8px; justify-content: center; margin-bottom: 14px; }}
  .btn {{
    border: 1px solid #D9C3A3; background: #FFFFFF; color: #1E0D01;
    padding: 10px 16px; border-radius: 999px; font-size: 13.5px; font-weight: 600;
    cursor: pointer; text-decoration: none; min-height: 44px; display: inline-flex; align-items: center;
  }}
  .btn-primary {{ background: #C2410C; color: #FFFFFF; border-color: #C2410C; }}
  .warn {{
    background: #FEF4D8; border: 1px solid #ECD08B; color: #7C4403;
    border-radius: 12px; padding: 10px 12px; font-size: 12.5px; margin-bottom: 14px; text-align: left;
  }}
  .note {{ font-size: 12px; color: #664D3B; border-top: 1px dashed #EADBC5; padding-top: 12px; margin: 0; }}
</style>
</head>
<body>
  <main class="card">
    <div class="kicker">QR Wi-Fi Lokal · Tanpa Setting</div>
    <h1>Buka Studio di HP / Tablet</h1>
    <p>Pastikan HP dan laptop terhubung ke <strong>jaringan Wi-Fi yang sama</strong>, lalu arahkan kamera HP ke QR di bawah ini.</p>
    {warn}
    <div class="qr-box">{qr_svg}</div>
    <div class="url-box" id="lanUrl">{html.escape(lan_url)}</div>
    <div class="btns">
      <button class="btn btn-primary" onclick="navigator.clipboard.writeText('{html.escape(lan_url)}').then(()=>this.textContent='Tersalin!')">Salin Tautan</button>
      <a class="btn" href="{html.escape(local_url)}">Buka di Laptop</a>
    </div>
    <p class="note">File dibagikan: <strong>{html.escape(file_name)}</strong> (read-only, hanya 1 file ini). Gunakan di Wi-Fi pribadi yang dipercaya dan tekan <strong>Ctrl+C</strong> di terminal untuk menghentikan server.</p>
  </main>
</body>
</html>"""
    return page.encode("utf-8")


def serve_html_with_qr(html_path: pathlib.Path, port: int = 8765, open_browser: bool = True) -> int:
    html_path = html_path.resolve()
    if not html_path.is_file():
        print(f"[ERROR] File HTML tidak ditemukan: {html_path}", file=sys.stderr)
        return 1

    file_name = html_path.name
    encoded_name = urllib.parse.quote(file_name)
    lan_ip = get_lan_ip()
    is_loopback = lan_ip.startswith("127.")

    # Late-populated after binding actual port
    state: dict[str, object] = {}

    class SingleFileHandler(http.server.BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: object) -> None:
            return

        def _send_bytes(self, data: bytes, content_type: str, code: int = 200) -> None:
            self.send_response(code)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self) -> None:
            req_path = urllib.parse.urlparse(self.path).path
            if req_path in ("/", f"/{file_name}", f"/{encoded_name}"):
                self._send_bytes(html_path.read_bytes(), "text/html; charset=utf-8")
                return
            if req_path == "/__share":
                self._send_bytes(state["share_page"], "text/html; charset=utf-8")  # type: ignore[arg-type]
                return
            if req_path == "/__qr.svg":
                self._send_bytes(state["qr_svg_bytes"], "image/svg+xml; charset=utf-8")  # type: ignore[arg-type]
                return
            if req_path == "/__share_info.json":
                payload = json.dumps(
                    {
                        "lan_url": state["lan_url"],
                        "local_url": state["local_url"],
                        "file_name": file_name,
                        "is_loopback": is_loopback,
                        "qr_svg": state["qr_svg"],
                    },
                    ensure_ascii=False,
                ).encode("utf-8")
                self._send_bytes(payload, "application/json; charset=utf-8")
                return
            self._send_bytes(b"Not Found", "text/plain; charset=utf-8", 404)

    srv, actual_port = _bind_server(SingleFileHandler, port)
    lan_url = f"http://{lan_ip}:{actual_port}/{encoded_name}"
    local_url = f"http://localhost:{actual_port}/{encoded_name}"
    share_url = f"http://localhost:{actual_port}/__share"
    qr_svg = render_qr_svg(lan_url, box_size=8, border=4)
    state["lan_url"] = lan_url
    state["local_url"] = local_url
    state["qr_svg"] = qr_svg
    state["qr_svg_bytes"] = qr_svg.encode("utf-8")
    state["share_page"] = _build_share_page(lan_url, local_url, file_name, qr_svg, is_loopback)

    print("=" * 62)
    print("  Sempro Defense Studio · Local Wi-Fi QR Server")
    print("=" * 62)
    print(f"  File       : {html_path}")
    print(f"  Scan QR HP : {lan_url}")
    print(f"  Layar QR   : {share_url}")
    if is_loopback:
        print("  [WARN] IP LAN Wi-Fi tidak terdeteksi; pastikan laptop terhubung ke Wi-Fi.")
    print("-" * 62)
    try:
        print(render_qr_ascii(lan_url, border=2))
    except Exception:
        print(f"  (Buka {share_url} di browser untuk melihat QR Code SVG.)")
    print("-" * 62)
    print("  Catatan: gunakan hanya di Wi-Fi pribadi yang dipercaya.")
    print("  Tekan Ctrl+C untuk menghentikan server.")
    print("=" * 62)

    if open_browser:
        try:
            webbrowser.open(share_url)
        except Exception:
            pass

    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n[OK] Server QR lokal dihentikan.")
    finally:
        srv.server_close()
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Share a single Sempro_Defense_Studio.html over local Wi-Fi with QR code")
    parser.add_argument("html_file", help="Path to Sempro_Defense_Studio.html")
    parser.add_argument("--port", type=int, default=8765, help="Preferred HTTP port (default: 8765)")
    parser.add_argument("--no-open", action="store_true", help="Do not auto-open the QR page in browser")
    args = parser.parse_args()
    return serve_html_with_qr(pathlib.Path(args.html_file), port=args.port, open_browser=not args.no_open)


if __name__ == "__main__":
    raise SystemExit(main())
