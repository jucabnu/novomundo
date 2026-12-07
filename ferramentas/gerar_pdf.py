#!/usr/bin/env python3
"""Gera o PDF da cartilha única O Novo Mundo a partir dos capítulos em Markdown.

Uso (na raiz do repositório):
  python3 -m venv .venv && .venv/bin/pip install -r ferramentas/requirements.txt
  .venv/bin/python ferramentas/gerar_pdf.py

Precisa do Google Chrome ou Chromium. Se não for achado, aponte o caminho:
  CHROME=/caminho/do/chrome .venv/bin/python ferramentas/gerar_pdf.py

A cartilha é organizada em PARTES (por prioridade de vida). Cada parte tem um
código de tema estável (A = Água, E = Energia, ...) e capítulos A1, A2, ...
A ordem das partes é a ordem da lista PARTES; mudar a ordem não exige renumerar.

Fluxo: Markdown -> HTML (CSS de impressão A4) -> PDF via Chrome headless.
Duas passadas: a primeira descobre a página de cada capítulo; a segunda imprime
o sumário com esses números. Seções "## Registro editorial" (notas internas)
não entram no PDF.
"""
import html
import re
import subprocess
import sys
import tempfile
import os
from pathlib import Path

import markdown
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
RASC = ROOT / "cartilha" if (ROOT / "cartilha").is_dir() else ROOT / "rascunhos"
OUT = ROOT / "pdf"
FIG_DIR = ROOT / "figuras"
import shutil as _sh
CHROME = (os.environ.get("CHROME")
          or next((c for c in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                               _sh.which("google-chrome") or "", _sh.which("chromium") or "",
                               _sh.which("chromium-browser") or "") if c and Path(c).exists()), "google-chrome"))

AUTOR = "Juliano H. S. Vieira"
CONTATO = "@JHVSys"
import os
# INTERNA=1 inclui partes ainda sem revisão profissional (Saúde) e marca o PDF como rascunho interno.
INTERNA = os.environ.get("INTERNA") == "1"
VERSAO = "v0.11-interna" if INTERNA else "v0.11"
DATA = "6 de dezembro de 2026"
APRESENTACAO = RASC / "00-apresentacao.md"
SAIDA = OUT / ("interno" if INTERNA else "") / f"O-Novo-Mundo_Cartilha_{VERSAO}.pdf"
PARTES_SO_INTERNAS = set()  # decisão do autor 2026-12-02: Saúde sai na pública com aviso forte

