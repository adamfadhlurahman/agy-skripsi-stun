"""Non-destructive starter kit updater for existing PKN STAN thesis workspaces.

Upgrades an existing workspace (whether installed via git clone or Download ZIP)
to the latest `adamfadhlurahman/agy-skripsi-stun` release WITHOUT overwriting
personal drafts, datasets, literature PDFs, calibrated author voice profiles,
`.env` secrets, or thesis progress.

Automatically:
  1. Backs up `PROJECT_STATUS.md`, `thesis_config.json`, `.env`, and
     `voice-penulis-id.md` to `.kit_backup_<timestamp>/`.
  2. Downloads the latest GitHub `main.zip` (or reads `--zip` offline).
  3. Replaces system files (`scripts/`, `docs/`, `.agents/skills/`, `.agents/rules/`,
     `.cursor/`, `AGENTS.md`, `README.md`, `requirements.txt`, `thesis_config.example.json`)
     while protecting `01.`–`06.`, `.research/`, `.git/`, `custom_pptx_reference/`,
     and `voice-penulis-id.md`.
  4. Non-destructively merges new keys (e.g. `presentation`, `output_proposal_pptx`)
     into `thesis_config.json` and inserts `Phase 5B`/`Phase 7B` checkboxes into
     `PROJECT_STATUS.md` if absent.
  5. Installs new Python requirements (`python-pptx`, `Pillow`, etc.) and runs
     `scripts/setup_check.py`.
"""

from __future__ import annotations

import argparse
import datetime
import io
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import zipfile


GITHUB_ZIP_URL = "https://github.com/adamfadhlurahman/agy-skripsi-stun/archive/refs/heads/main.zip"

PROTECTED_TOP_DIRS = {
    ".git",
    ".research",
    "01. Literature",
    "02. Data & Analysis",
    "03. Drafts",
    "04. Output DOCX",
    "05. Voice Reference",
    "06. Output PPTX",
}

PROTECTED_EXACT_FILES = {
    "PROJECT_STATUS.md",
    "thesis_config.json",
    ".env",
    ".kit_output_manifest.json",
    ".agents/skills/humanizer-indonesia/references/voice-penulis-id.md",
}


def _is_protected_rel(rel_posix: str) -> bool:
    if rel_posix in PROTECTED_EXACT_FILES or rel_posix.startswith(".env."):
        return True
    if rel_posix.startswith(".kit_backup_"):
        return True
    if rel_posix.startswith("templates/custom_pptx_reference/") and rel_posix != "templates/custom_pptx_reference/.gitkeep":
        return True
    top = rel_posix.split("/", 1)[0]
    if top in PROTECTED_TOP_DIRS:
        return True
    return False


def _deep_merge_missing(target: dict, template: dict) -> list[str]:
    """Recursively insert keys from `template` that are missing in `target`, preserving user values."""
    added: list[str] = []
    for k, v in template.items():
        if k not in target:
            target[k] = v
            added.append(k)
        elif isinstance(target[k], dict) and isinstance(v, dict):
            sub_added = _deep_merge_missing(target[k], v)
            added.extend(f"{k}.{sk}" for sk in sub_added)
    return added


def _patch_project_status(status_path: pathlib.Path) -> list[str]:
    """Insert Phase 5B and Phase 7B checkboxes without touching student identity or checkmarks."""
    if not status_path.exists():
        return []
    txt = status_path.read_text(encoding="utf-8")
    changes: list[str] = []

    if "Phase 5B" not in txt:
        p5_pat = re.compile(r"(^- \[[ xX]\] \*\*Phase 5:.*$)", re.MULTILINE)
        m5 = p5_pat.search(txt)
        line_5b = "- [ ] **Phase 5B *(Optional)*:** Build Editable Proposal Deck (`06. Output PPTX/Proposal_Presentation.pptx`)"
        if m5:
            txt = txt[: m5.end()] + "\n" + line_5b + txt[m5.end() :]
            changes.append("Phase 5B")

    if "Phase 5C" not in txt:
        p5b_pat = re.compile(r"(^- \[[ xX]\] \*\*Phase 5B.*$)", re.MULTILINE)
        m5b = p5b_pat.search(txt)
        line_5c = "- [ ] **Phase 5C *(Sempro-Ready)*:** Run Readiness Audit & Build Sempro Defense Studio (`06. Output PPTX/Sempro_Defense_Studio.html`)"
        if m5b:
            txt = txt[: m5b.end()] + "\n" + line_5c + txt[m5b.end() :]
            changes.append("Phase 5C")

    if "Phase 7B" not in txt:
        p7_pat = re.compile(r"(^- \[[ xX]\] \*\*Phase 7:.*$)", re.MULTILINE)
        m7 = p7_pat.search(txt)
        line_7b = "- [ ] **Phase 7B *(Optional)*:** Build Editable Defense Deck (`06. Output PPTX/Defense_Presentation.pptx`)"
        if m7:
            txt = txt[: m7.end()] + "\n" + line_7b + txt[m7.end() :]
            changes.append("Phase 7B")

    if changes:
        status_path.write_text(txt, encoding="utf-8")
    return changes


