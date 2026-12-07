#!/usr/bin/env python3
"""Gera um PDF A4 para cada roteiro de revisão em editorial/revisao/.

Uso:
  .venv/bin/python ferramentas/gerar_roteiros.py
Os PDFs saem em pdf/roteiros/. Usa o mesmo Chrome do gerar_pdf.py.
"""
import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown

sys.path.insert(0, str(Path(__file__).parent))
from gerar_pdf import CHROME, FONTES  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
ORIGEM = RAIZ / "editorial" / "revisao"
SAIDA = RAIZ / "pdf" / "roteiros"

CSS = """
@page { size: A4; margin: 18mm 18mm 20mm 18mm;
  @top-right { content: "O Novo Mundo · Roteiro de revisão"; font: 500 8pt "Archivo Narrow", sans-serif; color: #555; }
  @bottom-center { content: counter(page) " / " counter(pages); font: 500 8pt "Archivo Narrow", sans-serif; color: #555; } }
body { font: 10.5pt/1.45 "Source Sans 3", Arial, sans-serif; color: #000; }
h1 { font: 700 19pt/1.15 "Archivo Narrow", sans-serif; margin: 0 0 6mm; border-bottom: 1.2pt solid #000; padding-bottom: 2mm; }
h2 { font: 700 13pt/1.2 "Archivo Narrow", sans-serif; margin: 6mm 0 2mm; break-after: avoid; }
h3 { font: 600 11pt/1.2 "Archivo Narrow", sans-serif; margin: 4mm 0 1.5mm; break-after: avoid; }
p, li { margin: 0 0 1.6mm; orphans: 3; widows: 3; }
ul, ol { padding-left: 5mm; margin: 0 0 2mm; }
table { width: 100%; border-collapse: collapse; font-size: 9pt; line-height: 1.3; margin: 2mm 0 4mm; }
th, td { border: 0.5pt solid #999; padding: 1.2mm 1.6mm; vertical-align: top; text-align: left; }
th { background: #ddd; font-weight: 700; }
tr { break-inside: avoid; }
thead { display: table-header-group; }
a { color: #000; word-break: break-all; }
code { font: 500 9pt "JetBrains Mono", monospace; }
blockquote { margin: 2mm 0; padding: 1mm 3mm; border-left: 2pt solid #555; }
"""


def separar_listas(md: str) -> str:
    """Garante linha em branco antes de lista, como no gerar_pdf.py."""
    return re.sub(r"(?m)^(?!\s*[-*]|\s*\d+\.|\s*$|\|)(.+)\n(\s*(?:[-*]|\d+\.) )", r"\1\n\n\2", md)


def main() -> None:
    SAIDA.mkdir(parents=True, exist_ok=True)
    arquivos = sorted(ORIGEM.glob("roteiro-*.md"))
    if not arquivos:
        sys.exit("nenhum roteiro em " + str(ORIGEM))
    with tempfile.TemporaryDirectory() as tmp:
        for arq in arquivos:
            md = separar_listas(arq.read_text(encoding="utf-8"))
            corpo = markdown.markdown(md, extensions=["tables", "sane_lists"])
            titulo = re.search(r"^# (.+)$", md, re.M)
            titulo = html.escape(titulo.group(1) if titulo else arq.stem)
            pagina = (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
                      f"<title>{titulo}</title>{FONTES}<style>{CSS}</style></head><body>{corpo}</body></html>")
            src = Path(tmp) / (arq.stem + ".html")
            src.write_text(pagina, encoding="utf-8")
            destino = SAIDA / ("O-Novo-Mundo_" + arq.stem + ".pdf")
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-first-run",
                            "--no-default-browser-check", f"--user-data-dir={tmp}/perfil",
                            "--no-pdf-header-footer", "--virtual-time-budget=15000",
                            f"--print-to-pdf={destino}", src.as_uri()],
                           check=True, capture_output=True)
            print(destino)


if __name__ == "__main__":
    main()
