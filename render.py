"""Typeset the manuscript with Pandoc and pdfLaTeX."""

from pathlib import Path
from subprocess import run

parts = "result notation statement forward backward parent reduction pair deletion five seven signs equality examples method sources".split()
pages = [Path(p + ".md").read_text().strip() for p in parts]
Path("submission").mkdir(exist_ok=True)
Path("submission/proof.md").write_text("\n\n".join(pages) + "\n")
run(
    [
        "pandoc",
        "-f",
        "markdown",
        "-o",
        "proof.pdf",
        "-H",
        "layout.tex",
        "-V",
        "geometry:margin=17mm",
        "-V",
        "papersize:b5",
        "-V",
        "fontsize=11pt",
        "-V",
        "colorlinks=true",
        "-V",
        "fontfamily:newtxtext",
    ],
    input="\n\n\\clearpage\n\n".join(pages),
    text=True,
    check=True,
)