def _download_zip_bytes(url: str) -> bytes:
    print(f"[INFO] Downloading latest starter kit archive from {url} ...")
    req = urllib.request.Request(url, headers={"User-Agent": "AGY-Thesis-Kit-Updater"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def _detect_zip_root(names: list[str]) -> str:
    roots = {n.split("/", 1)[0] for n in names if "/" in n}
    if len(roots) == 1:
        return next(iter(roots)) + "/"
    return ""


def update_workspace(
    workspace_root: pathlib.Path,
    zip_url: str = GITHUB_ZIP_URL,
    local_zip: pathlib.Path | None = None,
    skip_pip: bool = False,
    dry_run: bool = False,
) -> None:
    root = workspace_root.resolve()
    if not root.exists():
        raise FileNotFoundError(f"Workspace not found: {root}")

    zip_bytes = local_zip.read_bytes() if local_zip else _download_zip_bytes(zip_url)

    with zipfile.ZipFile(io.BytesIO(zip_bytes), "r") as zf:
        all_names = [n for n in zf.namelist() if not n.endswith("/")]
        prefix = _detect_zip_root(all_names)

        # Backup critical personal files first
        ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_dir = root / f".kit_backup_{ts}"
        voice_rel = ".agents/skills/humanizer-indonesia/references/voice-penulis-id.md"
        backed_up: list[str] = []
        if not dry_run:
            for rel in ("PROJECT_STATUS.md", "thesis_config.json", ".env", voice_rel):
                src = root / rel
                if src.exists():
                    dst = backup_dir / rel
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src, dst)
                    backed_up.append(rel)

        updated_files: list[str] = []
        created_dirs: list[str] = []
        for raw_name in all_names:
            rel = raw_name[len(prefix) :] if prefix and raw_name.startswith(prefix) else raw_name
            if not rel:
                continue

            # Ensure new starter-kit folders/example files exist cleanly without overwriting user files
            if rel in ("06. Output PPTX/.gitkeep", "templates/custom_pptx_reference/.gitkeep", "03. Drafts/konsultasi_proposal.example.json"):
                dest = root / rel
                if not dest.exists():
                    if not dry_run:
                        dest.parent.mkdir(parents=True, exist_ok=True)
                        dest.write_bytes(zf.read(raw_name))
                    created_dirs.append(str(pathlib.PurePosixPath(rel).parent))
                continue

            if _is_protected_rel(rel):
                continue

            dest = root / rel
            if not dry_run:
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(zf.read(raw_name))
            updated_files.append(rel)

    # Restore student voice profile explicitly if somehow overwritten, though protected above
    if not dry_run and backed_up:
        print(f"[OK] Safety snapshot saved -> {backup_dir.name} ({', '.join(backed_up)})")

    if dry_run:
        print(f"[DRY-RUN] Would update {len(updated_files)} kit system file(s) & ensure dirs {created_dirs}.")
        return

    # Non-destructive merge of new config keys into existing thesis_config.json
    cfg_p = root / "thesis_config.json"
    ex_p = root / "thesis_config.example.json"
    if cfg_p.exists() and ex_p.exists():
        cfg_data = json.loads(cfg_p.read_text(encoding="utf-8"))
        ex_data = json.loads(ex_p.read_text(encoding="utf-8"))
        added_keys = _deep_merge_missing(cfg_data, ex_data)
        if added_keys:
            cfg_p.write_text(json.dumps(cfg_data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            print(f"[OK] Merged {len(added_keys)} new config key(s) into thesis_config.json: {', '.join(added_keys)}")

    # Non-destructive Phase 5B/7B insertion into PROJECT_STATUS.md
    added_phases = _patch_project_status(root / "PROJECT_STATUS.md")
    if added_phases:
        print(f"[OK] Added {', '.join(added_phases)} checklist items into PROJECT_STATUS.md (existing progress preserved).")

    print(f"[OK] Updated {len(updated_files)} starter-kit system files while preserving all student folders (01..06, .research, voice profile).")

    if not skip_pip:
        req = root / "requirements.txt"
        if req.exists():
            print("[INFO] Updating Python dependencies from requirements.txt ...")
            subprocess.run([sys.executable, "-m", "pip", "install", "-r", str(req)], check=False)

    setup_chk = root / "scripts" / "setup_check.py"
    if setup_chk.exists():
        print("[INFO] Running readiness check ...")
        subprocess.run([sys.executable, str(setup_chk)], cwd=str(root), check=False)


def main() -> None:
    parser = argparse.ArgumentParser(description="Safely upgrade an older AGY Thesis Starter Kit workspace without losing user progress.")
    default_root = pathlib.Path(__file__).resolve().parent.parent if "__file__" in globals() else pathlib.Path.cwd()
    parser.add_argument("--root", type=pathlib.Path, default=default_root, help="Target thesis workspace root (default: auto-detect)")
    parser.add_argument("--url", default=GITHUB_ZIP_URL, help="GitHub archive URL to pull from")
    parser.add_argument("--zip", type=pathlib.Path, default=None, help="Optional local .zip archive (offline testing)")
    parser.add_argument("--skip-pip", action="store_true", help="Skip running pip install -r requirements.txt")
    parser.add_argument("--dry-run", action="store_true", help="Preview files to update without writing changes")
    args = parser.parse_args()

    update_workspace(
        workspace_root=args.root,
        zip_url=args.url,
        local_zip=args.zip,
        skip_pip=args.skip_pip,
        dry_run=args.dry_run,
    )


if __name__ == "__main__":
    main()
