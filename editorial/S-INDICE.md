# Parte de Saúde — Saúde e primeiros socorros · Índice editorial

*Arquivo interno. Não vai para o leitor. Versão **v0.1, 2026-12-02** (editor de fechamento), depois da revisão cética dos quatro capítulos.*

- **Obra:** cartilha única dividida em partes. Esta é a **Parte de Saúde** (S1 a S4). As outras são a de Água (A1 a A5) e a de Energia (E1 a E3).
- **Selo** de todos os capítulos: **Documentado**. Nada foi testado, e nenhum profissional de saúde revisou o texto. Cada capítulo diz isso no quadro do início.
- **Licença:** CC BY 4.0. O texto é original. Nenhuma fonte desta parte tem licença compatível (as fontes são © ou NC/ND), então elas servem só como base de fatos, e todas as figuras são desenhos nossos.
- **Regras próprias desta parte:** nenhuma dose de remédio; nenhum procedimento que corte, fure, feche ou entre no corpo; na divergência entre fontes, a mais cautelosa.

---

## 1. Sumário

| Cap. | Título | Arquivo | Seções e passos |
|---|---|---|---|
| S1 | Emergências que matam rápido | `S1-emergencias-que-matam-rapido.md` | 16 seções; seção 9 (passos 1–53): Parte 0 cena e pedido de ajuda (1–5); 1 respira? (6–8); 2 posição lateral (9–14); **3 RCP só com as mãos e DEA** (15–24); 4 engasgo, adulto, criança e bebê (25–33); **5 sangramento grave e torniquete** (34–48); 6 choque (49–53) |
| S2 | Feridas, queimaduras e tétano | `S2-feridas-queimaduras-tetano.md` | 16 seções; seção 9 (passos 1–30): Parte 0 segurança e sangramento (1–2); 1 lavar e cobrir (3–8); 2 olhar todo dia (9–10); **3 queimadura por calor (11–16)**; 4 química (17–19); 5 choque elétrico (20–21); **6 tétano (22–24)**; 7 mordida e raiva (25–30) |
| S3 | Calor, frio e clima extremo | `S3-calor-frio-clima-extremo.md` | 16 seções; seção 9 (passos 1–32): Parte 1 prevenir no calor (1–6); 2 cãibra e exaustão (7–9); **3 insolação (10–15)**; 4 prevenir no frio (16–18); **5 hipotermia (19–25)**; 6 geladura (26–29); 7 aquecer a casa e abrigo (30–32) |
| S4 | Doenças de mosquito, leptospirose e animais peçonhentos | `S4-doencas-vetores-animais.md` | 16 seções; seção 9 (passos 1–43): Parte 1 febre (1–9); **2 sinais de alarme (10–12)**; 3 evitar a picada (13–17); 4 leptospirose (18–21); **5 picada de cobra, escorpião ou aranha (22–34)**; 6 prevenção em casa e no mato (35–43); 11.2 ficha da febre; 11.3 ficha da enchente |
| — | Figuras (para o ilustrador) | `S-FIGURAS.md` | Regras gerais + Figs. S1.1–6, S2.1–6, S3.1–6, S4.1–6 (**24 figuras**) |

**Onde mora cada regra.** Os outros capítulos remetem a esses lugares; o aviso específico de cada passo continua no próprio passo.

| Regra | Onde |
|---|---|
| Cena segura, pedido de ajuda, 192 no viva-voz | S1, Parte 0 |
| RCP e DEA (todas as idades) | S1, Parte 3 (S2 passo 20, S3 passos 15 e 25 remetem) |
| Sangramento grave e torniquete | S1, Parte 5 (S2 passo 2 remete) |
| Torniquete **nunca** em picada | S1, aviso antes do passo 34; S4, aviso antes do passo 22 |
| Sangramento pequeno, ferida, infecção | S2, Partes 0 a 2 |
| Queimadura por calor: 20 min e quando é grave | A1, 9.8 (regra curta); S2, Parte 3 (completa) |
| Tétano: quando ir ao serviço | S2, Parte 6 (S4 passo 34 e A1 9.6 remetem) |
| Raiva e mordida | S2, Parte 7 |
| Desidratação e soro | A5, Partes 4 e 5 (S3 e S4 remetem) |
| Criadouros do mosquito | A3, Parte 11 e Fig. A3.9 (S4 remete) |
| Enchente e leptospirose | A1, 9.6 (regra curta); S4, Parte 4 (completa) |
| Fogo, fumaça e monóxido de carbono | A1, 9.8; S3, Parte 7 (aquecer a casa) |
| Telefones | A1, 10.1 |
| Remédios a **evitar** na dengue, zika e chikungunya | S4, seção 8 e aviso antes do passo 3 |