# Ordem = ordem de impressão. Cada capítulo: (código, arquivo).
PARTES = [
    dict(cod="A", nome="Água, saneamento e higiene",
         resumo="Tornar a água segura para beber, guardá-la, cuidar do saneamento, lavar as mãos, proteger os alimentos e reidratar quem tem diarreia.",
         capitulos=[
             ("A1", RASC / "A1-fundamentos-agua-segura.md"),
             ("A2", RASC / "A2-tratar-agua-em-casa.md"),
             ("A3", RASC / "A3-captar-e-guardar-agua.md"),
             ("A4", RASC / "A4-saneamento-precario.md"),
             ("A5", RASC / "A5-maos-alimentos-reidratacao.md"),
         ]),
    dict(cod="S", nome="Saúde e primeiros socorros",
         resumo="Agir nas emergências que matam rápido, cuidar de feridas e queimaduras, enfrentar calor e frio extremos e lidar com doenças de mosquitos e animais peçonhentos.",
         capitulos=[
             ("S1", RASC / "S1-emergencias-que-matam-rapido.md"),
             ("S2", RASC / "S2-feridas-queimaduras-tetano.md"),
             ("S3", RASC / "S3-calor-frio-clima-extremo.md"),
             ("S4", RASC / "S4-doencas-vetores-animais.md"),
         ]),
    dict(cod="F", nome="Fogo e calor",
         resumo="Entender a combustão, acender e manter o fogo com segurança, apagá-lo de verdade e usá-lo para cozinhar, ferver e aquecer sem monóxido de carbono e sem causar incêndio.",
         capitulos=[
             ("F1", RASC / "F1-combustao.md"),
             ("F2", RASC / "F2-acender-fogo.md"),
             ("F3", RASC / "F3-montar-manter-apagar.md"),
             ("F4", RASC / "F4-fogo-util-seguro.md"),
         ]),
    dict(cod="B", nome="Abrigo e moradia",
         resumo="Proteger a casa antes e depois de enchente, vendaval e deslizamento, montar um abrigo improvisado, manter a casa fresca ou quente sem energia, viver num abrigo coletivo e fazer reparos de emergência sem subir em nada.",
         capitulos=[
             ("B1", RASC / "B1-proteger-a-casa.md"),
             ("B2", RASC / "B2-abrigo-improvisado.md"),
             ("B3", RASC / "B3-conforto-termico.md"),
             ("B4", RASC / "B4-abrigo-coletivo-reparos.md"),
         ]),
    dict(cod="C", nome="Alimento e nutrição",
         resumo="Montar e girar um estoque de emergência, conservar alimentos sem geladeira com segurança, cultivar em pouco espaço e comer o suficiente com pouco, protegendo bebês, crianças, gestantes e idosos.",
         capitulos=[
             ("C1", RASC / "C1-estoque-de-emergencia.md"),
             ("C2", RASC / "C2-conservar-sem-geladeira.md"),
             ("C3", RASC / "C3-horta-pouco-espaco.md"),
             ("C4", RASC / "C4-alimentacao-em-crise.md"),
         ]),
    dict(cod="E", nome="Energia e eletricidade",
         resumo="Entender como o movimento vira eletricidade, medir com segurança, montar dois geradores manuais de baixa tensão e guardar, carregar e descartar pilhas e baterias sem risco.",
         capitulos=[
             ("E1", RASC / "E1-principios-e-medicao.md"),
             ("E2", RASC / "E2-gerador-de-bancada.md"),
             ("E3", RASC / "E3-gerador-motor-de-passo.md"),
             ("E4", RASC / "E4-baterias-e-pilhas.md"),
         ]),
    dict(cod="R", nome="Comunicação e rádio",
         resumo="Combinar antes como a família se encontra e se avisa, receber alertas quando a rede cai, entender o rádio e o que é legal transmitir, falar pelo rádio e sinalizar sem eletricidade.",
         capitulos=[
             ("R1", RASC / "R1-plano-de-comunicacao.md"),
             ("R2", RASC / "R2-receber-alertas-e-noticias.md"),
             ("R3", RASC / "R3-radio-principios.md"),
             ("R4", RASC / "R4-falar-pelo-radio-e-sinais.md"),
         ]),
    dict(cod="Q", nome="Química do dia a dia",
         resumo="Ler o rótulo, guardar e nunca misturar produtos de casa, limpar e desinfetar com pouco, transformar óleo usado em sabão com segurança e usar cal, cinza e carvão sem se ferir.",
         capitulos=[
             ("Q1", RASC / "Q1-produtos-quimicos-em-casa.md"),
             ("Q2", RASC / "Q2-limpar-e-desinfetar.md"),
             ("Q3", RASC / "Q3-sabao-de-oleo-usado.md"),
             ("Q4", RASC / "Q4-cal-cinza-e-carvao.md"),
         ]),
    dict(cod="T", nome="Ferramentas e trabalho manual",
         resumo="Montar um kit básico e usá-lo sem se ferir, cortar e afiar com faca, facão e machado, dar os nós que seguram carga e lona, e fazer consertos simples em casa.",
         capitulos=[
             ("T1", RASC / "T1-kit-e-uso-seguro.md"),
             ("T2", RASC / "T2-faca-facao-e-machado.md"),
             ("T3", RASC / "T3-cordas-e-nos.md"),
             ("T4", RASC / "T4-consertos-simples.md"),
         ]),
    dict(cod="N", nome="Ciência prática",
         resumo="Medir e registrar com o que há em casa e testar uma ideia, achar a hora e a direção pelo céu, ler o tempo, medir a chuva e se proteger de raios, e mover peso com alavanca, rampa e roldana sem se machucar.",
         capitulos=[
             ("N1", RASC / "N1-medir-e-testar.md"),
             ("N2", RASC / "N2-ceu-hora-e-direcao.md"),
             ("N3", RASC / "N3-tempo-e-clima.md"),
             ("N4", RASC / "N4-maquinas-simples.md"),
         ]),
]

