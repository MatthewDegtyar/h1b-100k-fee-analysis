"""Idempotent LCA disclosure file downloader.

DOL hosts the quarterly LCA xlsx files at predictable URLs but fronts them
with Akamai, which bot-detects on TLS fingerprint (not just User-Agent).
Standard curl/requests get HTTP 403. We use curl_cffi, which forks curl to
mimic Chrome's TLS ClientHello, and get through normally.

Files are ~75-250 MB each. Files are skipped if already present locally.

Usage:
    python3 -m src.download_lca              # fetch every quarter in config.LCA_FILES
    python3 -m src.download_lca 2026 1       # fetch one specific quarter
    python3 -m src.download_lca --minimum    # fetch FY25 Q1 + FY26 Q1 only
"""

from __future__ import annotations

import sys
from pathlib import Path

from curl_cffi import requests

from src import config

CHUNK_SIZE = 1 << 20  # 1 MiB


def download_quarter(fy: int, q: int, force: bool = False) -> Path | None:
    dest = config.lca_local_path(fy, q)
    if dest.exists() and not force:
        print(f"[skip] FY{fy} Q{q} already present ({dest.stat().st_size / 1e6:.1f} MB)")
        return dest

    url = config.lca_url(fy, q)
    print(f"[fetch] FY{fy} Q{q} <- {url}")

    try:
        r = requests.get(url, impersonate="chrome", stream=True, timeout=120)
    except Exception as exc:
        print(f"  -> network error: {exc}")
        return None

    if r.status_code != 200:
        print(f"  -> HTTP {r.status_code} (file may not exist yet)")
        return None

    expected = int(r.headers.get("Content-Length", 0))
    print(f"  receiving {expected / 1e6:.1f} MB ...", end=" ", flush=True)

    tmp = dest.with_suffix(dest.suffix + ".part")
    written = 0
    with tmp.open("wb") as f:
        for chunk in r.iter_content(chunk_size=CHUNK_SIZE):
            if chunk:
                f.write(chunk)
                written += len(chunk)

    if expected and written != expected:
        print(f"size mismatch ({written} vs {expected}); leaving as .part")
        return None

    tmp.rename(dest)
    print(f"done ({written / 1e6:.1f} MB)")
    return dest


MINIMUM_QUARTERS = [(2025, 1), (2026, 1)]


def main(argv: list[str]) -> int:
    if "--minimum" in argv:
        targets = MINIMUM_QUARTERS
    elif len(argv) == 3:
        targets = [(int(argv[1]), int(argv[2]))]
    else:
        targets = list(config.LCA_FILES.keys())

    failures = []
    for fy, q in targets:
        if download_quarter(fy, q) is None:
            failures.append((fy, q))

    if failures:
        print()
        print(f"Failed: {failures}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