---

## 2. Contagem de palavras

**Critério da parte**, o mesmo do `A-INDICE.md`:
- **Texto ao leitor:** do título até o fim das Limitações (antes da seção 16), **sem** as chaves de citação entre colchetes e sem os sinais de Markdown.
- **Faixa:** 3 500 a 6 000 palavras.
- **Bruto:** é o `wc -w` do mesmo trecho, com as chaves e a marcação.
- **Script:** `conta.py` do scratchpad, o mesmo usado na Parte de Água.

| Capítulo | Texto ao leitor (critério) | Bruto, até Limitações | Arquivo inteiro (`wc -w`) | Na faixa? |
|---|---|---|---|---|
| S1 | 5 960 | 6 966 | 8 448 | sim (40 abaixo do teto) |
| S2 | 5 906 | 6 926 | 8 362 | sim (94 abaixo do teto) |
| S3 | 5 138 | 6 157 | 7 585 | sim |
| S4 | 5 875 | 7 157 | 8 457 | sim |
| S-FIGURAS | — | — | 3 234 | — |
| **Total dos 4 capítulos** | **22 879** | **27 206** | **32 852** | |

*Contagem feita em 2026-12-02, depois das correções do fechamento (S1, seção 3.2: −20; S2, seção 6.1: cerca de +15).*

- **S1 e S2 estão no teto.** Qualquer acréscimo pede corte. Candidatos a corte no S2: as notas de divergência mais longas e a lista de prevenção da seção 13 (decisão 10). No S1: as notas entre parênteses dos passos 15, 18 e 28.
- **S3** tem folga de cerca de 860 palavras; é o lugar para crescer, se a Parte 6 (geladura) ficar inteira.
- As estimativas de contagem nos registros v0.1 dos capítulos (S1 "cerca de 5 870"; S3 "≈ 5 950", bruta) ficaram superadas por esta tabela.

---

## 3. Números-chave da parte (tabela única)

"Nota" é a divergência citada no texto mas não usada na instrução: vale a orientação mais cautelosa.