AVISO_GERAL = ("Tudo o que está aqui vem de fontes publicadas e lidas: órgãos de saúde, universidades, livros didáticos e fabricantes. "
               "<strong>Ninguém da equipe construiu nem testou os projetos, e nenhum técnico revisou o texto.</strong> "
               "O que não tem fonte não aparece como instrução: está nas seções de Limitações de cada capítulo. "
               "Em caso de doença ou ferimento, procure o serviço de saúde.")
FALTA = [
    "<strong>A Parte de Saúde NÃO foi revisada por um profissional de saúde.</strong> Ela segue as orientações publicadas pelo Ministério da Saúde, pela OMS e por conselhos de primeiros socorros, mas nenhum médico, enfermeiro ou socorrista leu o texto. Ela não substitui um curso de primeiros socorros nem o atendimento. Em emergência, ligue 192 primeiro.",
    "<strong>A Parte de Fogo não foi revisada por um bombeiro.</strong> Ela segue as orientações publicadas pelos Corpos de Bombeiros e por órgãos públicos, mas ninguém da corporação leu o texto. Em incêndio, saia e ligue 193.",
    "<strong>A Parte de Comunicação não foi revisada por um radioamador nem pela Anatel.</strong> As regras sobre o que é legal transmitir vêm das normas da Anatel em vigor na data desta edição; elas mudam, então confira antes de comprar ou usar um rádio.",
    "<strong>A Parte de Ferramentas não foi revisada por técnico de segurança do trabalho nem por instrutor.</strong> Corte que sangra muito: 192.",
    "<strong>A Parte de Ciência não foi revisada por especialista.</strong> Nunca olhe para o Sol. Ouviu trovão, entre num abrigo.",
    "<strong>As figuras dos nós (Cap. T3) foram refeitas, mas ainda não foram conferidas por quem sabe dar nós.</strong> Para dar o nó, siga o texto do passo a passo e confira o nó como o capítulo ensina.",
    "<strong>As figuras ficam reunidas na seção “Desenhos e esquemas” de cada capítulo.</strong> Os passos indicam a figura correspondente, como “Fig. E3.3”.",
    "<strong>O gerador do Cap. E3 ainda não tem manivela documentada.</strong> Ele pode ser montado e medido girando o eixo com os dedos. Um kit de reprodução foi preparado para que um voluntário construa, meça e registre o projeto completo.",
]

