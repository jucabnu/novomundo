# O Novo Mundo

**Cartilha de autonomia, sobrevivência e reconstrução.** Em português, preta e branca, pronta para imprimir em A4 e livre para circular.

Ela ensina o que mantém as pessoas vivas e de pé quando os serviços param: tornar a água segura para beber, agir numa emergência de saúde, acender e usar o fogo com segurança, proteger a casa e improvisar abrigo, guardar, conservar e plantar comida, produzir e medir energia, cuidar de pilhas e baterias, se comunicar quando a rede cai, inclusive pelo rádio, lidar com produtos químicos de casa sem se ferir, usar ferramentas, cordas e nós, e medir, ler o céu e o tempo e mover peso com segurança. Cada capítulo explica o porquê antes do passo a passo, traz os avisos antes do passo perigoso e diz com todas as letras o que não sabemos.

> **Edição preliminar v0.11.** Todo o conteúdo tem o selo **Documentado**: vem de fontes publicadas e lidas (órgãos de saúde, Corpos de Bombeiros, universidades, normas), mas **ninguém da equipe construiu nem testou os projetos**.
> - **A Parte de Saúde não foi revisada por um profissional de saúde.** Ela não substitui um curso de primeiros socorros nem o atendimento. Em emergência, ligue **192** primeiro.
> - **A Parte de Fogo não foi revisada por um bombeiro.** Em incêndio, saia e ligue **193**.
> - **A Parte de Comunicação não foi revisada por um radioamador nem pela Anatel.** As regras de transmissão mudam; confira antes de comprar ou usar um rádio.

## Baixar

O PDF de cada versão fica em **[Releases](../../releases)**.

## O que já existe

| Parte | Capítulos | Estado |
|---|---|---|
| 1. Água, saneamento e higiene | A1 a A5 | v0.2 |
| 2. Saúde e primeiros socorros | S1 a S4 | v0.1, sem revisão profissional |
| 3. Fogo e calor | F1 a F4 | v0.1, sem revisão de bombeiro |
| 4. Abrigo e moradia | B1 a B4 | v0.1 |
| 5. Alimento e nutrição | C1 a C4 | v0.1 |
| 6. Energia e eletricidade | E1 a E4 | v0.3; E4 (baterias e pilhas) v0.1 |
| 7. Comunicação e rádio | R1 a R4 | v0.1, sem revisão de radioamador |
| 8. Química do dia a dia | Q1 a Q4 | v0.1 |
| 9. Ferramentas e trabalho manual | T1 a T4 | v0.1; figuras dos nós ainda esquemáticas |
| 10. Ciência prática | N1 a N4 | v0.1 |

Com a Ciência, as 10 partes do plano ([`editorial/PLANO-PARTES.md`](editorial/PLANO-PARTES.md)) estão escritas. Antes da v1.0 faltam a revisão por profissionais de saúde e bombeiros, as figuras dos nós refeitas e conferidas e o nome definitivo.

## Os selos

- **Documentado:** baseado em fontes técnicas, científicas ou institucionais confiáveis.
- **Testado:** reproduzido na prática, com registro de procedimento, materiais e resultados. Nenhum capítulo tem este selo ainda. **Você pode mudar isso** (veja abaixo).
- **Experimental:** proposta ainda não validada.

## Como contribuir

Você não precisa saber programar.

- **Achou um erro?** [Abra um aviso de erro](../../issues/new?template=erro.yml).
- **Conhece uma fonte melhor?** [Sugira a fonte](../../issues/new?template=fonte.yml).
- **Construiu ou testou um projeto?** [Conte a reprodução](../../issues/new?template=reproducao.yml). Uma reprodução bem registrada é o que transforma um capítulo "Documentado" em "Testado".
- **Quer editar o texto direto?** Leia o [CONTRIBUTING.md](CONTRIBUTING.md) e mande um *pull request*.

Toda mudança precisa de fonte. É a regra que mais protege quem vai seguir a cartilha numa crise.

## Como está organizado

```
cartilha/      os capítulos em Markdown (00-apresentacao, A1..A5, S1..S4, F1..F4, B1..B4, C1..C4, E1..E4, R1..R4, Q1..Q4, T1..T4, N1..N4)
figuras/       as figuras em SVG (fig-A2-3.svg = Fig. A2.3)
editorial/     índices, especificação das figuras e decisões do editor de cada parte
reproducao/    kits para quem quer construir e medir um projeto
ferramentas/   gerador do PDF e contador de palavras
```

Cada capítulo termina com um **Registro editorial**: as fontes usadas, o que foi cortado por falta de fonte e as decisões do editor. Ele não entra no PDF, mas fica aqui por transparência.

## Gerar o PDF

Precisa de Python 3 e do Google Chrome ou Chromium.

```
python3 -m venv .venv
.venv/bin/pip install -r ferramentas/requirements.txt
.venv/bin/python ferramentas/gerar_pdf.py
```

O PDF sai em `pdf/`.

## Licença

- **Texto e figuras:** [Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](LICENSE). Copie, imprima, traduza, adapte e distribua, inclusive para fins comerciais, citando a fonte.
- **Código em `ferramentas/`:** [MIT](ferramentas/LICENSE).

**Como citar:** Juliano H. S. Vieira. *O Novo Mundo: cartilha de autonomia, sobrevivência e reconstrução*. Edição preliminar v0.11, 2026. CC BY 4.0.

Editor: **Juliano H. S. Vieira | @JHVSys**