| Assunto | Valor usado na instrução | Fonte | Divergência em nota | Cap. |
|---|---|---|---|---|
| Ver se respira | no máximo **10 s**; não tomar pulso | ERC 2025; IFRC 2020; SBC 2019 | — | S1 |
| RCP adulto | **5–6 cm**; **100–120/min**; deixar o peito voltar; só apertões para quem não fez curso | ERC SBV 2025; SBC 2019; IFRC 2020 | material brasileiro antigo: pausar para checar (não usado) | S1 |
| RCP criança e bebê | um terço do peito; bebê **~4 cm**; nunca > 6 cm; ventilar só quem aprendeu | ERC resumo 2025; IFRC 2020 | — | S1 |
| RCP na cama | começar na cama se não der para descer na hora | ERC SBV 2025 | fontes brasileiras: superfície rígida | S1 |
| Revezar na RCP | a cada **1–2 min** | IFRC 2020 | — | S1 |
| DEA | cada minuto de atraso tira **10 %**; < 25 kg (~8 anos): modo infantil, placa nas costas | ERC leigos 2025 | — | S1 |
| Quando parar a RCP sem socorro | sinal de vida, ajuda chegou, exaustão física ou perigo | **requisito desta cartilha** | nenhuma fonte para leigo | S1 |
| Engasgo adulto e criança | até **5 tapas** → até **5 apertões**, alternando; obeso e gestante no fim: no peito | ERC 2025; AHA 2025; MS SAMU 2016; SAMU-SP 2022 | SAMU-SP ("não bata nas costas") e MS (só apertão) | S1 |
| Engasgo bebê | 5 tapas + 5 apertões no peito com **dois dedos**; nunca na barriga | SBP 2023 e 2025; AHA 2025 | ERC: dois polegares; AHA: calcanhar da mão | S1 |
| Torniquete | **5–7 cm acima**, nunca na junta; anotar a hora; nunca soltar; segundo acima se ainda sangra | ERC 2025; ACS 2019; MS SAMU 2016; SAMU-SP 2022 | SAMU-SP: virilha ou axila (decisão 1) | S1 |
| Torniquete improvisado | só como único recurso; pano ≥ **10 cm**; bastão de madeira; falha muito (plástico quebra 70 %, sem bastão 1 em 22) | IFRC 2020; MS SAMU 2016; SAMU-SP 2022 | SAMU-SP: "cerca de 10 cm" | S1 |
| Tempo máximo do torniquete | **não instruído** | — | MS SAMU 2016 (profissional): "idealmente até 2 h" | S1 |
| Prevenção do engasgo infantil | 84 % em < 5 anos; pipoca, bala dura, amendoim só depois de 4 anos | SBP 2023 | — | S1 |
| Sobrevida da parada com ajuda | ~**15 %**; sem ninguém, impossível | ERC leigos 2025 | — | S1 |
| Queimadura por calor | **~20 min** de água corrente fria, não gelada; grave: 192 antes de terminar | OMS 2026 | SAMU-SP 2022 e MS/BVS 2004: ~10 min; IFRC: ≥ 10, de preferência 20 | S2 (= A1 9.8, E1 9.2) |
| Queimadura grave | bolhas > **10 mãos** (mão ≈ 1 %); rosto, pescoço, mãos, pés, genitais, dobras; circular; sem dor; vias aéreas; **< 3 ou > 65 anos** | SAMU-SP 2022; MS 2012; OMS 2026 | MS 2012: 20 % no adulto | S2 |
| Queimadura em criança | maior que bolinha de pingue-pongue → atendimento | MMFDH 2022 | — | S2, A1 |
| Queimadura química | **≥ 30 min** de água; olho **~15 min**, de dentro para fora | MS 2012; SAMU-SP 2022 | SBP: 20 min; IFRC: até a dor passar | S2 |
| Nada na queimadura | nem pomada, gelo, manteiga, mel, babosa | MS; SAMU-SP; SBP; OMS | IFRC admite vaselina, mel, babosa | S2 |
| Olhar a ferida | a cada **24 h** | CDC 2017 | — | S2 |
| Tétano: incubação | 3–21 dias (média 5–15) | MS tétano 2024 | — | S2 |
| Tétano: ir ao serviço | não sabe; < 3 doses; alto risco e última dose ≥ **5 anos**; qualquer ferida e ≥ **10 anos** | MS tétano 2024 (Quadro 4) | SAMU-SP: só > 10 anos | S2 |
| Tétano: esquema SUS | 2, 4, 6 meses; reforços 15 meses e 4 anos; dT a cada 10 anos | MS tétano 2024 | — | S2 |
| Mordida: lavar | **≥ 15 min** com água e sabão | OMS raiva 2026 | MS: "abundantemente", sem tempo | S2 |
| Observar cão ou gato | **10 dias**, só cão e gato | MS NT 8/2022 | SAMU-SP: qualquer animal desconhecido | S2 |
| Raiva: incubação | média 45 dias; 1 semana a 1 ano | MS raiva s.d.; OMS 2026 | — | S2 |
| Horário de evitar esforço no calor | **10h–16h** | MS guia 2025 | MS NT 38/2023: 10h–15h | S3 |
| Beber no calor | mínimo **2 L/dia**, mais no calor | MS guia 2025 | OMS: 2–3 L | S3 |
| Ventilador | até **~32 °C** dentro de casa | CDC 2026 | OMS: 40 °C | S3 |
| Exaustão pelo calor | atendimento se não melhorar em **30 min** | MS guia 2025 | CDC: 1 h | S3 |
| Cãibra | atendimento se durar > **1 h** | CDC 2026 | — | S3 |
| Insolação | **192** antes de tudo; limite **39 °C** ou sinais; nada para beber; nada de antitérmico | OMS 2024; IFRC 2020; CDC 2026; MS guia 2025 | 39,4–40 °C em outras fontes; OPAS e IFRC admitem líquido a quem está consciente | S3 |
| Imersão em água fria | só adulto acordado e segurado; **~15 min** ou < 39 °C, "e não menos" | IFRC 2020; regras de segurança = **requisito desta cartilha** | OMS: "se possível e seguro" | S3 |
| Hipotermia | < **35 °C**; **192 em qualquer suspeita** | MS NT 24/2026; IFRC 2020 | MS: SAMU imediato só nos sinais graves | S3 |
| Geladura | 0 °C ou menos; reaquecer só sem risco de recongelar **e** atendimento a > **2 h**; água morna ~**30 min** | IFRC 2020; CDC 2026 | CDC sem a condição das 2 h; IFRC: água a 37–39 °C | S3 |
| Criança no calor: 192 | > **8 h** sem urinar, confusão, convulsão etc. | UNICEF s.d. | — | S3 |
| Idoso na onda de calor | visitar **2×/dia** | CDC 2026 | — | S3 |
| Dengue | febre **2–7 dias**; fase crítica **3º–7º dia**, quando a febre baixa; voltar no dia em que baixar ou no **5º dia**; líquidos até **24–48 h** depois | MS dengue 2024 | — | S4 |
| Sinais de alarme da dengue | **8** sinais (6 do MS leigo + 4 da OMS, com sobreposição); choque → 192 | MS portal; MS dengue 2024; OMS 2025 | MS FAQ inclui enjoo (nota) | S4 |
| Remédios a evitar | AAS, anti-inflamatórios, corticoides | MS dengue 2024; MS chikungunya 2017; OMS 2025 | — | S4 |
| Grupo de risco | **60 anos** ou mais; < 2 anos; gestante | MS portal | outras páginas do MS: 65 anos | S4 |
| Repelente em criança | < 2 anos só com orientação médica; 2–12 anos DEET ≤ **10 %**, ≤ **3×/dia** | MS dengue, portal | — | S4 |
| Leptospirose | sintomas em **1–30 dias** (em geral 7–14); ir **imediatamente**; grave ~**15 %** | MS FAQ 2026; MS s.d. | A1 9.6: "procure o serviço" (decisão 20) | S4, A1 |
| Escorpião | sinais no corpo todo de minutos a **2–3 h**; criança: serviço já | MS peçonhentos, portal | — | S4 |
| Aranha-marrom | ferida piora em **24–72 h** | IVB 2025 | — | S4 |
| Picada: água para beber | só acordada e sem enjoo nem vômito | MS PCDT ofídicos 2026 | Guia MS 2024: sem ressalva | S4 |
| Picada: membro | elevado e parado; não andar se der para carregar | MS Guia 2024; PCDT 2026 | OMS-SEARO: tala, tipoia, deitado de lado | S4 |
| Escorpião: capturar | só foto | — (regra mais cautelosa) | MS: pote, "se se sentir seguro" | S4 |
| Quintal | faixa limpa de **1–2 m**; botas evitam ~**75 %** das picadas | MS Guia peçonhentos 2024 | — | S4 |
| Telefones | **192** SAMU; **193** Bombeiros; Disque-Intoxicação **0800 722 6001**; CIATox do estado | A1 10.1 | — | todos |