CSS = r"""
@page {
  size: A4;
  margin: 22mm 18mm 20mm 18mm;
  @top-left { content: "O Novo Mundo · Cartilha de autonomia, sobrevivência e reconstrução"; font: 500 8pt "Archivo Narrow", "Arial Narrow", sans-serif; color: #555; letter-spacing: .03em; }
  @top-right { content: "Edição preliminar VERSAO · Documentado"; font: 500 8pt "Archivo Narrow", "Arial Narrow", sans-serif; color: #555; }
  @bottom-center { content: counter(page); font: 600 9pt "JetBrains Mono", Menlo, monospace; color: #222; }
  @bottom-left { content: "AUTORLINHA"; font: 500 8pt "Archivo Narrow", "Arial Narrow", sans-serif; color: #333; }
  @bottom-right { content: "CC BY 4.0"; font: 500 7.5pt "Archivo Narrow", sans-serif; color: #777; }
}
@page :left  { margin-left: 18mm; margin-right: 25mm; }
@page :right { margin-left: 25mm; margin-right: 18mm; }
@page capa { margin: 0; @top-left { content: none; } @top-right { content: none; } @bottom-center { content: none; } @bottom-left { content: none; } @bottom-right { content: none; } }

:root { --ink: #111; --muted: #555; --rule: #9a9a9a; --soft: #eeeeee; }
* { box-sizing: border-box; }
html { font-family: "Source Sans 3", "Segoe UI", Helvetica, Arial, sans-serif; font-size: 10.4pt; line-height: 1.45; color: var(--ink); }
body { margin: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
p, li { orphans: 3; widows: 3; hyphens: auto; }
p { margin: 0 0 6pt; text-align: left; }
ul, ol { margin: 0 0 7pt; padding-left: 15pt; }
li { margin-bottom: 2.5pt; }
li > ul, li > ol { margin-top: 2pt; }
strong { font-weight: 700; }
code, .mono { font-family: "JetBrains Mono", Menlo, monospace; font-size: .9em; }
a { color: inherit; text-decoration: none; word-break: break-all; }
p, li, td, th, blockquote, code { overflow-wrap: anywhere; }
pre { white-space: pre-wrap; overflow-wrap: anywhere; }
hr { display: none; }

h1, h2, h3, h4 { font-family: "Archivo Narrow", "Arial Narrow", sans-serif; break-after: avoid; text-wrap: balance; }
h2 { font-size: 15pt; font-weight: 700; margin: 16pt 0 6pt; padding-bottom: 2pt; border-bottom: 1.2pt solid var(--ink); }
h3 { font-size: 12pt; font-weight: 600; margin: 11pt 0 4pt; }
h4 { font-size: 10.5pt; font-weight: 600; margin: 8pt 0 3pt; }

/* capa */
.capa { page: capa; height: 297mm; padding: 28mm 24mm 22mm 30mm; display: flex; flex-direction: column; justify-content: space-between; border-left: 14mm solid var(--ink); }
.capa .serie { font: 600 10pt "JetBrains Mono", monospace; letter-spacing: .12em; text-transform: uppercase; }
.capa h1 { font: 700 60pt/0.95 "Archivo Narrow", sans-serif; margin: 10mm 0 4mm; letter-spacing: -.01em; }
.capa .sub { font: 400 15pt "Source Sans 3", sans-serif; margin: 0; }
.capa .partes { border-top: 1.5pt solid var(--ink); padding-top: 5mm; }
.capa .partes .n { font: 600 10pt "JetBrains Mono", monospace; letter-spacing: .06em; text-transform: uppercase; margin-bottom: 3mm; }
.capa .partes ol { list-style: none; padding: 0; margin: 0; font: 600 16pt/1.5 "Archivo Narrow", sans-serif; }
.capa .partes ol span { font: 600 10pt "JetBrains Mono", monospace; color: var(--muted); margin-right: 3mm; }
.capa .rodape { display: flex; justify-content: space-between; align-items: flex-end; gap: 10mm; font-size: 9.5pt; }
.capa .selo { border: 1.5pt solid var(--ink); padding: 3mm 4mm; font: 600 9.5pt "JetBrains Mono", monospace; text-transform: uppercase; letter-spacing: .06em; line-height: 1.5; }

/* apresentação */
.apresentacao { break-before: page; break-after: page; font-size: 10pt; line-height: 1.4; }
.apresentacao h1 { font: 700 24pt/1.05 "Archivo Narrow", sans-serif; margin: 0 0 8pt; border-top: 5pt solid var(--ink); padding-top: 7pt; }
.apresentacao h2 { font-size: 12.5pt; border-bottom: 0.8pt solid var(--ink); margin: 9pt 0 4pt; }
.apresentacao blockquote { border: 0; border-left: 3pt solid var(--ink); background: none; font-style: italic; font-size: 10.5pt; padding: 0 0 0 10pt; margin: 0 0 9pt; }
.apresentacao p { margin-bottom: 4.5pt; }
.apresentacao .assinatura { margin-top: 8pt; font: 700 12pt "Archivo Narrow", sans-serif; text-align: right; }
.apresentacao .assinatura span { font: 500 9pt "JetBrains Mono", Menlo, monospace; color: var(--muted); }

/* antes de usar + sumário */
.preliminar h2 { margin-top: 0; }
.sumario { width: 100%; border-collapse: collapse; font-size: 10.5pt; margin-top: 6pt; }
.sumario td { border: 0; border-bottom: 0.6pt dotted var(--rule); padding: 4pt 0; vertical-align: top; }
.sumario tr.parte td { border-bottom: 1pt solid var(--ink); padding-top: 9pt; font: 700 11.5pt "Archivo Narrow", sans-serif; }
.sumario td.cap { font: 600 10pt "JetBrains Mono", monospace; width: 13mm; }
.sumario td.pg { text-align: right; font: 600 10pt "JetBrains Mono", monospace; width: 14mm; }
.sumario .secoes { display: block; font-size: 8.4pt; color: var(--muted); margin-top: 2pt; line-height: 1.35; }
.creditos { font-size: 9pt; color: var(--muted); border-top: 0.8pt solid var(--rule); padding-top: 6pt; margin-top: 14pt; }

/* abertura de parte */
.parte-abre { break-before: page; break-after: page; padding-top: 55mm; }
.parte-abre .rotulo { font: 600 11pt "JetBrains Mono", monospace; letter-spacing: .1em; text-transform: uppercase; color: var(--muted); }
.parte-abre h1 { font: 700 40pt/1.0 "Archivo Narrow", sans-serif; margin: 4mm 0 6mm; border-top: 6pt solid var(--ink); padding-top: 5mm; }
.parte-abre p.resumo { font-size: 12pt; max-width: 125mm; }
.parte-abre ol { list-style: none; padding: 0; margin-top: 8mm; font: 600 13pt/1.7 "Archivo Narrow", sans-serif; }
.parte-abre ol span { font: 600 10pt "JetBrains Mono", monospace; color: var(--muted); display: inline-block; width: 12mm; }

/* abertura de capítulo */
.capitulo { break-before: page; }
.abertura { border-top: 5pt solid var(--ink); padding-top: 8pt; margin-bottom: 14pt; }
.abertura .rotulo { font: 600 9pt "JetBrains Mono", Menlo, monospace; letter-spacing: .08em; text-transform: uppercase; color: var(--muted); }
.abertura h1 { font-size: 30pt; line-height: 1.02; margin: 6pt 0 8pt; font-weight: 700; }
.abertura .linha-meta { font: 500 9pt "JetBrains Mono", Menlo, monospace; color: var(--muted); }

blockquote { margin: 8pt 0 10pt; padding: 7pt 10pt; border: 0.8pt solid var(--rule); border-left: 3.5pt solid var(--ink); background: var(--soft); break-inside: avoid; }
blockquote p:last-child, blockquote ul:last-child { margin-bottom: 0; }
blockquote.aviso { border-left: 6pt double var(--ink); background: #f4f4f4; }

table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 9.2pt; line-height: 1.35; break-inside: auto; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
th, td { border: 0.6pt solid var(--rule); padding: 3.5pt 5pt; vertical-align: top; text-align: left; }
th { background: var(--soft); font-family: "Archivo Narrow", sans-serif; font-weight: 600; font-size: 9pt; }
td:empty { height: 16pt; }

figure.fig { margin: 10pt 0 14pt; break-inside: avoid; }
figure.fig svg { display: block; width: 100%; height: auto; max-height: 200mm; }
figure.fig figcaption { font-size: 9pt; line-height: 1.35; margin-top: 4pt; padding-top: 3pt; border-top: 0.6pt solid var(--rule); }
figure.sem-desenho .vazio { border: 0.8pt dashed var(--rule); height: 30mm; display: flex; align-items: center; justify-content: center; color: var(--muted); font-size: 9pt; }

/* página final */
.final { break-before: page; display: flex; flex-direction: column; gap: 10pt; padding-top: 40mm; }
.final .autor { font: 700 26pt/1.05 "Archivo Narrow", sans-serif; margin: 0; }
.final .contato { font: 600 12pt "JetBrains Mono", Menlo, monospace; margin: 0; }
.final .papel { font-size: 11pt; color: var(--muted); margin: 0 0 8mm; }
.final .bloco { border-top: 1pt solid var(--ink); padding-top: 6pt; max-width: 130mm; }
.final .bloco p { font-size: 9.5pt; }
.final .principio { font: italic 400 11pt "Source Sans 3", sans-serif; margin-top: 12mm; max-width: 120mm; }
""".replace("VERSAO", VERSAO).replace("AUTORLINHA", f"{AUTOR} | {CONTATO}")

