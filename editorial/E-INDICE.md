# O Novo Mundo — Parte de Energia (Energia e eletricidade): índice do gerador manual, v0.3

*Documento interno do editor-chefe. 2026-11-25. A v0.2 (`01-gerador-manual-v0.2.md`) fica intacta como histórico. Os três capítulos abaixo foram corrigidos após revisão e sobrescritos (a v0.3 ainda não foi publicada).*

Selo dos três capítulos: **Documentado**. Ninguém construiu nem testou; não há revisor técnico. O que não tem fonte lida virou requisito em linguagem simples ou foi para "Limitações".

## 1. Sumário

### Cap. E1 — Princípios e medição (`E1-principios-e-medicao-v0.3.md`)
Capítulo de fundamentos, padrão de 16 seções adaptado para 11.
1. Objetivo · 2. Para que serve medir · 3. Princípio de funcionamento (3.1 Faraday; 3.2 CA, CC, diodo, frequência; 3.3 Lenz; 3.4 os quatro botões (fatores da NEETS 5, sem fórmula); 3.5 motor como gerador; 3.6 glossário) · 4. Segurança para toda esta parte (4.1 rede elétrica; 4.2 ímãs e crianças; 4.3 marca-passo; 4.4 dedos, olhos, peças girando; 4.5 quando parar) · 5. O multímetro (5.1 peças; 5.2 resistência; 5.3 CC; 5.4 CA e limites) · 6. Como medir um gerador (6.1 em vazio; 6.2 com carga; 6.3 potência; 6.4 rpm; 6.5 teste de Lenz) · 7. Quanto uma pessoa produz · 8. Ficha de registro · 9. Quando procurar ajuda (9.1 números; 9.2 primeiros socorros) · 10. Limitações · 11. Fontes.
Sem figuras nesta versão.

### Cap. E2 — Gerador de bancada (`E2-gerador-de-bancada-v0.3.md`)
Caminho A, nova base: Cornell GK-12 *Turning on the Lights!* (Bowers & Dwyer, 2013/2015). Open University só como referência secundária (seção 14). Quatro discos de neodímio num eixo de clipe, dentro de uma bobina de AWG 32 em tubo de 50 mL; cata-vento soprado; LEDs vermelho e amarelo em antiparalelo.
16 seções do padrão. Passos 1–16 (furar o tubo, travas, bobina, medir a resistência, **cata-vento antes dos ímãs**, eixo, ímãs, cata-vento no eixo, LEDs, sopro). Figuras E2.1 a E2.5.

### Cap. E3 — Gerador com motor de passo (`E3-gerador-motor-de-passo-v0.3.md`)
Caminho B. Motor de passo reaproveitado (4 ou 6 fios, com "trancos"), bobinas achadas pelo multímetro, uma ponte de 1N4007 (ou ponte pronta Vishay W) por bobina, pontes separadas, LED com resistor calculado pela Broadcom. Base e manivela só como requisitos.
16 seções do padrão. Passos 1–20. Figuras E3.1 a E3.6.

### Arquivo de apoio
- `01-gerador-FIGURAS-v0.3.md` — especificação para o ilustrador (E2 e E3), tirada do corpo dos capítulos. Não vai para o leitor.

## 2. Contagem de palavras (`wc -w`, 2026-11-25)

| Capítulo | Arquivo inteiro | Texto do leitor até "Limitações" | Leitor + Fontes (sem Registro) |
|---|---|---|---|
| E1 | 8 439 | 5 907 | 6 690 |
| E2 | 7 184 | 5 333 | 5 730 |
| E3 | 8 285 | 5 838 | 6 534 |
| Figuras (apoio) | 924 | — | — |

Meta: 4 000 a 6 000 palavras de texto do leitor. Os três cabem nela até "Limitações"; E1 e E3 passam de 6 000 só com a lista de fontes (ver rejeições, seção 5).

## 3. Coerência entre os três capítulos (conferido nesta passada)