---

## 4. Cortes por falta de fonte ou por regra (consolidado)

**Regra "nenhuma dose"**
- Aspirina, adrenalina, glicose e naloxona (ERC); ibuprofeno e AAS com dose na geladura (IFRC); doses e volumes de soro e vacina antirrábica; doses de antitérmico, volume de líquido por kg, ampolas e plaquetas (dengue).
- Mantido só o que **evitar**, com fonte oficial (antitérmico na insolação; AAS, anti-inflamatório e corticoide na dengue; anti-inflamatório na picada de cobra), e "siga a bula ou o profissional de saúde".

**Regra "nada invasivo"**
- Tamponamento de ferida (ACS ensina a leigos); costurar, colar, drenar, "abrir em cruz", desbridar; tirar objeto encravado; enfaixamento compressivo da OMS para cobras da Ásia.

**Sem fonte ou contraindicado hoje**
- Pontos de pressão e elevar o membro no sangramento (CICV 2006, superado).
- Ventilação boca a boca como técnica (exige treino).
- Autoengasgo e aparelhos de sucção.
- "Levar ao ar livre" na suspeita de monóxido de carbono (continua sem fonte, como no A1).
- Posição de lado ao tirar da água na insolação.
- Construção de abrigo; repelente caseiro, tela improvisada, mosquiteiro impregnado.
- Pomada antibiótica, água morna para lavar ferida, antisséptico em casa.
- "Peçonhentos entram em casa depois da enchente" (só resumo de busca do Butantan).
- Cobertor elétrico (pressupõe energia); dados de mortalidade por calor (espaço).