FONTES = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
          'family=Archivo+Narrow:wght@500;600;700&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400'
          '&family=JetBrains+Mono:wght@500;600&display=swap">')

_FIG_LI = re.compile(r"<li><strong>Fig\. ([A-Z]\d+)\.(\d+) — (.*?)</strong>(.*?)</li>", re.S)


def _svg(cap, n):
    f = FIG_DIR / f"fig-{cap}-{n}.svg"
    if not f.exists():
        return None
    s = f.read_text(encoding="utf-8")
    s = re.sub(r"<\?xml[^>]*\?>", "", s)
    s = re.sub(r"<!DOCTYPE[^>]*>", "", s)
    return s.strip()


def inserir_figuras(h):
    """Troca a lista de legendas da seção de desenhos pelas figuras SVG (quando existem)."""
    # nota interna ("a especificação para o ilustrador está no arquivo...") não vai para o leitor
    h = re.sub(r"\s*A especificação (?:completa )?para o ilustrador[^<.]*(?:<code>[^<]*</code>)?[^<.]*\.", "", h)

    def ul(m):
        bloco = m.group(0)
        itens = _FIG_LI.findall(bloco)
        if not itens:
            return bloco
        partes = []
        for cap, n, titulo, resto in itens:
            svg = _svg(cap, n)
            legenda = f'<figcaption><strong>Fig. {cap}.{n} — {titulo.rstrip(".")}.</strong>{resto}</figcaption>'
            if svg:
                partes.append(f'<figure class="fig">{svg}{legenda}</figure>')
            else:
                partes.append(f'<figure class="fig sem-desenho"><div class="vazio">figura em produção</div>{legenda}</figure>')
        return "".join(partes)

    return re.sub(r"<ul>.*?</ul>", ul, h, flags=re.S)