- **Remissões ao E1** só por número, todas existentes: E2 → 3.1, 3.3, 3.4, 3.6, 4, 4.1, 4.3, 5, 5.2, 5.3, 5.4, 9, 9.2; E3 → 3.1, 3.2, 3.3, 3.4, 3.6, 4, 4.1, 4.2, 4.3, 4.5, 5.2, 5.3, 6.2, 6.3, 6.4, 6.5, 7, 8, 9.
- **Figuras** numeradas por capítulo: Fig. E2.1–E2.5 e Fig. E3.1–E3.6 (a E3 usava "Fig. 1c.N").
- **Terminologia e chaves de citação unificadas:** [Cornell, 2015] (era também "Bowers & Dwyer/Cornell"); [OSHA, 1910.133]; [Ministério da Saúde, s.d.] para o SAMU; [Ministério da Saúde/BVS, 2004]; "CDI" no lugar de "cardiodesfibrilador" solto; "o gerador, o motor e o circuito nunca vão na tomada" (a ferramenta elétrica de furar fica fora dessa regra e segue E1 4.4 e E2 passo 1); "precisa de algo que limite a corrente, em geral um resistor em série" para o LED.
- **Queimadura alinhada com a Parte de Água (D5, decisão do autor, aplicada em 2026-12-02):** E1 9.2, passo 1, passou de ~10 para **~20 min** de água corrente fria, não gelada [OMS, Queimaduras, 2026]; MS/BVS 2004 e SAMU-SP 2022 (~10 min) ficaram em nota depois do passo 7; a OMS entrou nas Fontes do E1 com a mesma referência do A2. E2 e E3 não dão tempo (o E3 só remete ao E1 9).
- **Dados da Cornell iguais no E1 e no E2:** os dois exemplos de ímãs sem atribuir "2" e "4"; o botão N como expectativa do gabarito do professor.
- **Sem repetição desnecessária:** glossários do E2 e E3 remetem ao E1 3.6; primeiros socorros do E3 e do olho no E2 remetem ao E1 9; 15.1 do E3 remete ao E1 7; rpm e Lenz do E3 remetem ao E1 6.4 e 6.5; o procedimento completo de comprimento de fio ficou só no E2 passo 8.
- **Bibliografia de cada capítulo só com o que ele cita** (conferido por varredura das chaves). Saíram nesta passada: do E1, Vishay 1N4007; do E3, NIST SP 811, Tang/Oriental, BAG, Governo do Paraná e BVS 2004. Entraram: OpenStax 21.2 (E1), REUK *Examining* e Kingbright QBC/D (E3).

## 4. Cortado por falta de fonte (consolidado v0.2 → v0.3)

**Fundamentos (E1)**
- Legenda das quatro marcas e todo trecho "recomendação editorial", "cálculo nosso", "dedução nossa".
- "Caminho B é a opção principal / gera mais"; "energia não é de graça"; "Desconfie de quem prometer...".
- "Quatro diodos formam uma ponte" como frase genérica; geometria do rotor, fases e defasagem (as que têm fonte foram para o E3).
- Wentworth e Make no E1; "engrenagens" no botão ω.
- Atribuição "2 ímãs = 1,82 V; 4 ímãs = 3,48 V; quase dobrou"; "o fio foi o botão mais fraco na turma" como medição.
- Corrente reversa do 1N4007, peso do AWG 28 e do AWG 32, "a fonte mediu 5–15 Hz".
- Queda de tensão com carga atribuída à TI (substituída por OpenStax 21.2).
- "Por que a folga" (Broadcom ligada ao derating Vishay de 70 °C).
- "10 cm bastam para ímãs pequenos"; "estão entre os mais perigosos".
- "O ímã pode se estilhaçar" ao furar; proibição absoluta sem a fonte (virou aviso do fabricante + requisito).
- Frase sobre CAT II; nota do multímetro de ponteiro.
- Quadro "Crianças na bancada", espaçador entre ímãs, "momento de maior risco", "sem ímã com furo, faça o B", proibição de colar ímã, "prenda o cabelo" (E1), "manivela travou = curto", "> 30 V com 1N5819", "recolher com fita grossa", "levar um ímã igual".
- Condutas de dedo deformado, eletrólito de capacitor e fogo de bateria (e a limitação correspondente, já que baterias e capacitor saíram desta parte).
- "Pilha, bateria" como escopo do CIATox.
- Fator 1,6; capacitor de 63 V; exemplos 5 V/100 Ω e 15 V/100 Ω (no E1); 30 s × 3 repetições; 40 voltas/30 s; 150 rpm da Wentworth (no E1); exemplo 3 voltas/s = 180 rpm (furadeira, que o E2 não usa); "a maioria entre 40 e 68 W"; tabela de cargas (LED branco, rádio, eletrodomésticos; USB e carregador por decisão 4).