**Fora do escopo da v0.1**
- Dor no peito, AVC, convulsão e afogamento como capítulos.
- Lagarta (*Lonomia*), abelha, água-viva, febre amarela, malária, Oropouche.
- Ferida crônica, de diabético e úlcera.
- Diluição de hipoclorito para limpar lama de enchente (decisão 19).

---

## 5. DECISÕES PENDENTES DO AUTOR

*Uma linha cada. "Rec." é a recomendação do editor de fechamento.*

1. **S1, lugar do torniquete** (5–7 cm acima × virilha/axila do SAMU-SP). Rec.: manter 5–7 cm (ERC, ACS, MS) e levar ao revisor de saúde.
2. **S1, torniquete improvisado** (passo 45). Rec.: manter, só como último recurso e com os dados de falha; não desenhar.
3. **S1, tamponamento.** Rec.: manter fora (regra "nada invasivo").
4. **S1, limite de 2 h do torniquete.** Rec.: não instruir; segue como lacuna em 15.2.
5. **S1, tapas antes do apertão** (diretrizes de 2025 × material brasileiro). Rec.: manter 2025 e confirmar com o revisor.
6. **S1, remédio próprio receitado** (bombinha, caneta). Rec.: manter a frase; ela não traz dose.
7. **S2, frase da penicilina benzatina.** Rec.: manter; é fato do MS e não traz dose.
8. **S2, técnica da bacia.** Rec.: manter, com o requisito "esta água não se bebe".
9. **S2, filme plástico de cozinha.** Rec.: manter como segunda opção, depois do pano limpo que não grude (OMS, IFRC).
10. **S2, lista de prevenção de queimadura** (seção 13). Rec.: manter na v0.1 e mudar para o F4 quando a Parte de Fogo existir; isso libera cerca de 80 palavras no S2.
11. **S3, imersão em água fria em casa.** Rec.: manter, restrita como está, e pedir a revisão de saúde; a figura fica sem imersão.
12. **S3, Parte 6 (geladura)** inteira ou em caixa. Rec.: manter inteira; o S3 tem folga de palavras e a serra do Sul tem o risco.
13. **Fontes NC/ND só como base de fatos** sob CC BY 4.0. Rec.: confirmar; é a mesma regra da Parte de Água.
14. **S4, passo 32 (torniquete já posto na picada).** Rec.: manter "não aperte mais, não solte, leve e avise", que bate com a OMS, e exigir o revisor.
15. **S4, compressa fria "de 4 em 4 h por 20 min"** (guia profissional). Rec.: não incluir na v0.1; fica "compressa fria, nunca calor".
16. **S4, 8 ou 6 sinais de alarme.** Rec.: manter os 8, porque dão mais motivos para ir.
17. **S4, ampliar o escopo** (lagarta, abelha, água-viva). Rec.: deixar para depois da v1; o S4 está a 125 palavras do teto.
18. **Revisão profissional:** exigir revisão de um profissional de saúde antes da v1.0 de **toda** a Parte de Saúde. Rec.: sim; é condição para trocar o selo.
19. **Hipoclorito para lama de enchente** (MS leptospirose: 400 mL em 20 L, 15 min, no dossiê S4): não está no A1, A3 nem A4. Rec.: incluir no A1, 9.6, na próxima rodada da Água, depois de reler a fonte.
20. **A1, 9.6, leptospirose:** "procure o serviço" × S4 "imediatamente" (FAQ do MS). Rec.: alinhar o A1 para "imediatamente" e remeter ao S4, Parte 4.
21. **A1, 9.8, "quando ligar 192" na queimadura** remete ao E1, 9.2. Rec.: remeter também ao S2, passo 16, que tem a lista completa.
22. **A1 e A5, lacuna "sem fonte brasileira sobre monóxido de carbono".** Rec.: citar o MS, guia 2025, p. 151 ("não aquecer com carvão"; "vedar mantendo ventilação"), achado no S3.