def carregar(md_path: Path):
    texto = md_path.read_text(encoding="utf-8")
    texto = re.split(r"^## Registro editorial", texto, maxsplit=1, flags=re.M)[0]
    if not INTERNA and "S" in PARTES_SO_INTERNAS:
        # Se a edição pública não trouxer a Parte de Saúde, troca ou remove remissões a ela.
        texto = texto.replace("Quando ligar 192: Cap. S2, passo 16.", "Quando ligar 192: Cap. E1, seção 9.2.")
        texto = re.sub(r" \(Cap\. S\d[^)]*\)", "", texto)
    linhas = texto.splitlines()
    titulo = linhas[0].lstrip("# ").strip()
    m = re.search(r"Versão:\s*\**\s*(v[\d.]+)", texto)
    versao_cap = m.group(1) if m else ""
    corpo_ini = 1
    while corpo_ini < len(linhas) and not linhas[corpo_ini].startswith(">") and not linhas[corpo_ini].startswith("## "):
        corpo_ini += 1
    norm = []
    _item = re.compile(r"^\s*([-*+]|\d+\.) ")
    for l in linhas[corpo_ini:]:
        l = re.sub(r"^ {2,3}(?=\S)", "    ", l)
        # lista colada num parágrafo (ex.: "**Título**" e logo "- item"): precisa de linha em branco
        m_l = re.match(r"^((?:> ?)*|\s*)([-*+] )", l)
        if m_l and norm:
            pref = m_l.group(1)
            ant = norm[-1]
            ant_txt = ant[len(pref):] if ant.startswith(pref) else None
            if ant_txt is not None and ant_txt.strip() and not _item.match(ant_txt) \
                    and not ant_txt.lstrip().startswith(("|", ">")) \
                    and (pref.strip() or not ant.startswith("    ") or pref):
                norm.append(pref.rstrip())
        norm.append(l)
    corpo = "\n".join(norm)
    secoes = re.findall(r"^## (.+)$", corpo, flags=re.M)
    html_corpo = markdown.markdown(corpo, extensions=["tables", "sane_lists"])
    html_corpo = re.sub(r"<blockquote>\s*<p><strong>⚠", '<blockquote class="aviso"><p><strong>⚠', html_corpo)
    html_corpo = inserir_figuras(html_corpo)
    return titulo, versao_cap, secoes, html_corpo


def todos_capitulos():
    for i, parte in enumerate(PARTES, 1):
        for cod, arq in parte["capitulos"]:
            yield i, parte, cod, arq