**Gerador de bancada (E2)**
- Toda a base antiga: prego 15 cm × 6 mm, discos de papelão, vão 2–3 cm, 1 500 voltas, 30 swg, "75 m de AWG 28"; ímã com furo escareado, parafuso 6 mm, calço; base de madeira, abraçadeiras, furadeira manual na morsa; lâmpada 6 V; enrolar no mandril; resistência esperada do AWG 28/29.
- Diâmetro do furo, diâmetro do tubo, folga ímã–tubo (viraram requisito "gira solto; não raspa; se raspar, pare").
- Ferramenta e broca para furar; como furar.
- Comprimento de esmalte a tirar e grão da lixa; sobra de 15 cm; emenda de fio.
- Colar ímãs; acoplar o eixo à furadeira e, com isso, contagem de rpm; bússola para os polos; "disco que encaixa já está certo".
- Molde e medidas do cata-vento (ficou a sequência das fotos, sem cotas).
- Idade mínima; "rosto fora do plano do giro"; teste de Lenz na manivela; P = V²/R e resistor de carga; leitura do gráfico da Cornell; "frequência = rotações por segundo"; dado do KidWind.
- Nesta passada: "≈ 1,9 vezes" e "quase dobrou"; "campo troca de sentido a cada meia volta" e o quadro (c) da Fig. E2.3; "sopro lento abaixo da faixa"; "só o vermelho = sopro fraco" como causa; "multímetro em CA [Science Buddies]"; "tire os LEDs"; "sempre no mesmo sentido" atribuído à Science Buddies para esta bobina.

**Gerador com motor de passo (E3)**
- Projeto de base, suporte e manivela (chapa em "L", fita perfurada, acoplador, epóxi, pegador, paquímetro, cotas da antiga Fig. 1.9).
- Capacitor inteiro (63 V, 2 ×, capacitância, estufamento); fator 1,6.
- Limite de 30 V e troca 1N5819 → 1N4007; "cada diodo recebe o pico ao contrário".
- Pontes em série/paralelo, "≈ 1,4 ×", defasagem de 90°.
- Motor de 5 e de 8 fios como gerador; teste do LED com 330 Ω; "sem ímã não gera"; "dispensa engrenagens", "tende a gerar mais".
- Exemplos de resistência REUK 117/234 Ω como valor típico, "< 100 Ω", "o centro dá a metade".
- Conferência da ponte com multímetro; barra de 12 bornes; dínamo de bicicleta; ferro de solda; tabela de tempo e nota de dificuldade; resistor de 330 Ω como compra; tabela "o que alimenta"; fuga do Schottky; condutas de eletrólito e bateria; idade mínima.
- Nesta passada: "o motor de passo move a cabeça da jato de tinta e o carro do scanner"; "motores de impressora e scanner podem ser de um tipo ou de outro"; "pilha nova" como fonte conhecida; "bordas de chapa" atribuído à OSHA; diagnósticos sem fonte da seção 12 ("curto entre + e −", "diodo invertido", "queda grande = diodo com defeito"); "parte da tensão fica nos diodos" com carga; "a tensão será menor" girando com os dedos; "Na dúvida, outra pessoa faz a montagem" (marca-passo).

**Decisão 4 (fora desta parte):** bateria de lítio, carregador USB, carregar celular ou pilha. Uma frase em cada capítulo remete ao capítulo de baterias.

## 5. Apontamentos dos revisores não aplicados ou aplicados em parte (com motivo)