---

## 6. Pendências

**Leituras que faltam (antes da v1.0)**
- **S1:** diretriz completa da AHA 2025; Guia Prático de engasgo da SBP 2025; diretriz da SBC posterior a 2019; material da Cruz Vermelha Brasileira; material do MS para leigos sobre RCP, engasgo e sangramento; URL do PDF do MS/SAMU 2016; versão da licença CC da SBC 2019.
- **S1, 15.2:** exceção "pressão, exceto na cabeça" do SAMU-SP; quando parar a RCP sem socorro; torniquete por horas.
- **S2:** ~~Nota Técnica Conjunta nº 35/2026 (raiva)~~ (feito 2026-12-06: lida; trata do soro para o serviço, confirma NT 8/2022 vigente, Parte 7 não muda); ~~ILCOR 2025 sobre resfriamento de queimadura~~ (feito 2026-12-06: sem tempo fixo; 20 min da OMS mantidos; frase na 15.2); fonte oficial de saúde para 20 min no olho com produto químico (2026-12-06: não achada; ERC 2025 completo e AHA/Cruz Vermelha 2024 bloqueados, 403); nota de uso de conteúdo do CDC; fonte brasileira para leigos sobre sinais de infecção e curativo improvisado.
- **S3:** IFRC e ERC 2025 (os números de resfriamento e geladura vêm da IFRC 2020); redação exata do CDC, da OPAS e do UNICEF (lidos só por extrator); NT 18/2023 pelo código do SEI; OMS sobre frio; Defesa Civil nacional.
- **S4:** Instituto Butantan (403; de novo em 2026-12-06); sinais de alarme da dengue no bebê e na gestante (guia profissional, não extraídos).

**Antes de imprimir**
- ~~Reconfirmar o Disque-Intoxicação **0800 722 6001** em fonte oficial atual~~ (feito 2026-12-06: guia MS/SVSA 2026, 24 horas; chave no A1, 10.1; limitação do S4 retirada).
- Unificar as chaves de citação da mesma obra entre capítulos na diagramação: [Ministério da Saúde, leptospirose, s.d.] (A1, S4) e [MS, leptospirose FAQ 2026]; [IFRC, 2020] em S1, S2 e S3 é a mesma obra.
- Encomendar as 24 figuras (`S-FIGURAS.md`) e trocar as descrições da seção 10 pelas legendas finais.

**Pauta da próxima rodada da Saúde**
- **Dor nas costas** ao erguer e carregar peso (decisão 11 do N-INDICE, N4). Só pauta: nenhum capítulo escrito. Precisa de fonte oficial de saúde (MS, OMS, OPAS) para leigo; o N4 também pede fonte para isso.
- **Monóxido:** a SES-SC/SAMU (2024) manda levar ao ar livre; o autor decide se o "(requisito desta cartilha)" da frase única pode citar fonte estadual.

**Não corrigido de propósito**
- S1, passo 24: "logo abaixo da linha dos mamilos" para a RCP do bebê vem da SBP sobre engasgo; a ERC diz "metade de baixo do osso do peito". As duas apontam o mesmo lugar.

---

## 7. Remissões e verificação mecânica (2026-12-02)

**Remissões para a Parte de Água**, conferidas contra os títulos dos arquivos atuais:

| Remissão | Existe? |
|---|---|
| A1, seções 5.2, 7, 9.5, 9.6, 9.8, 10.1 | sim |
| A2 (seção 9; Parte 3 "Desinfetar") | sim |
| A3, seção 9, Parte 11 "Barrar o mosquito da dengue", passos 57 a 62; Fig. A3.9 | sim |
| A5, seção 9, Parte 1 (mãos), Parte 4 (diarreia; quadro no **passo 18**), Parte 5 (soro) | sim |

