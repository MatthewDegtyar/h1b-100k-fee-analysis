"""Render the memo to PDF via pandoc + tectonic (real LaTeX).

Pipeline: markdown -> [light preprocess] -> pandoc -> LaTeX -> tectonic -> PDF.

Why this stack: pandoc handles markdown+LaTeX math natively, and tectonic is a
single-binary modern LaTeX engine that fetches missing packages from CTAN on
first run (no full TeX Live install). The math renders as actual LaTeX, not
PNG hacks, so arxiv-quality typography is automatic.

Both binaries are expected at ``~/bin/{pandoc,tectonic}``. The script prepends
that directory to PATH for the subprocess call so it works regardless of the
parent shell's environment.

Usage:
    python3 -m src.render_memo_pdf
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
from pathlib import Path

from src import config

MEMO_MD = config.PROJECT_ROOT / "memo" / "h1b_fee_memo.md"
MEMO_PDF = config.PROJECT_ROOT / "memo" / "h1b_fee_memo.pdf"
PREAMBLE = config.PROJECT_ROOT / "memo" / "_preamble.tex"
TMP_MD = config.PROJECT_ROOT / "memo" / "_pandoc_input.md"

HOME_BIN = Path.home() / "bin"


# python-markdown attr_list `## Heading {: .page-break-before }` is not
# pandoc-native. Convert to a raw-LaTeX `\newpage` block before the heading,
# and strip the attribute spec from the heading itself.
RE_PAGE_BREAK_HEADING = re.compile(
    r"^(#{1,6}[^\n]*?)\s*\{:\s*\.page-break-before\s*\}",
    re.MULTILINE,
)
# Pandoc's `tex_math_dollars` extension treats every `$` as a math delimiter.
# Currency `$100,000` therefore gets parsed as math mode. The disambiguator:
# currency is `$` followed by a multi-character numeric run (`$100`, `$8.5`,
# `$19.5`), while bare-digit math like `$0$` has `<digit>$` immediately
# closing. So escape `$<digit>` UNLESS the very next two chars are `<digit>$`.
# This is a single-pass regex; do NOT try to mask `$...$` regions first --
# the math regex can't distinguish a currency span from a math span and will
# greedily eat `$8.5 million in revenue against an estimated $` as one
# "region," producing exactly the bug the user kept seeing.
RE_CURRENCY_DOLLAR = re.compile(r"(?<!\\)\$(?=\d)(?!\d\$)")


def preprocess(src: str) -> str:
    def page_break_sub(match: re.Match) -> str:
        return f"\\newpage\n\n{match.group(1).rstrip()}"

    src = RE_PAGE_BREAK_HEADING.sub(page_break_sub, src)
    src = RE_CURRENCY_DOLLAR.sub(r"\\$", src)
    return src


PREAMBLE_TEX = r"""
% --- arxiv-style preamble ---
% Body+math font: set via pandoc's mainfont/mathfont CLI variables (fontspec
% under XeTeX). amssymb here is a no-op redundant load -- pandoc already
% loaded it -- but harmless and documents intent.
\usepackage{amssymb}
\usepackage{nicefrac}
\usepackage{booktabs}
\usepackage{array}
\usepackage{longtable}
\usepackage{microtype}
\usepackage{xcolor}
\usepackage{hyperref}
\hypersetup{
    colorlinks=true,
    linkcolor=NavyBlue,
    urlcolor=NavyBlue,
    citecolor=NavyBlue,
}
\setlength{\parskip}{0.4em}
\setlength{\parindent}{0pt}
\renewcommand{\arraystretch}{1.05}
% Headings: plain bold for all levels (no italic, no sans-serif, no oversize).
% Section/subsection get a small size bump so the hierarchy is legible;
% subsubsection sits at body size. \bfseries on Times pulls the `ptmb` bold
% variant which renders noticeably heavier than body Roman.
\usepackage{titlesec}
\titleformat{\section}{\normalfont\large\bfseries}{}{0pt}{}
\titleformat{\subsection}{\normalfont\normalsize\bfseries}{}{0pt}{}
\titleformat{\subsubsection}{\normalfont\normalsize\bfseries}{}{0pt}{}
\titlespacing*{\section}{0pt}{1.4em}{0.4em}
\titlespacing*{\subsection}{0pt}{1em}{0.25em}
\titlespacing*{\subsubsection}{0pt}{0.8em}{0.2em}
""".strip()


def main() -> int:
    pandoc = shutil.which("pandoc") or str(HOME_BIN / "pandoc")
    tectonic = shutil.which("tectonic") or str(HOME_BIN / "tectonic")
    if not Path(pandoc).exists():
        raise SystemExit(f"pandoc not found at {pandoc}")
    if not Path(tectonic).exists():
        raise SystemExit(f"tectonic not found at {tectonic}")

    src = MEMO_MD.read_text(encoding="utf-8")
    src = preprocess(src)
    TMP_MD.write_text(src, encoding="utf-8")
    PREAMBLE.write_text(PREAMBLE_TEX, encoding="utf-8")

    env = os.environ.copy()
    env["PATH"] = f"{HOME_BIN}:{env.get('PATH', '')}"

    cmd = [
        pandoc,
        str(TMP_MD),
        "-o", str(MEMO_PDF),
        "--pdf-engine", tectonic,
        "--from", "markdown+tex_math_dollars+pipe_tables+raw_tex+yaml_metadata_block",
        "--to", "latex",
        "-V", "documentclass=article",
        "-V", "fontsize=11pt",
        # Tectonic runs XeTeX, so fontspec is the right way to set body font.
        # Tectonic only fetches LaTeX .sty packages, NOT font files, so the
        # font must be available on the system. macOS ships Times New Roman.
        "-V", "mainfont=Times New Roman",
        "-V", "geometry:margin=1in",
        "-V", "linestretch=1.15",
        "-V", "colorlinks=true",
        "-V", "linkcolor=NavyBlue",
        "-V", "urlcolor=NavyBlue",
        "-H", str(PREAMBLE),
    ]
    print("running:", " ".join(cmd))
    result = subprocess.run(cmd, env=env, capture_output=True, text=True)
    if result.returncode != 0:
        print("STDOUT:", result.stdout)
        print("STDERR:", result.stderr)
        raise SystemExit(f"pandoc failed (exit {result.returncode})")

    size_kb = MEMO_PDF.stat().st_size / 1024
    print(f"wrote {MEMO_PDF} ({size_kb:.0f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