def montar_html(paginas):
    dados = {cod: carregar(arq) for _, _, cod, arq in todos_capitulos()}

    linhas = []
    for i, parte in enumerate(PARTES, 1):
        linhas.append(f'<tr class="parte"><td colspan="3">Parte {i} — {html.escape(parte["nome"])}</td></tr>')
        for cod, _ in parte["capitulos"]:
            titulo, _, secoes, _ = dados[cod]
            nomes = " · ".join(re.sub(r"^\d+\.\s*", "", s) for s in secoes)
            linhas.append(f'<tr><td class="cap">{cod}</td><td><strong>{html.escape(titulo)}</strong>'
                          f'<span class="secoes">{html.escape(nomes)}</span></td><td class="pg">{paginas.get(cod) or ""}</td></tr>')

    lista_partes = "".join(f'<li><span>Parte {i}</span>{html.escape(p["nome"])}</li>' for i, p in enumerate(PARTES, 1))
    capa = f"""
<section class="capa">
  <div>
    <div class="serie">Cartilha de autonomia, sobrevivência e reconstrução</div>
    <h1>O Novo Mundo</h1>
    <p class="sub">Conhecimento para reconstruir a autonomia humana.</p>
  </div>
  <div class="partes">
    <div class="n">Nesta edição</div>
    <ol>{lista_partes}</ol>
  </div>
  <div class="rodape">
    <div>{AUTOR} | {CONTATO}<br>{DATA}<br>Licença Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)</div>
    <div class="selo">Edição preliminar {VERSAO}<br>Selo: Documentado</div>
  </div>
</section>"""

    apresentacao = ""
    if APRESENTACAO.exists():
        corpo_apr = markdown.markdown(APRESENTACAO.read_text(encoding="utf-8"), extensions=["tables", "sane_lists"])
        apresentacao = (f'<section class="apresentacao">{corpo_apr}'
                        f'<p class="assinatura">{AUTOR}<br><span>autor e editor · {CONTATO}</span></p></section>')

    preliminar = f"""
<section class="preliminar">
  <h2>Antes de usar esta edição</h2>
  <blockquote class="aviso"><p><strong>Edição preliminar {VERSAO}, para leitura e consulta pública.</strong> {AVISO_GERAL}</p></blockquote>
  <h3>Os selos de confiabilidade</h3>
  <ul>
    <li><strong>Documentado</strong>: baseado em fontes técnicas, científicas ou institucionais confiáveis. É o selo de todos os capítulos desta edição.</li>
    <li><strong>Testado</strong>: reproduzido na prática, com registro de procedimento, materiais e resultados. Nenhum capítulo tem este selo ainda.</li>
    <li><strong>Experimental</strong>: proposta ainda não validada. Não há conteúdo experimental nesta edição.</li>
  </ul>
  <h3>O que falta nesta edição</h3>
  <ul>{''.join('<li>' + x + '</li>' for x in FALTA)}</ul>
  <h3>Sumário</h3>
  <table class="sumario">{''.join(linhas)}</table>
  <div class="creditos">
    <p><strong>Licença.</strong> Creative Commons Atribuição 4.0 Internacional (CC BY 4.0): você pode copiar, redistribuir e adaptar, inclusive para fins comerciais, desde que cite a fonte. Texto: https://creativecommons.org/licenses/by/4.0/deed.pt-br</p>
    <p><strong>Como citar.</strong> {AUTOR}. <em>O Novo Mundo: cartilha de autonomia, sobrevivência e reconstrução</em>. Edição preliminar {VERSAO}, {DATA}.</p>
    <p><strong>Fontes de terceiros.</strong> Os fatos e números citados pertencem às fontes listadas em cada capítulo, sob as licenças delas. O texto desta cartilha é original; nenhuma figura ou trecho de terceiros foi reproduzido.</p>
  </div>
</section>"""

    corpo = []
    for i, parte in enumerate(PARTES, 1):
        caps_li = "".join(f'<li><span>{cod}</span>{html.escape(dados[cod][0])}</li>' for cod, _ in parte["capitulos"])
        corpo.append(f"""
<section class="parte-abre">
  <div class="rotulo">Parte {i}</div>
  <h1>{html.escape(parte["nome"])}</h1>
  <p class="resumo">{html.escape(parte["resumo"])}</p>
  <ol>{caps_li}</ol>
</section>""")
        for cod, _ in parte["capitulos"]:
            titulo, versao_cap, _, corpo_cap = dados[cod]
            meta = "Selo: Documentado" + (f" · Texto {versao_cap}" if versao_cap else "")
            corpo.append(f"""
<section class="capitulo" id="cap-{cod}">
  <div class="abertura">
    <div class="rotulo">Parte {i} · {html.escape(parte["nome"])} · Capítulo {cod}</div>
    <h1>{html.escape(titulo)}</h1>
    <div class="linha-meta">{meta}</div>
  </div>
  {corpo_cap}
</section>""")

    final = f"""
<section class="final">
  <p class="autor">{AUTOR}</p>
  <p class="contato">{CONTATO}</p>
  <p class="papel">Autor e editor de <em>O Novo Mundo</em></p>
  <div class="bloco">
    <p><strong>O Novo Mundo: cartilha de autonomia, sobrevivência e reconstrução.</strong> Edição preliminar {VERSAO}, {DATA}. Selo: Documentado.</p>
    <p><strong>Licença.</strong> Creative Commons Atribuição 4.0 Internacional (CC BY 4.0). Você pode copiar, redistribuir e adaptar, inclusive para fins comerciais, desde que cite a fonte: <em>O Novo Mundo</em>, {AUTOR} ({CONTATO}).</p>
    <p><strong>Contribua.</strong> Construiu um dos projetos, encontrou um erro ou tem uma fonte melhor? Envie para {CONTATO}. Reproduções documentadas transformam um capítulo “Documentado” em “Testado”, com crédito a quem reproduziu.</p>
  </div>
  <p class="principio">O conhecimento é uma das poucas ferramentas que podemos carregar sem ocupar espaço na mochila. E é uma das poucas que podemos transmitir sem perder o original.</p>
</section>"""

    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
            f'<title>O Novo Mundo — Cartilha ({VERSAO})</title>{FONTES}'
            f'<style>{CSS}</style></head><body>{capa}{apresentacao}{preliminar}{"".join(corpo)}{final}</body></html>')