**Remissões internas:** S1 → S2 (Partes 0 e 5), S3 (Parte 5), S4 (Parte 5); S2 → S1 (Partes 3 e 5); S3 → S1 (seção 9, Parte 3); S4 → S1 (Parte 5), S2 (seção 3.3). Todas existem.

**Coerência com a Parte de Água**
- Queimadura: 20 min em toda a cartilha (A1 9.8, S2 passo 12, E1 9.2).
- Soro: S3 e S4 seguem a ordem segura do A5, Parte 5; a nota do S4 registra que o guia profissional aceita o soro caseiro.
- Leptospirose: os sinais batem com o A1 9.6; o S4 é mais urgente ("imediatamente"). Ver decisão 20.
- **Corrigido no fechamento:** a seção 6.1 do S2 aceitava "torneira de rede" para lavar ferida sem ressalva. O A1, 9.6, diz que em enchente a água da torneira também precisa ser tratada. O S2 ganhou essa frase.

**Verificação mecânica:** `grep -n -i "manual\|fasc[ií]culo\|dose\|mg\b" S?-*.md`
- **"manual":** só no título de fonte *Manual de Primeiros Socorros para Leigos* (SAMU-SP), nas seções 16 do S1 e do S2. É nome de obra; fica. A cartilha nunca é chamada de manual.
- **"fascículo", "mg":** nenhuma ocorrência.
- **"dose":** só em frases que **negam** dose de remédio ("não dá dose", "nenhuma dose") e na contagem de doses de **vacina** do tétano e da raiva (S2, Partes 6 e 7), que é situação vacinal e não posologia. Nenhuma dose de medicamento.

**Corrigido no fechamento**
- **S1, seção 3.2:** saíram duas frases sem fonte no dossiê ("espreme o coração entre o osso do peito e a coluna"; "muitas paradas começam com o coração tremendo"). O DEA agora é explicado pela fonte que o passo 22 já cita.
- **S2, seção 6.1:** ressalva da torneira em enchente (acima).

---

## 8. Pronta para figuras e PDF?

- **Figuras: sim.** As 24 especificações estão fechadas e não dependem das decisões pendentes. As duas figuras ligadas a decisões (S1.6 sem torniquete improvisado; S3.2 sem imersão) foram especificadas no lado mais cauteloso. A S4.2 muda só se o autor escolher 6 sinais (decisão 16).
- **PDF de revisão (v0.1, uso interno): sim**, depois de o autor responder às decisões 1 a 18.
- **PDF para o público: não.** Falta a revisão de um profissional de saúde (decisão 18), a leitura da NT 35/2026 (raiva) e a reconfirmação do 0800 722 6001.

---

## DECISÕES DO AUTOR (2026-12-02)

Todas as 22 seguem a recomendação do editor (seção 5). As 6 de maior impacto foram perguntadas uma a uma; as outras 16 foram aceitas em bloco pelo autor.

- 1: torniquete 5 a 7 cm acima do ferimento; SAMU-SP em nota; vai para o revisor.
- 2: torniquete improvisado só como último recurso, com os dados de falha, sem desenho.
- 14: torniquete já colocado na picada: "não aperte mais, não solte, leve e avise" (OMS); vai para o revisor.
- 11: imersão em água fria mantida e restrita (cerca de 15 min, IFRC); figura sem imersão; vai para o revisor.
- 18: revisão por profissional de saúde OBRIGATÓRIA antes da v1.0 pública de toda a Parte S. Até lá, só PDF interno com aviso de rascunho.
- 19: diluição de hipoclorito para lama (MS: 400 mL a 2,5% em 20 L, 15 min) entra no A1, 9.6, na próxima rodada da Água, depois de reler a fonte. O S4 remete ao A1.
- Demais (3–10, 12, 13, 15–17, 20–22): conforme a recomendação. Itens 10 e 19–22 mexem em outras partes e ficam para a rodada respectiva.
Itens 19-22 da Saude aplicados no A1/A5 em 2026-12-02 (A1 5.999, A5 5.683).

- 18 (REVISTA pelo autor em 2026-12-02): a Saúde entra na versão pública v0.3 com aviso forte de que não foi revisada por profissional de saúde. A revisão continua desejável antes da v1.0.