1. **E3, tamanho "até cerca de 5 800 contando as Fontes":** aplicado em parte. O texto do leitor está em 5 838 palavras até "Limitações", dentro do teto de 6 000 da decisão 1; com as fontes, 6 534. Cortar mais exigiria tirar aviso de segurança, dado de componente ou passo com fonte. Saíram a especificação do ilustrador (para arquivo à parte), a tabela de primeiros socorros (remissão ao E1), 15.1, 11.4 e 11.5.
2. **E1, cortar 400 a 700 palavras:** aplicado em parte. Até "Limitações" o texto ficou em 5 907 palavras, porque as correções de segurança pedidas acrescentaram texto: quadro da conferência de potência, ímã único, queimadura, marca-passo e Lenz. Os cortes sugeridos foram feitos (CAT II, "Por que a folga", dupla conta da Broadcom, duplicação 3.3/6.5, rad/s, detalhes de componente) e mais alguns. A lista de fontes leva o total a 6 690.
3. **E1 9.2, linha "pilha ou bateria engolida: atendimento imediato [SBP]":** não acrescentada. Usei a segunda saída que a própria revisão oferece: como baterias estão fora desta parte, não mencioná-las. Só saiu "pilha, bateria" da linha do CIATox.
4. **E1 9.2, queimadura, item (c) "nos demais casos, procure atendimento":** ajustado à fonte. O SAMU-SP diz "senão aguarde o SAMU-192", então o texto manda ligar 192 quando a vermelhidão atinge mãos, pés, rosto, peito, região genital ou pescoço.
5. **E1 4.4, cortar "quebrar um dedo":** não cortado, porque a condição da revisão foi cumprida. A página da Dura foi relida (cópia baixada em 25 nov. 2026) e traz "could break a finger". A fonte passou a "verificada, fabricante".
6. **E2 11.4, escolha da escala:** das duas saídas da revisão, fiquei com indicar a escala CC, a que a Science Buddies usa, e não com "nenhuma escala". Assim o campo da ficha continua utilizável, e o texto diz que o número só serve como sinal.
7. **E3, motor de 6 fios:** fiquei com a saída (a), citar a REUK como divulgação, relida nesta passada, e não com a (b), cortar o motor de 6 fios. Se o autor não aceitar divulgação como base de procedimento, a troca é uma linha: "6 fios: separe-o".
8. **E3 12, "juntar linhas que repetem a seção 8":** aplicado em parte. A linha "resistor quente" ficou, porque é aviso de PARAR ligado ao passo 11.2. A seção 8 foi enxugada.

Nenhum apontamento crítico ou alto foi rejeitado.

## 6. Pendências não essenciais

- **Wentworth** (E3, bibliografia): ano e congresso do artigo [PENDENTE].
- **Kingbright WP7113ID:** data da revisão V.14A diverge entre os dossiês; a bibliografia traz só o ano.
- ~~**193:** só fonte estadual (PR) e SAMU-SP; falta página federal.~~ **Feito 2026-12-06:** Ato Anatel 43.151/2004 (reprodução; DOU não conferido) no E1, 9.1 e 10.
- **0800 722 6001:** fonte do Ministério da Justiça; o texto não afirma horário nem cobertura.
- **RMS:** definido sem a relação matemática com o pico, que não foi lida em fonte desta rodada.
- ~~**CPSC 2022:** "estima 26 600" conferido só pelo dossiê; o site bloqueou o download na revisão.~~ **Feito 2026-12-06:** comunicado 22-219 lido; E1 seção 4 agora diz "7 mortes, duas fora dos EUA".
- **Cata-vento (E2 passo 9):** a sequência das fotos foi conferida pelo revisor do E2, não pelo editor; o ilustrador precisa de uma figura própria, sem medidas.
- **Faixa de frequência da escala CA** de multímetros baratos (E1, Limitações).
- **Equivalência brasileira dos óculos** (CA/NR-6) não lida.
- **Peças no Brasil:** disco 12,7 × 3,2 mm magnetizado na espessura, fio AWG 32 e o cano de PVC equivalente a 1 in não foram conferidos em loja.

## 7. O que o manual declara que ainda não documenta (essencial, nas "Limitações", sem número inventado)

- Fixação do motor e da manivela (E3): só requisitos. Sem isso, o gerador "de manivela" pode ser montado e medido girando com os dedos.
- Furo do tubo (E2): ferramenta, broca e diâmetro. Na fonte, quem fura é o professor.
- Distância segura de marca-passo/CDI para os discos do E2 e para o motor do E3.
- Margem da conferência de potência, já que o multímetro pode ler abaixo do real. Quanto a leitura CC fica abaixo do pico na ponte sem capacitor.
- Potência elétrica real de qualquer dos dois geradores e quanto um motor de passo reaproveitado gera.
- Quais aparelhos têm motor de passo e onde ele fica. Motores de 5 e 8 fios. Junção das duas pontes. Capacitor. Conferência da ponte com multímetro.
- Riscos da fonte de alimentação, da lâmpada e do vidro do scanner e da tinta dos cartuchos.
- Idade mínima.

## Cap. E4 (v0.1, 2026-12-05)

### Sumário

