# O Novo Mundo — Parte de Energia (Energia e eletricidade): índice do gerador manual, v0.3

*Documento interno do editor-chefe. 2026-11-25. A v0.2 (`01-gerador-manual-v0.2.md`) fica intacta como histórico. Os três capítulos abaixo foram corrigidos após revisão e sobrescritos (a v0.3 ainda não foi publicada).*

Selo dos três capítulos: **Documentado**. Ninguém construiu nem testou; não há revisor técnico. O que não tem fonte lida virou requisito em linguagem simples ou foi para "Limitações".

## 1. Sumário

### Cap. E1 — Princípios e medição (`E1-principios-e-medicao-v0.3.md`)
Capítulo de fundamentos, padrão de 16 seções adaptado para 11.
1. Objetivo · 2. Para que serve medir · 3. Princípio de funcionamento (3.1 Faraday; 3.2 CA, CC, diodo, frequência; 3.3 Lenz; 3.4 os quatro botões, fem₀ = N·A·B·ω; 3.5 motor como gerador; 3.6 glossário) · 4. Segurança para toda esta parte (4.1 rede elétrica; 4.2 ímãs e crianças; 4.3 marca-passo; 4.4 dedos, olhos, peças girando; 4.5 quando parar) · 5. O multímetro (5.1 peças; 5.2 resistência; 5.3 CC; 5.4 CA e limites) · 6. Como medir um gerador (6.1 em vazio; 6.2 com carga; 6.3 potência; 6.4 rpm; 6.5 teste de Lenz) · 7. Quanto uma pessoa produz · 8. Ficha de registro · 9. Quando procurar ajuda (9.1 números; 9.2 primeiros socorros) · 10. Limitações · 11. Fontes.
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
- **193:** só fonte estadual (PR) e SAMU-SP; falta página federal.
- **0800 722 6001:** fonte do Ministério da Justiça; o texto não afirma horário nem cobertura.
- **RMS:** definido sem a relação matemática com o pico, que não foi lida em fonte desta rodada.
- **CPSC 2022:** "estima 26 600" conferido só pelo dossiê; o site bloqueou o download na revisão.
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