def imprimir(html_txt: str, destino: Path):
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "cartilha.html"
        src.write_text(html_txt, encoding="utf-8")
        cmd = [CHROME, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
               f"--user-data-dir={tmp}/perfil", "--no-pdf-header-footer", "--virtual-time-budget=20000",
               f"--print-to-pdf={destino}", src.as_uri()]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)


def paginas_dos_capitulos(pdf: Path):
    leitor = PdfReader(str(pdf))
    textos = [(p.extract_text() or "").upper() for p in leitor.pages]
    achadas = {}
    for _, _, cod, _ in todos_capitulos():
        alvo = re.compile(rf"CAPÍTULO {cod}\b")
        achadas[cod] = next((i + 1 for i, t in enumerate(textos) if alvo.search(t)), None)
    return achadas, len(leitor.pages)


def main():
    global PARTES
    prontas = []
    for parte in PARTES:
        faltando = [arq.name for _, arq in parte["capitulos"] if not arq.exists()]
        if faltando:
            print(f"AVISO: Parte '{parte['nome']}' fora desta geração (faltam: {', '.join(faltando)})", file=sys.stderr)
        else:
            prontas.append(parte)
    if not prontas:
        sys.exit("Nenhuma parte pronta para gerar.")
    if not INTERNA:
        prontas = [p for p in prontas if p["cod"] not in PARTES_SO_INTERNAS]
    else:
        FALTA.insert(0, "<strong>RASCUNHO INTERNO, NÃO DISTRIBUIR.</strong> A Parte de Saúde ainda não foi revisada por um profissional de saúde e só pode circular entre revisores.")
    PARTES = prontas
    OUT.mkdir(parents=True, exist_ok=True)
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    rascunho = OUT / "_passada1.pdf"
    imprimir(montar_html({}), rascunho)
    paginas, _ = paginas_dos_capitulos(rascunho)
    rascunho.unlink()
    imprimir(montar_html(paginas), SAIDA)
    final, total = paginas_dos_capitulos(SAIDA)
    print(f"PDF: {SAIDA}\nPáginas: {total}\nInício dos capítulos: {final}")
    if final != paginas:
        print("AVISO: numeração do sumário divergiu entre passadas", paginas, final, file=sys.stderr)


if __name__ == "__main__":
    main()
