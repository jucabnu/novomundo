# Parte de Energia — Especificação das figuras para o ilustrador (v0.3)

*Arquivo interno. Não vai para o leitor. Data: 2026-11-25. As legendas curtas ficam na seção 10 de cada capítulo; aqui está o detalhe de desenho. O Cap. E1 não tem figuras nesta versão.*

## Regras gerais (valem para todas as figuras)

- A4 **preto e branco**: traço, hachura, retícula leve. Nada depende de cor; cores de LED vão como rótulo ("vermelho", "amarelo").
- **Desenhos originais.** Não copiar, traçar nem redesenhar fotos, desenhos ou moldes de nenhuma fonte (a Cornell não declara licença; Vishay, Kingbright e demais fabricantes têm direitos reservados).
- **Só cotar o que a fonte dá.** O resto vai sem cota e sem escala, com a nota "sem medida na fonte".
- Legendas em português, sem serifa, mínimo 8 pt. Polaridade por rótulo "+"/"−" e traço mais grosso no "+", sem tracejado.
- Quem mexe em ímã ou gira um gerador usa **óculos com proteção lateral**, sem pulseiras, cabelo preso. Nenhuma criança pequena na cena, nem perto de partes que giram.
- Numeração por capítulo: Fig. E2.N, Fig. E3.N.

## Cap. E2 — Gerador de bancada

**Fig. E2.1 — As peças** (início da seção 9). Um terço de página, peças lado a lado, sem escala: tubo de 50 mL com marcas e furos na de 40 mL; carretel; quatro discos com "N" numa face plana e "S" na outra; clipe grande endireitado; clipe extra; dois pedacinhos; massa adesiva; LEDs; transparência; lixa; canudo; pinça. Cotas permitidas: disco **Ø 12,7 × 3,2 mm**; pedacinho **≈ 19 mm**; lixa **≈ 25 × 25 mm** [Cornell]; pernas do LED com diferença de **1,5 ± 1 mm**, perna curta = catodo [Kingbright]. Legenda: "magnetizado na espessura: polos nas faces planas" [Magnet4Less].

**Fig. E2.2 — Enrolando a bobina** (passos 4 a 6). Um terço de página, vista lateral sem escala, setas numeradas: (1) fio preso com fita abaixo dos furos; (2) enrolamento em volta do tubo, na altura dos furos; (3) pedacinhos de clipe espetados, fio por fora deles; (4) sobra solta; (5) fio cortado; (6) fita na base. **Sem** seta de sentido de enrolamento (a regra do sentido é de outro gerador).

**Fig. E2.3 — Ímãs no eixo** (passos 11 e 12). Meia página, dois quadros: (a) corte visto de cima, eixo de furo a furo, um disco de cada lado do arame com as faces planas no eixo, pinça segurando o eixo; (b) idem com quatro discos, dois de cada lado. Única cota: o disco. **Sem cota** de folga, diâmetro do tubo ou do furo. **Não desenhar** esquema de polos girando nem "meia volta" (cortado na v0.3 por ser inferência).

**Fig. E2.4 — O cata-vento** (passos 9 e 13). Meia página. Em cima, quatro quadrinhos da sequência descrita no passo 9: quadrado de transparência; cortes nas diagonais, do canto em direção ao centro, sem chegar ao centro; um canto de cada ponta dobrado até o centro; fita no centro e furo do percevejo. Embaixo, vista lateral: tubo com bobina, eixo saindo pelo furo, cata-vento na ponta, pontinha dobrada, fita; pessoa de óculos soprando com canudo. **Sem cotas** ("sem medida na fonte"). Não reproduzir o molde da Cornell.

**Fig. E2.5 — Ligação dos LEDs** (passos 14 e 15). Um terço de página. Esquerda: LEDs torcidos, perna longa com perna curta de cada lado, rótulos "anodo (+), perna longa" e "catodo (−), perna curta" [Kingbright; Cornell]. Direita: esquema, bobina (símbolo de indutor) com dois LEDs em antiparalelo, rótulos "LED vermelho" e "LED amarelo", setas do sentido em que cada um conduz. Nota: "sem resistor: só com este gerador" [Cornell; Broadcom].

## Cap. E3 — Gerador com motor de passo

**Sem cotas** de base, suporte ou manivela (não há fonte). Se a manivela aparecer, sem detalhe de fixação.

**Fig. E3.1 — Tipos de motor pelos fios** (passo 3). Largura inteira, um terço de página. Quatro esquemas com bobinas como molas: 4 fios (A1–A2, B1–B2, "serve"); 6 fios (fio extra no meio, "serve: só as pontas"); 5 fios (centros unidos num fio, "separe"); 8 fios (quatro meias-bobinas, "separe"). Base: Condit & Jones/Microchip, 2004; RepRap Wiki, 2016.

**Fig. E3.2 — Achando as bobinas** (passos 5 a 7). Meia página. Motor de 4 fios em leque e multímetro em Ω; quadros "mesma bobina → número" e "bobinas diferentes → OL"; quadro extra "dois fios encostados: ficou mais pesado = mesma bobina"; destaque "eixo parado".

**Fig. E3.3 — A ponte** (passos 12 a 14). Meia página. Em cima, o esquema com cantos "+", "−", "~", "~", D1 a D4 e os nomes de borne do passo 13 (disposição conforme Vishay, doc. 88769, 2020; desenho próprio). Embaixo, a mesma ponte na barra de conectores, vista de cima, faixa de cada diodo visível, 5 bornes numerados, fios A1 e A2 chegando.

**Fig. E3.4 — Duas pontes separadas** (passo 15). Um terço de página. Bobina A → ponte 1 → resistor → LED; bobina B → ponte 2 → resistor → LED. Um "X" entre as saídas: "não ligue uma na outra".

**Fig. E3.5 — Medindo** (passo 16; seção 11). Meia página. (a) multímetro em tensão contínua na saída, nada mais ligado: "em vazio"; (b) multímetro nas pontas do resistor de carga: "com carga", com **P = V² ÷ R**. Destacar COM e VΩ e um "X" no borne A/mA.

**Fig. E3.6 — Reconhecendo as peças** (passos 11 e 18). Um terço de página, tamanho próximo do real: diodo com faixa (= catodo); LED com perna longa (anodo) e curta (catodo), conforme o desenho da ficha Kingbright WP7113ID; ponte pronta com "~ ~ + −".