`cartilha/E4-baterias-e-pilhas.md`. Selo **Documentado** (nada testado). 16 seções do padrão. Passos 1–40 em nove Partes: 1 conhecer (cinco tipos, rótulo); 2 guardar; 3 carregar com energia; 4 carregar quando falta luz (carregador portátil, placa solar pronta, carro só ao ar livre, gerador caseiro não); 5 sinais de perigo do lítio (sem fumaça × com fumaça); 6 pilha vazada; 7 bateria de botão e criança; 8 chumbo-ácido (carro, moto, nobreak); 9 descartar. Figuras E4.1 a E4.6 (`editorial/E-FIGURAS.md`). 23 chaves de fonte, todas na seção 16; [NFPA-LI] e [CBMRS-IT1] ficaram fora (não lidas).

### Contagem (`python3 ferramentas/contar_palavras.py`, 2026-12-05)

| Capítulo | Texto do leitor até "Limitações" | Teto |
|---|---|---|
| E4 | **5.959** (primeira gravação 7.235; 5.888 após o enxugamento; 5.903 após a revisão de coerência; 5.959 após a de fatos e segurança) | 6.000 |

Margem de 41 palavras: qualquer acréscimo ao texto do leitor exige corte equivalente. Remissões nos outros capítulos (ajuste do editor 2026-12-05): E1 5.333 → 5.328; E2 4.622 → 4.621; E3 5.201 → 5.205; R1 5.347 → 5.321; R2 5.174 → 5.171; R3 5.694 → 5.678. Nenhum passou de 6.000.

### Números-chave, com fonte e divergência

| Número | Onde | Fonte | Divergência / nota |
|---|---|---|---|
| Alcalina ≈ 1,5 V; recarregável ≈ 1,2 V | passo 1; 14 | [EN-ALK-HB]; [EN-NIMH-HB] | — |
| Alcalina perde ≈ 3% da carga por ano a 20 °C | seção 2 | [EN-ALK-HB] | — |
| Recarregável parada perde 20% a 50% em seis meses | seção 5 | [EN-NIMH-FAQ] | — |
| Guarda: alcalina −40 °C a 50 °C; recarregável 0 °C a 30 °C | passo 5, nota | [EN-ALK-HB]; [EN-NIMH-HB] | Energizer dá faixa mais larga para NiMH; ficou a mais estreita |
| Carga de lítio só entre 0 °C e 40 °C | passo 13 | [USFA-BAT] | Única faixa usada para carga |
| Bateria de botão: complicação grave se não retirada em até 2 h, mesmo sem sintoma | 3.5; passo 30 | [SBP-CE] | Mel na ida ao hospital (SBP, NCPC): só em nota, sem dose; "não dar nada" |
| Chumbo-ácido: 30% a 35% do produto é ácido sulfúrico; não expor a mais de 60 °C | 3.4; passo 32 | [INTELBRAS-FISPQ] | Ficha de bateria estacionária; falta uma automotiva brasileira |
| Hidrogênio acima de 3,8% no ar pode explodir | 3.4 | [MOURA-VRLA] | Só como fato; 1% e 3,8% como regra foram cortados |
| Chumbo-ácido dura 3 a 5 anos; recarregável 2 a 5 anos | 13 | [SINIR-LR]; [EN-NIMH-HB] | — |
| Carro: só ao ar livre | passo 20 | [CDC-CO] + requisito | CDC aceita garagem separada com porta aberta; cartilha não (nota) |
| Carregar só com alguém acordado, todo lítio | passo 12 | [CPSC-MICRO; LFB-CARGA; CBMPR-CARREG] + requisito | LFB: "nunca" para patinete/bicicleta, "melhor não" para celular (nota) |
| Ácido engolido: nada pela boca | passo 36 | [INTELBRAS-FISPQ] + requisito | FISPQ proíbe só para quem está desmaiado |
| Lavar a pele | passo 27 | [EN-ALK-SDS]; Cap. S2 | Energizer 15 min × S2 30 min: remissão ao S2, sem número no E4 |
| Descarte da recarregável | passo 40, nota | [EN-NIMH-HB] | Fabricante manda descarregar antes; cartilha não (risco de curto) |
| Polo corroído | 8.2 | [MOURA-VRLA] | Moura ensina palha de aço; cartilha não ensina |
| Base legal | 8.1; Parte 9 | CONAMA 401, arts. 4º, 9º, 10, 14, 19, 22; PNRS, arts. 33 e 47 | Vigência da CONAMA 401 não conferida na base do CONAMA |

### Cortes (sem fonte ou por regra da cartilha)

Tensão da célula de lítio e da bateria de carro; Wh do rótulo; 70 °C e 130 °C da Anatel (ensaio, não uso); 1% e 3,8% de hidrogênio como regra; 6 e 3 meses de guarda do nobreak; −6 °C de congelamento; 0800 da Green Eletron e telefones dos EUA; dose de mel e sucralfato; neutralizar ácido (vinagre, limão); "ácido na água"; respiração artificial da FISPQ; palha de aço nos polos; "descarregar antes de descartar"; resistor de 10 Ω para medir pilha; NR-10; números do CBMERJ. Partida auxiliar ("chupeta"), inversor em bateria de carro, apagar fogo de lítio (extintor ou água) e células 18650: só em 8.1 ou 15.1, como proibição ou limite.

### Conferências do editor de fechamento

- Busca por "manual", "fascículo", "18650", "extintor", "mel" e "chupeta" no E4: "manual" só em título de obra de terceiros (seção 16); "18650" só em 8.1 e 15.1 (proibição); "extintor" só na nota do passo 24 e na legenda da Fig. E4.4 (não usar); "mel" só no Registro editorial (no texto, nota sem dose nem nome); "chupeta" só em 15.1 (limite). Nenhum "fascículo".
- Remissões "capítulo de baterias, previsto" trocadas por "Cap. E4" com Parte ou passo em E1, E2, E3, R1, R2 e R3 (decisão 5 do redator, executada). O R4 não tem remissão no texto do leitor (só no Registro, histórica): nada a mudar. Os Registros antigos de cada capítulo ficaram como histórico.
- `PLANO-PARTES.md`: E4 marcado "v0.1 em produção desde 2026-12-05".

### DECISÕES PENDENTES DO AUTOR

Resolvidas antes: decisão 3 do redator (frase única do monóxido, sem "Desligue o motor."), já decidida no R1; decisão 5 (remissões), executada nesta passada.

1. **[MAIOR IMPACTO] Bateria de carro vazando (passo 35):** caixa sem tampa é requisito desta cartilha entre a FISPQ (saco com areia seca) e a Moura (recipiente fechado proibido). Recomendação: manter e buscar ficha brasileira de bateria automotiva antes de publicar.
2. **[MAIOR IMPACTO] Carregar só com alguém acordado, também o celular (passo 12):** mais rígido que os bombeiros de Londres. Recomendação: manter (regra simples e mais cautelosa).
3. **[MAIOR IMPACTO] R1, passo 27:** levar o "ninguém fica dentro do carro parado e ligado" do E4, passo 20. Recomendação: sim; o R1 está em 5.321 palavras.
4. **[MAIOR IMPACTO] Publicar com as lacunas da 15.2?** Vigência da CONAMA 401, SDS da Energizer no site do fabricante, Portaria Inmetro 145/2022, bombeiro brasileiro sobre lítio, regra da Anatel para carregador portátil. Recomendação: conferir ao menos a vigência da CONAMA 401 (base de seis passos) antes do PDF; o resto pode ficar declarado na 15.2.
5. **Fita isolante nos polos no descarte (passo 38):** sem fonte direta. Recomendação: manter como requisito desta cartilha (já declarado na 15.2).
6. **Passo 6:** na fonte, a fita no polo positivo da recarregável é alternativa a tirar a pilha do aparelho, não regra geral de guarda. Recomendação: reescrever a frase nesse sentido, sem acrescentar palavras.
7. **Green Eletron** citada só pelo nome, sem site nem telefone (passo 37). Recomendação: manter assim.
8. **Tabela indentada no passo 1:** renderiza no `gerar_pdf.py`, segundo o redator. Recomendação: conferir o visual no PDF de prova.

### Pronto para figuras e PDF?

**Figuras: sim** (especificação na `E-FIGURAS.md`; não depende das decisões, salvo a 6, que só muda o rótulo da Fig. E4.2). **PDF de prova: sim. PDF para publicar: depois das decisões 1 a 4.**

### DECISÕES DO AUTOR (2026-12-05)

Aplicadas em `cartilha/E4-baterias-e-pilhas.md` e `cartilha/R1-plano-de-comunicacao.md` (detalhe em "Decisões do autor 2026-12-05" no Registro editorial de cada um).

1. **Passo 35:** caixa plástica **sem tampa**, **ao ar livre**, longe de chama e faísca (requisito desta cartilha), com nota da divergência Intelbras (saco com areia seca) × Moura (proíbe guardar em recipiente fechado). Busca única por FISPQ/FDS brasileira de bateria automotiva (Moura, Heliar, Pioneiro): **nada encontrado**; lacuna da 15.2 mantida, com a data.
2. **Carregar lítio só com alguém acordado** (passo 12): mantido.
3. **R1, passo 27:** alinhado ao E4, passo 20 ("ninguém fica dentro dele parado e ligado, nem para esperar nem para dormir", com o motivo do CDC); a mesma regra, curta, nas seções 8 e 11 do R1. Chave [CDC-CO] já estava na seção 16 do R1 (mesmo endereço); o título na seção 16 do E4 foi corrigido para o da página.
4. **CONAMA 401/2008: vigente.** Base de atos normativos do CONAMA, consulta de 2026-12-05: "Revoga a Resolução nº 257, de 1999. Alterada pela Resolução nº 424, de 2010."; a 424 só revoga o parágrafo único do art. 16 (não citado). Nenhum ato posterior sobre pilhas e baterias. Citações e passos sem mudança; 15.2 e seção 16 dizem a data. **Decreto nº 10.936/2022** lido: não fala em pilhas; art. 4º (dever do consumidor de disponibilizar para devolução) entrou como [DEC-10936] no passo 37; art. 90 (advertência e multa de R$ 50 a R$ 500 ao consumidor reincidente) não entrou no texto.
5. **Fita isolante nos polos no descarte** (passo 38): requisito desta cartilha, sem mudança.
6. **Passo 6 reescrito:** fita no polo positivo só para a recarregável que fica no aparelho parado, em vez de sair dele (passo 7). Tabela da seção 6 e descrição da **Fig. E4.2** na seção 10 ajustadas: **o desenho muda** (aparelho parado com recarregável e fita no polo positivo, no lugar de "pilha com fita no polo"); `E-FIGURAS.md` **não** foi editada.
7. **Green Eletron:** só o nome.
8. **Tabela do passo 1:** sem mudança; conferir no PDF de prova.

**Contagem (`contar_palavras.py`):** E4 5.959 → **5.979**; R1 5.321 → **5.316**. Ambos ≤ 6.000. Cortes por repetição: E4 seção 5 (remissão ao R2 já na seção 11), passo 7, passo 20 (vazamento no escapamento já no aviso), passo 35 (título e frase fundidos); R1 seção 3.4 (frase repetida), "Quando PARAR" (remissões), passo 27 (título e frase fundidos).

**PDF para publicar:** decisões 1 a 4 resolvidas. Lacunas que seguem declaradas na 15.2: FISPQ automotiva brasileira, SDS da Energizer no site do fabricante, Portaria Inmetro 145/2022, bombeiro brasileiro sobre lítio, regra da Anatel para carregador portátil.

**Rodada de pendências 2026-12-06 (E4; detalhe no Registro do E4):**
- ~~Portaria Inmetro 145/2022~~ **feito**: lida em reprodução LegisWeb; vigente desde 2/5/2022; bateria de nobreak fora do escopo (passo 2, 15.2, [INMETRO-145]).
- Bombeiros brasileiros sobre lítio: **parcial**: CBMDF (tomada do carro energizada com o carro desligado; passo 20, [CBMDF-CARRO]); CBMRS IT 001/2025 é para carregador de carro elétrico em prédio (não entrou). Nenhum CBM ensina apagar fogo de lítio: segue pendente.
- FISPQ brasileira de bateria automotiva: **segue pendente** (3ª busca sem resultado; pedir ao SAC do fabricante).
- CONAMA 401/2008: confirmada vigente (2026-12-05), sem mudança.
- Contagens: E1 **5.366**; E4 **5.994**.

## Troca da OpenStax (2026-12-07)

E1, E2 e E3 deixaram de citar a *College Physics 2e* (CC BY-NC-SA, veto a uso em IA). No lugar: NEETS, Marinha dos EUA, 1998, módulos 1, 2 e 5 (domínio público). Faraday e Lenz só com o GREF/USP. A fórmula fem₀ = N·A·B·ω e a regra "dobrar o botão dobra a tensão" saíram, porque a nova fonte não as traz. Detalhes no Registro editorial de cada capítulo.
