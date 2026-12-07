# Gerador de bancada

**Parte: Energia e eletricidade · Capítulo E2**
Selo: **Documentado** · Versão: **v0.3** · Data: **2026-11-25**

> **Selo "Documentado".** O que este capítulo manda comprar, medir ou fazer vem de fontes publicadas, citadas entre colchetes junto dos números e listadas na seção 16. **Ninguém da equipe construiu nem testou este gerador.** Quando a fonte não dá um dado, não inventamos: dizemos o que a peça precisa cumprir e registramos a falta na seção 15. Contas simples aparecem por extenso, para você conferir.
>
> **Leia antes o Cap. E1**: indução, multímetro e regras gerais de segurança estão lá.

---

## 1. Título e objetivo

**Gerador de bancada: quatro ímãs girando dentro de uma bobina acendem dois LEDs.**

Você vai montar um gerador de mesa seguindo um roteiro de aula da Universidade Cornell (EUA), escrito para o ensino médio [Cornell, 2015]:

- uma **bobina** (fio enrolado muitas vezes) em volta de um tubo de plástico;
- um **eixo** feito de clipe de papel endireitado, atravessando o tubo;
- **quatro ímãs de neodímio** em disco, presos no eixo, girando **dentro** da bobina;
- um **cata-vento** de plástico na ponta do eixo, girado com sopro;
- **dois LEDs**, um vermelho e um amarelo, ligados nas pontas da bobina.

Você vai medir quanto fio enrolou com o multímetro e observar, pelos LEDs, o efeito de girar mais rápido e de pôr mais ímãs.

**Este gerador é para aprender.** Dá poucos volts, só enquanto gira. Não carrega celular nem pilha. **O gerador não vai na tomada**; se você usar ferramenta elétrica para furar o tubo, siga as regras do passo 1 (ver Cap. E1, seção 4.1).

---

## 2. Aplicação prática

- **Ver que movimento vira eletricidade.** A Cornell usa esta montagem para mostrar que o gerador caseiro funciona como o das usinas [Cornell, 2015].
- **Testar os "quatro botões" do gerador** (ver Cap. E1, seção 3.4). A fonte publica medições de três deles (seção 3.3).
- **Praticar o multímetro**: medir resistência e, com ela, saber quantos metros de fio você enrolou.

Não serve para alimentar aparelho nem carregar bateria, celular ou pilha. Não ligue o gerador em bateria: Cap. E4, seção 8.1.

---

## 3. Princípio de funcionamento

### 3.1 O que acontece dentro do tubo

Quando o campo magnético que atravessa uma bobina **muda**, aparece tensão nas pontas do fio: é a **indução eletromagnética** (ver Cap. E1, seção 3.1). Aqui, o ímã gira **dentro** da bobina. Como o sentido do campo muda o tempo todo, nasce uma **corrente alternada** [Cornell, 2015]: corrente que vai e volta, trocando de sentido muitas vezes por segundo.

**Os polos.** Os discos da fonte têm os **polos nas faces planas**: uma face redonda é o norte, a outra é o sul. Isso se chama **magnetizado na espessura** [Magnet4Less, ficha ND031]. Na montagem da fonte, as faces planas ficam encostadas no eixo, um disco de cada lado do arame [Cornell, 2015, fotos].

Disco magnetizado de outro jeito não corresponde à montagem da fonte, e este capítulo não sabe dizer o que acontece com ele. Por isso a lista de materiais exige **disco magnetizado na espessura**.

### 3.2 O sopro paga a eletricidade

A Cornell explica a troca de sinal pela **Lei de Lenz**: a corrente que nasce na bobina cria um campo que se opõe à mudança que a criou [Cornell, 2015]. A energia que acende o LED sai do seu sopro (ver Cap. E1, seção 3.3).

### 3.3 Os quatro botões, medidos pela fonte

O Cap. E1 descreve quatro botões do gerador: espiras (N), área (A), ímã (B) e giro (ω). A Cornell mediu três deles neste gerador [Cornell, 2015]:

| Botão | O que a fonte mudou | O que ela mediu |
|---|---|---|
| **B — ímã** | Número de ímãs | Dois exemplos: 1,02 V RMS (1,82 V de pico) e 1,95 V RMS (3,48 V de pico); a fonte conclui que mais ímãs deram mais tensão |
| **ω — giro** | Sopro lento, médio, rápido | 0,97 V, 1,55 V e 2,14 V RMS |
| **N — fio** | Bobinas com mais ou menos fio | Mais fio, mais tensão; exemplo: 1,51 V RMS (2,25 V de pico), com os dois LEDs acesos |

- **V de pico**: o maior valor que a tensão alcança a cada ida e volta.
- **V RMS** (valor eficaz): um valor que resume a tensão que vai e volta; é o que a escala CA do multímetro tenta mostrar (ver Cap. E1, seção 5.4).

No gabarito do professor, a Cornell espera que o fio seja o botão de efeito **mais fraco**. Os motivos que ela dá: a velocidade do sopro muda muito de um grupo para outro, cada bobina é enrolada de um jeito e os ímãs ficam em posições diferentes no tubo [Cornell, 2015].

A tensão deste gerador vai e volta **5 a 15 vezes por segundo** (5 a 15 hertz, Hz) [Cornell, 2015]. Por isso **o multímetro comum não a lê bem** (seção 11.4).

### 3.4 Palavras deste capítulo

As palavras básicas (tensão, resistência, LED, anodo, catodo, bitola AWG) estão no Cap. E1, seção 3.6. Aqui entram:

| Palavra | O que quer dizer aqui |
|---|---|
| **Fio esmaltado** | Fio de cobre coberto por verniz isolante (o "esmalte"), que não conduz eletricidade [Cornell, 2015] e precisa sair das pontas. |
| **Neodímio** | Tipo de ímã muito forte. |
| **Antiparalelo** | Dois LEDs lado a lado, virados ao contrário um do outro. |

---

## 4. Nível de dificuldade

Nenhuma fonte classifica a dificuldade. A Cornell escreveu o roteiro para aulas de física do ensino médio, com alunos **em dupla**: um segundo par de mãos ajuda a segurar peças ao pôr os ímãs e ao girar [Cornell, 2015]. Não há solda. As partes delicadas são enrolar fio muito fino e encaixar ímãs fortes sem prender o dedo. A fonte de apoio recomenda **supervisão de adulto** com ímãs de neodímio [Science Buddies, 2023].

---

## 5. Tempo estimado

A Cornell prevê **120 minutos** para a atividade inteira, com os experimentos [Cornell, 2015]. Enrolar a bobina leva cerca de **8 minutos** de trabalho rápido, em que é comum enrolar de 100 a 200 pés de fio (cerca de 30 a 61 m) [Cornell, 2015]. O furo no tubo e o corte das peças são feitos antes, sem tempo informado. Sozinho e pela primeira vez, conte com mais.

---

## 6. Materiais

Quantidades por gerador da lista da Cornell [Cornell, 2015], salvo outra fonte indicada. Conversões: 1 in = 25,4 mm; 1 ft = 0,3048 m.

| Qtd. | Item | Especificação | Observação |
|---|---|---|---|
| 4 | **Ímã de neodímio em disco** | 1/2 × 1/8 in: cerca de **12,7 mm de diâmetro × 3,2 mm de espessura** [Cornell, 2015]. **Magnetizado na espessura (polos nas faces planas)**, grau N42 [Magnet4Less, ficha ND031]. | A fonte cita a peça ND031 da Magnet4Less. Em outra marca, confira na ficha: **magnetizado na espessura (axial)**. |
| 1 carretel | **Fio de cobre esmaltado AWG 32** | 0,203 mm de cobre [NBS, 1966]. **Pelo menos 150 pés (45,7 m)** para acender os LEDs; a lista reserva cerca de **200 pés (61 m)** [Cornell, 2015]. | Contas: 150 × 0,3048 = 45,7; 200 × 0,3048 = 61,0. Peso: 0,288 kg de cobre por km [NBS, 1966], então 45,7 m ≈ 13 g e 61 m ≈ 18 g, sem o esmalte. |
| 1 | **Tubo plástico de centrífuga de 50 mL** | Com marcas de volume; o furo vai na marca de **40 mL** [Cornell, 2015] | A fonte aceita frasco de remédio ou tubo de PVC de cerca de 1 in (25,4 mm) de diâmetro interno, mas só descreve a montagem com o tubo. |
| 1 | **Clipe de papel grande** ("jumbo") | — [Cornell, 2015] | Vira o eixo. |
| 1 | **Mais um clipe** | — | Dele saem os dois pedacinhos: a fonte os corta de clipes endireitados [Cornell, 2015]. |
| 2 | **Pedacinhos de clipe** | Cerca de **3/4 in (19 mm)** cada [Cornell, 2015] | Mantêm os furos livres ao enrolar; depois seguram os ímãs no eixo. |
| 1 + 1 | **LED de 5 mm vermelho e LED de 5 mm amarelo** | Tamanho "T-1 3/4" [Cornell, 2015] | Ligados sem resistor (passo 15). |
| 1/4 de folha | **Transparência** (plástico fino e firme) | A fonte faz 4 cata-ventos por folha [Cornell, 2015] | Sem medidas na fonte (seção 15). |
| 1 pedaço | **Massa adesiva** (de prender cartaz) | — [Cornell, 2015] | |
| 1 rolo | **Fita crepe** | — [Cornell, 2015] | |
| 1 pedaço | **Lixa média ou grossa** | Cerca de 1 × 1 in (2,5 × 2,5 cm) [Cornell, 2015] | Tira o esmalte. |
| 1 | **Canudo** | — [Cornell, 2015] | Para soprar. |

---

## 7. Ferramentas e alternativas

| Ferramenta | Para quê | Observação |
|---|---|---|
| **Óculos de segurança com proteção lateral** | Proteger os olhos de lasca de ímã e de ponta de arame | Ímãs que se chocam podem se estilhaçar [BAG, 2025]; o fabricante recomenda proteção ocular [Dura Magnetics, s.d.]. Contra partículas lançadas, a proteção precisa ser lateral; óculos de grau só servem com protetor por cima [OSHA, 1910.133]. |
| **Pinça de plástico** (não magnética) | Guiar os ímãs e segurar o eixo | [Cornell, 2015]. Na falta, a fonte aceita um clipe no lugar dos dedos. |
| **Multímetro digital** | Medir a resistência da bobina | Uso dado pela fonte [Cornell, 2015]. Como usar: ver Cap. E1, seção 5. |
| **Alicate de bico** | Dobrar a ponta do clipe | [Cornell, 2015] |
| **Alicate de corte** | Cortar os pedacinhos de clipe | A fonte manda cortar, sem dizer com quê. |
| **Ferramenta de furar** | Furar o tubo de lado a lado | Na fonte, o furo é feito antes, por um adulto (o professor). Ela não diz qual ferramenta nem qual broca, e esta cartilha não ensina a furar (seção 15). |
| **Morsa ou grampo** | Prender o tubo ao furar | Com ferramenta elétrica, prenda a peça para ter as duas mãos livres [OSHA, 2002]. |
| **Percevejo e tesoura** | Furar e recortar o cata-vento | [Cornell, 2015]. Use antes de os ímãs irem à bancada (passo 9). |

**Por que não girar com furadeira.** A Cornell aceita furadeira manual ou elétrica para girar o eixo em velocidade constante; o gráfico dela usa **furadeira manual a 3 voltas por segundo** [Cornell, 2015]. Mas ela não mostra como prender o clipe na furadeira, e os ímãs ficam presos **só pela atração** (passo 11). A fonte de apoio avisa que **ímã que se solta em giro rápido é perigoso** [Science Buddies, 2023]. **Este capítulo ensina girar só soprando. Não gire este gerador com furadeira elétrica.**

---

## 8. Segurança

Resumo. **Cada aviso se repete no passo em que o perigo aparece** (seção 9). Regras gerais: ver Cap. E1, seção 4.

### 8.1 Ímãs de neodímio

- **Ímã engolido pode matar.** Dois ou mais ímãs, ou um ímã e uma peça de metal, engolidos se atraem através da parede do intestino e podem furá-lo; a Sociedade Brasileira de Pediatria trata o caso como **urgência** [SBP, 2022; BAG, 2025]. Estes discos são pequenos o bastante para serem engolidos.
  - Guarde fora do alcance de crianças pequenas e avise as maiores e os adolescentes [BAG, 2025]. Longe também de animais [Science Buddies, 2023].
  - **Conte os ímãs** antes e depois de cada sessão: são quatro.
  - **Suspeita de ingestão: atendimento médico imediato, sem esperar sintomas** [SBP, 2022; BAG, 2025]. SAMU: **192**, grátis, 24 horas [Ministério da Saúde, s.d.].
- **Dedos presos.** Use **sempre a pinça ou um clipe** ao pôr os ímãs [Cornell, 2015]. Ímãs fortes prendem a pele e, conforme o tamanho, podem quebrar um dedo [Dura Magnetics, s.d.].
- **Lascas.** Se dois ímãs batem um no outro, podem lascar ou beliscar a pele que estiver entre eles [Science Buddies, 2023]; a pancada pode estilhaçá-los [BAG, 2025]. **Óculos** sempre que manusear os ímãs.
- **Separar ímãs:** deslize um de cada vez para o lado, nunca puxe de frente [Cornell, 2015; Science Buddies, 2023].
- **Não mexa no ímã com ferramenta:** o fabricante avisa que furar ou esmerilhar o ímã solta pó altamente inflamável [Dura Magnetics, s.d.]. Esta cartilha não ensina a furar, lixar nem cortar ímã.
- **Marca-passo e CDI:** ímãs a **pelo menos 10 cm** do aparelho [BAG, 2025]. Quem usa um desses aparelhos não manuseia os ímãs nem sopra este gerador sem antes falar com o cardiologista; a distância para estes discos não está documentada (ver Cap. E1, seção 4.3). Cartões de crédito também longe [Science Buddies, 2023].

### 8.2 Outras peças

- **Esmalte do fio:** tire com **lixa** [Cornell, 2015]. **Não queime**: queimar ou soldar fio esmaltado solta fumaça e pó perigosos, e o esmalte de poliuretano aquecido pode liberar isocianato, que pode causar asma [Roadrunner, 2010].
- **Furar o tubo:** na fonte, quem fura é o professor, antes da aula [Cornell, 2015]. Esta cartilha não ensina a furar. Com ferramenta elétrica: prenda o tubo em morsa ou grampo, tire da tomada antes de trocar a broca e mantenha outras pessoas afastadas [OSHA, 2002]. **Fure com o tubo vazio, sem ímãs por perto.**
- **Partes que giram:** roupa folgada, pulseiras e colares podem ser puxados [OSHA, 2002].

### 8.3 Quando PARAR

- Um ímã **trincou ou lascou**: não use mais; guarde os pedaços com os ímãs, fora do alcance de crianças [BAG, 2025].
- Os ímãs **escorregaram** no eixo ou **rasparam** no tubo.
- O eixo **saiu do lugar** ou travou.
- Alguém **pode ter engolido** um ímã: atendimento **agora**.

### 8.4 Quando PROCURAR AJUDA

| Situação | O que fazer |
|---|---|
| **Ímã engolido** (ou suspeita) | Atendimento **imediato** [SBP, 2022; BAG, 2025]. SAMU **192** [Ministério da Saúde, s.d.]. |
| **Cisco, lasca ou arame no olho** | Siga o Cap. E1, seção 9.2 [UFV, 2022; SAMU-SP, 2022]. Em resumo: piscar; se não sair, água corrente; se ficar, cobrir e ir ao atendimento. **Objeto cravado: nunca tire.** |
| **Dedo ficou preso e machucou** | Procure atendimento: ímãs fortes podem quebrar dedos [Dura Magnetics, s.d.]. |
| **Nunca usou furadeira** | Peça a quem já usa para fazer o furo do passo 1. |

Outros casos e telefones: ver Cap. E1, seção 9.

---

## 9. Construção passo a passo

Sequência da Cornell [Cornell, 2015], com os avisos no passo perigoso. A única mudança de ordem é fazer o cata-vento (passo 9) antes de os ímãs irem à bancada, para o percevejo de aço não ficar perto deles. Veja a Fig. E2.1.

### Parte 1 — Preparar o tubo

> **⚠ Antes do passo 1.** Ímãs guardados, longe da bancada, até o passo 11. **Na fonte, o furo é feito antes, por um adulto (o professor)** [Cornell, 2015], e esta cartilha não ensina a furar: se você nunca usou furadeira, peça a quem já usa. Com ferramenta elétrica: **óculos**, tubo preso em morsa ou grampo, pessoas afastadas, tirar da tomada para trocar a broca [OSHA, 2002].

1. **Fure o tubo de lado a lado na marca de 40 mL**, um furo de frente para o outro: é a passagem do eixo [Cornell, 2015].
   - **Requisito** (a fonte não dá o diâmetro): o clipe endireitado passa pelos dois furos e **gira solto**, sem folga que o deixe sair do lugar.

> **⚠ Antes do passo 2. Óculos:** ponta de arame cortada pode saltar; contra partículas lançadas, a proteção deve ser lateral [OSHA, 1910.133].

2. **Prepare as travas:** endireite o clipe extra (não o do eixo) e corte dois pedacinhos de cerca de **19 mm** [Cornell, 2015].
3. **Feche os furos por dentro:** ponha massa adesiva dentro do tubo, cobrindo os furos, e enfie um pedacinho de clipe em cada furo até firmar na massa. Os pedacinhos ficam espetados para fora e impedem que o fio cubra os furos [Cornell, 2015].

### Parte 2 — Enrolar a bobina

4. **Prenda o começo do fio** com fita crepe no tubo, um pouco abaixo dos furos, deixando uma sobra solta [Cornell, 2015].
5. **Enrole o fio em volta do tubo, na altura dos furos**, como na foto da fonte, passando por fora dos pedacinhos de clipe, sem tirá-los do lugar [Cornell, 2015]. A Science Buddies, em outro gerador, manda manter o mesmo sentido de uma camada para outra [Science Buddies, 2023]. Meta: **pelo menos 45,7 m** de fio [Cornell, 2015], conferidos no passo 8. O AWG 32 é muito fino (0,203 mm [NBS, 1966]).
6. **Termine:** deixe outra sobra solta, corte o fio do carretel e passe fita crepe em volta da base da bobina [Cornell, 2015]. Veja a Fig. E2.2.
7. **Lixe o esmalte das duas pontas** até aparecer o cobre por igual; o esmalte que ficar impede o contato [Cornell, 2015]. **Não queime o esmalte** (seção 8.2).

### Parte 3 — Conferir a bobina

8. **Meça a resistência** com o multímetro na escala de ohms (Ω), uma ponta de prova em cada ponta lixada (ver Cap. E1, seção 5.2) [Cornell, 2015].
   - **"OL"** no visor: circuito aberto, fio partido ou esmalte na ponta [Fluke, 2020; Cornell, 2015]. Lixe de novo e meça.
   - Segure as pontas de prova pela parte isolada: dedos no metal mudam a leitura [Fluke, 2020].
   - **Comprimento do fio.** O AWG 32 tem **532 Ω por quilômetro** a 20 °C [NBS, 1966], ou 0,532 Ω por metro:

     > **metros de fio ≈ resistência medida (Ω) ÷ 0,532**

     Exemplo da fonte: bobina de **26,6 Ω** [Cornell, 2015]. Conta: 26,6 ÷ 0,532 = 50 m.
   - **Esta conta e a meta abaixo valem só para fio AWG 32 (0,203 mm)** [NBS, 1966]. Com outro fio, não use; anote a bitola na ficha.
   - **Meta: cerca de 24 Ω ou mais** (conta: 45,7 × 0,532 = 24,3). Com menos, a bobina tem menos fio do que a fonte pede para acender os LEDs [Cornell, 2015]. Este capítulo não documenta emenda de fio esmaltado: refaça a bobina com mais fio.
   - A Cornell faz a conta em pés, com 17 Ω por 100 pés [Cornell, 2015]; a NBS dá 16,2 Ω por 100 pés a 20 °C [NBS, 1966]. Usamos a NBS. Em sala quente a leitura sobe um pouco: a 25 °C, 542 Ω/km [NBS, 1966].
   - Anote resistência e metros na ficha (seção 11.5).

### Parte 4 — Cata-vento (ainda sem ímãs na bancada)

9. **Faça o cata-vento** num quadrado de transparência, seguindo a sequência das fotos da fonte [Cornell, 2015, fotos]:
   1. corte cada diagonal, do canto em direção ao centro, **sem chegar ao centro**;
   2. dobre um canto de cada ponta até o centro;
   3. prenda com fita;
   4. **fure o centro com o percevejo** e **guarde o percevejo** numa caixa, longe da bancada, antes do passo 11.
   - A fonte não dá medidas (seção 15).

### Parte 5 — Eixo e ímãs

10. **Passe o eixo:** endireite o clipe grande, mexa os pedacinhos para abrir espaço, tire a massa e os pedacinhos e passe o clipe pelos dois furos [Cornell, 2015]. Guarde os pedacinhos: voltam no passo 11.

> **⚠ Antes do passo 11 — ímãs na bancada.**
> - **Óculos no rosto** [BAG, 2025; Dura Magnetics, s.d.].
> - **Pinça ou clipe para guiar os ímãs, nunca os dedos** [Cornell, 2015]. Não deixe os ímãs se chocarem [Science Buddies, 2023].
> - Ímã atraído por peça de ferro pode pular e se estilhaçar [BAG, 2025]: tire ferramentas e peças de ferro soltas da bancada, inclusive o percevejo.
> - Crianças pequenas e animais fora da sala [BAG, 2025; Science Buddies, 2023]. Marca-passo ou CDI: ver seção 8.1. Cartões longe.
> - **Conte os ímãs: quatro.**

11. **Ponha os dois primeiros ímãs**, na ordem da fonte [Cornell, 2015] (Fig. E2.3):
    1. Deixe cair o **primeiro disco** dentro do tubo: ele gruda no eixo com uma **face plana encostada no arame**.
    2. Ponha os **dois pedacinhos de clipe** dentro do tubo, junto do eixo, para os ímãs não escorregarem.
    3. Segure o eixo **com a pinça** de modo que o próximo disco caia **do outro lado do arame**.
    4. Deixe cair o **segundo disco**: o primeiro o puxa através do arame, e ele fica com a face plana encostada no eixo, um disco de cada lado.
    5. **Pare com dois ímãs**: o primeiro teste (seção 11.3) é com dois.
    - **Requisito** (a fonte não dá a folga): os ímãs não encostam na parede e o eixo gira sem raspar. **Gire devagar com os dedos; se raspar, se um ímã sair do lugar ou se o eixo travar, pare** e reponha com a pinça.
    - Ímãs mais perto da parede dão um pouco mais de tensão [Cornell, 2015]. Isso não autoriza deixá-los raspando.
12. **Os outros dois ímãs** entram depois do teste com dois (seção 11.3), do mesmo jeito, ficando dois discos de cada lado do arame [Cornell, 2015]. Mesmo quadro de cuidados do passo 11.

### Parte 6 — Cata-vento no eixo e LEDs

> **⚠ Antes do passo 13.** Óculos. O alicate é de aço e os ímãs o puxam: segure-o firme, longe do tubo, e use-o só na ponta do eixo, do lado de fora [BAG, 2025]. Segure o tubo, não os ímãs.

13. **Ponha o cata-vento na ponta do eixo:** passe a ponta do clipe pelo furo do centro, dobre a pontinha com o alicate de bico e prenda com fita [Cornell, 2015] (Fig. E2.4).
14. **Prepare os LEDs:** torça juntos o vermelho e o amarelo, **virados ao contrário**: de cada lado, a perna **longa** de um com a perna **curta** do outro [Cornell, 2015].
    - A perna **mais curta** é o **catodo** (−); a mais longa, o **anodo** (+) [Kingbright, 2026, desenho da ficha WP7113ID]. Pernas já cortadas não servem para identificar.
    - Cada LED só acende com a corrente num sentido (ver Cap. E1, seção 3.6). Como a corrente vai e volta, cada um aproveita um sentido.
15. **Ligue os LEDs nas pontas da bobina:** torça cada par de pernas numa ponta lixada e prenda os LEDs no tubo com fita [Cornell, 2015] (Fig. E2.5).
    - A fonte liga os LEDs **direto, sem resistor** [Cornell, 2015]. **Só com este gerador.** Ligado a pilha, bateria ou fonte, o LED precisa de algo que limite a corrente, em geral um resistor em série [Broadcom, 2010].

### Parte 7 — Girar

> **⚠ Antes do passo 16.** Óculos. **Só sopro**, nada de furadeira elétrica (seção 7). Se os ímãs se soltarem ou rasparem, ou se o eixo travar: **pare** (seção 8.3).

16. **Sopre o cata-vento com o canudo**: devagar, médio e o mais forte que conseguir [Cornell, 2015]. Testes na seção 11.

---

## 10. Desenhos e esquemas

Desenhos originais, em preto e branco, sem copiar as fotos da fonte. A especificação completa para o ilustrador está no arquivo à parte `01-gerador-FIGURAS-v0.3.md`.

- **Fig. E2.1 — As peças.** Tubo de 50 mL, carretel, quatro discos (N e S nas faces planas), clipes, massa, LEDs, transparência, lixa, canudo, pinça. Cotas só as da fonte.
- **Fig. E2.2 — Enrolando a bobina** (passos 4 a 6).
- **Fig. E2.3 — Ímãs no eixo** (passos 11 e 12): (a) dois discos, um de cada lado do arame; (b) quatro discos.
- **Fig. E2.4 — O cata-vento** (passos 9 e 13): sequência de corte e dobra, sem medidas; cata-vento na ponta do eixo.
- **Fig. E2.5 — Ligação dos LEDs** (passos 14 e 15): LEDs em antiparalelo nas pontas da bobina, sem resistor (só com este gerador).

---

## 11. Testes e validação

Teste **de óculos**, soprando, com os ímãs contados.

### 11.1 A bobina

É a medição do passo 8. **É a única que o multímetro faz bem neste gerador** [Cornell, 2015].

### 11.2 Os LEDs acendem?

Com quatro ímãs, sopre devagar, médio e forte. Anote para cada sopro se cada LED acendeu (sim / fraco / não).

**Referência da fonte:** o vermelho precisa de cerca de **1,6 V** e o amarelo de cerca de **1,8 V**; com **1,2 a 1,3 V RMS** eles já acendem fraco, e mais tensão dá mais brilho [Cornell, 2015]. Com 1,51 V RMS, **os dois acenderam** [Cornell, 2015]. A fonte não diz se os LEDs acenderam em cada velocidade de sopro da seção 3.3.

Perto do limite o brilho é fraco [Cornell, 2015]; a fonte de apoio, com outro gerador, sugere apagar a luz da sala [Science Buddies, 2023]. A Cornell sugere **filmar os LEDs com o celular** para ver quando cada um acende [Cornell, 2015].

### 11.3 Dois ímãs e quatro ímãs

Faça o 11.2 com **dois ímãs** (antes do passo 12) e repita com **quatro**. A fonte observou mais tensão com mais ímãs (seção 3.3) [Cornell, 2015]. Anote se o brilho mudou.

> **⚠** Para pôr os outros dois ímãs, siga de novo o quadro antes do passo 11.

### 11.4 Tensão no multímetro: só como sinal

A Cornell avisa que **nem a escala CA nem a CC do multímetro leem bem** a tensão deste gerador; ela mediu com um registrador de dados [Cornell, 2015]. A Science Buddies, com outro gerador, diz que o multímetro na escala **CC** não dá o valor certo, mas mostra **se há tensão** num giro rápido [Science Buddies, 2023].

Se quiser tentar, use a escala CC nas pontas da bobina (ver Cap. E1, seção 5.3) e sopre. **O número vale só como sinal de que o gerador funciona**, nunca para comparar com a seção 3.3.

### 11.5 Ficha de registro (preencha à mão)

| Item | Anotação |
|---|---|
| Data e quem montou | |
| Corpo da bobina (tubo de 50 mL / outro) | |
| Bitola do fio (AWG) | |
| Resistência da bobina (Ω) e temperatura da sala (°C) | |
| Comprimento = resistência ÷ 0,532 (m) | |
| Ímãs: marca, código; ficha diz "magnetizado na espessura"? | |

| Teste | Sopro lento | Sopro médio | Sopro forte |
|---|---|---|---|
| 2 ímãs: LED vermelho (sim / fraco / não) | | | |
| 2 ímãs: LED amarelo | | | |
| 4 ímãs: LED vermelho | | | |
| 4 ímãs: LED amarelo | | | |
| Multímetro na escala CC, só como sinal (V) | | | |

**Ímãs contados no fim:** ____ de 4. **Observações** (raspou? escorregou? travou?): ______________________

---

## 12. Problemas comuns

Causas tiradas das fontes indicadas; nada foi testado pela equipe.

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| "OL" na bobina | Fio partido ou esmalte na ponta [Fluke, 2020; Cornell, 2015] | Lixe de novo. Se continuar, refaça a bobina. |
| Menos de 24 Ω | Menos de 45,7 m de fio (passo 8) | Refaça com mais fio [Cornell, 2015]. |
| LEDs não acendem | A fonte diz que eles acendem a partir de cerca de 1,2 V RMS [Cornell, 2015] | Confira a resistência da bobina (passo 8), use quatro ímãs, sopre mais forte. Confira: perna longa de um LED com perna curta do outro [Cornell, 2015]. |
| Só o vermelho acende | O vermelho precisa de cerca de 1,6 V e o amarelo de cerca de 1,8 V [Cornell, 2015] | Tente soprar mais forte. |
| Cata-vento lento ou travando | Clipe torto: a velocidade máxima pode variar 2 a 3 vezes conforme o clipe esteja reto [Cornell, 2015] | Tire os ímãs com a pinça, deslizando de lado; endireite o clipe; remonte. |
| Ímãs escorregam no eixo | Faltam os pedacinhos de clipe [Cornell, 2015] | Pare. Refaça o passo 11. |
| **Ímãs raspam no tubo** | Ímã fora do lugar ou eixo torto | **Pare.** Veja se algum trincou (seção 8.3). Reponha com a pinça. |
| Multímetro pula ou lê baixo | Ele não capta bem esta tensão [Cornell, 2015] | Normal. Use os LEDs (seção 11.4). |

---

## 13. Manutenção e armazenamento

- **Ímãs** em lugar seguro, fora do alcance de crianças pequenas [BAG, 2025], longe de animais e cartões [Science Buddies, 2023]. Gerador montado vai inteiro para esse lugar: os ímãs continuam nele, presos só pela atração.
- **Conte os ímãs** ao desmontar. Ímã trincado: não use mais.
- **Desmontar:** de óculos, deslize os ímãs para fora do eixo, um de cada vez, com a pinça [Cornell, 2015; Science Buddies, 2023].
- **Antes de usar de novo:** meça a resistência (passo 8) e compare com a ficha.

---

## 14. Variações

Sugeridas pela Cornell, sem resultado publicado [Cornell, 2015]:

- **Outros ímãs do mesmo tamanho**, de força diferente. Continua a exigência de disco magnetizado na espessura.
- **Tubos de outro diâmetro**, como frasco de remédio ou PVC de cerca de 25,4 mm de diâmetro interno. Mesmos requisitos: eixo gira solto, ímãs não encostam.
- **Outras cores de LED**, e LEDs no mesmo sentido em vez de ao contrário. A fonte só dá a tensão de acender do vermelho e do amarelo.
- **Outros modelos de cata-vento.**

Fora deste capítulo:

- **Motor de passo reaproveitado**, girado por manivela: Cap. E3.
- **Bobina num prego com ímã girando ao lado**, da Open University [Open University, 2024]: não informa a orientação dos polos nem resultados medidos, e por isso esta cartilha não a ensina.
- **Gerador ligado a bateria ou carregador USB:** não ensinado; Cap. E4, seção 8.1.

---

## 15. Limitações

**Resultado**

- **Nada foi construído nem testado pela equipe.** Os números da seção 3.3 vêm de **um** roteiro, medidos com registrador de dados [Cornell, 2015]. O seu gerador pode dar outros valores.
- **O multímetro comum não mede bem a tensão deste gerador** [Cornell, 2015]. O resultado que você consegue observar é **os LEDs acenderem**; os volts da seção 3.3 você não vai conferir.
- **Não medimos corrente nem potência:** a fonte não publica esses valores.
- O LED só acende enquanto o cata-vento gira; o gerador não guarda energia.
- **LED sem resistor:** a fonte faz assim [Cornell, 2015], ao contrário da regra geral [Broadcom, 2010]. Não temos fonte que explique por que funciona aqui; a exceção vale só para este gerador.

**O que esta cartilha ainda não documenta**

- **Número de espiras**: a fonte especifica o fio por comprimento, não por voltas.
- **Diâmetro externo do tubo, diâmetro do furo e folga** ímã–parede (viraram requisitos).
- **Ferramenta e broca** para furar o tubo, e como furar: na fonte, o furo é feito antes, pelo professor.
- **Montagem com frasco ou PVC**, e qual cano de PVC brasileiro equivale a "cerca de 1 polegada de diâmetro interno".
- **Medidas e molde do cata-vento.** As fotos da fonte mostram a sequência, sem medidas.
- **Arame do cata-vento.** Nas legendas das fotos do cata-vento, a fonte fala de um arame de alumínio longo; no texto, de um clipe. Seguimos o texto.
- **Como prender o eixo numa furadeira manual**; por isso não há contagem de rotação neste capítulo.
- **Como prender os ímãs com mais firmeza** que a própria atração; por isso o giro fica no sopro.
- **Como conferir, sem a ficha, se um disco é magnetizado na espessura.**
- **Como os quatro discos se arrumam no eixo.** A fonte diz só "dois de cada lado do arame". Na Fig. E2.3 (b) eles aparecem empilhados face com face, mas essa é a nossa leitura do desenho, não uma medida da fonte. Também não sabemos a posição exata dos pedacinhos de clipe do passo 11.
- **Emenda de fio esmaltado partido.**
- **Quanto esmalte tirar** de cada ponta e o grão exato da lixa.

**Peças no Brasil**

- Não conferimos em loja se há **disco de neodímio de 12,7 × 3,2 mm (ou 12 × 3 mm) magnetizado na espessura** nem **fio esmaltado AWG 32** à venda no Brasil. Sem marca nem preço.
- A magnetização do ímã da fonte vem da **página do vendedor** da peça citada [Magnet4Less, ficha ND031], não de fonte independente.

**Pessoas**

- Nenhuma fonte dá **idade mínima**. A principal foi escrita para o ensino médio [Cornell, 2015]; a de apoio recomenda supervisão de adulto [Science Buddies, 2023].

---

## 16. Fontes e leituras

Formato: autor; instituição; título; data; endereço. **Verificado**: lemos a fonte primária. **Parcial**: página de vendedor. Uma fonte foi lida por cópia arquivada, como indicado.

**Base**

- Bowers, B.; Dwyer, R. Cornell University, Grass Roots GK-12 Program (bolsa NSF 1045513). *Turning on the Lights!* 25 jul. 2013, rev. 15 jul. 2015. https://confluence.cornell.edu/download/attachments/172918600/Turning%20on%20the%20Lights.pdf?api=v2 . Sem licença declarada: só fatos; fotos não reproduzidas. (verificado)
- Magnet4Less (Applied Magnets). *Neodymium Magnets N42 0.5 inch Diameter x 0.125 inch Thick*, peça ND031. Consultada em 25 nov. 2026. http://www.magnet4less.com/product_info.php?products_id=119 (parcial: vendedor)
- National Bureau of Standards (hoje NIST). *Copper Wire Tables*, NBS Handbook 100. 1966. https://nvlpubs.nist.gov/nistpubs/Legacy/hb/nbshandbook100.pdf (verificado)

**Apoio**

- De Brabandere, S. Science Buddies. *Shed Light on Electric Generators: Do More Coils Generate More Electricity?* (Elec_p078). 22 nov. 2023. Cópia do Internet Archive de 29 mar. 2024: https://web.archive.org/web/20240329141330/https://www.sciencebuddies.org/science-fair-projects/project-ideas/Elec_p078/electricity-electronics/electric-generators-do-more-coils-generate-more-electricity . Todos os direitos reservados: só fatos. (verificado)
- The Open University / OpenLearn. *DIY: Generate your own electricity*. 4 jul. 2010, atualizado em 1 mar. 2024. https://www.open.edu/openlearn/science-maths-technology/physics/diy-generate-your-own-electricity . CC BY-NC-SA 4.0: só fatos. (verificado)

**Componentes e medição**

- Kingbright. *WP7113ID — T-1 3/4 (5mm) Solid State Lamp*, DSAF0012, rev. V.14A. 2026. https://www.kingbrightusa.com/images/catalog/SPEC/WP7113ID.pdf (verificado; perna curta = catodo está no desenho de dimensões)
- Broadcom (Avago). *Application Note 1005 — Operational Considerations for LED Lamps and Display Devices* (AV02-0871EN). 22 jul. 2010. https://docs.broadcom.com/doc/AV02-0871EN (verificado)
- Fluke Corporation. *How to Measure Resistance with a Digital Multimeter*. 14 out. 2020. https://www.fluke.com/en-us/learn/blog/digital-multimeters/how-to-measure-resistance (verificado)

**Segurança**

- Sociedade Brasileira de Pediatria. *Ingestão de Corpos Estranhos*. 2022. https://www.sbp.com.br/fileadmin/user_upload/Manual_Ingestao_de_Corpos_Estranhos_versao_site.pdf (verificado)
- Bundesamt für Gesundheit (BAG), Suíça. *Magnets* (fact sheet). 1 maio 2025. https://www.bag.admin.ch/dam/en/sd-web/v8XQEESvnPtg/Fact%20sheet%20magnets.pdf (verificado)
- Dura Magnetics. *Neodymium Magnet Safety and Handling Considerations*. s.d. https://www.duramag.com/techtalk/neodymium-magnets/neodymium-magnet-safety-and-handling . Consultada em 25 nov. 2026. (verificado, fabricante)
- OSHA (EUA). *29 CFR 1910.133 — Eye and face protection*. https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.133 (verificado)
- OSHA. *Hand and Power Tools* (OSHA 3080). 2002 (revisada). https://www.osha.gov/sites/default/files/publications/osha3080.pdf (verificado)
- Roadrunner Electronic Products. *MSDS — Polyurethane Solderable Enamel Wire*. jan. 2010. Cópia de revendedor: https://storage.googleapis.com/eezee-technical-data/YDSD2meylNw3uYMb.pdf (verificado quanto ao conteúdo; antiga, hospedada por terceiro)
- Ministério da Saúde. *SAMU 192*. ©2025. https://www.gov.br/saude/pt-br/composicao/saes/samu-192 (verificado)
- Prefeitura de São Paulo, SMS, SAMU-192. *Manual de Primeiros Socorros para Leigos*. 2022. https://prefeitura.sp.gov.br/documents/d/saude/manual_primeiros_socorros_para_leigos-pdf (verificado)
- Universidade Federal de Viçosa. *DDS-13: Primeiros socorros para os olhos*. jan. 2022. https://www.segurancadotrabalho.ufv.br/wp-content/uploads/2022/01/dss13_primeiros-socorros-para-os-olhos.pdf (verificado)

*Nota de direitos: texto original. Fatos e números das fontes acima, explicados com palavras nossas; nenhum trecho, tabela, foto ou molde copiado ou traduzido.*

---

## Registro editorial v0.3

*Seção interna. Não vai para o leitor.*

**Data:** 2026-11-25 · **Base:** v0.2 (`rascunhos/01-gerador-manual-v0.2.md`, Caminho A) · **Fontes:** `pesquisa/rodada3-base-caminho-A.md`, `pesquisa/rodada3-pendencias.md` e dossiês da rodada 2. PDF da Cornell relido por inteiro (texto e fotos da montagem renderizadas).

### O que mudou

- **Nova base:** sai o prego com bobina e ímã E825 ao lado (Open University, agora só citada na seção 14); entra a bobina em tubo de 50 mL com quatro discos girando dentro (Cornell GK-12, Bowers & Dwyer, 2013/2015).
- **Bloqueadores 1 e 2 da v0.2 resolvidos:** disco de neodímio 1/2 × 1/8 in, N42, magnetizado na espessura (ficha do vendedor da peça ND031 citada pela Cornell) e montado com as faces planas no eixo (fotos da Cornell). Ressalva no texto: magnetização vem de vendedor.
- **LED voltou** (a nova base usa vermelho + amarelo em antiparalelo, sem resistor); a lâmpada de 6 V saiu. Perna curta = catodo com fonte (Kingbright).
- **Bobina por comprimento medido pela resistência** (Cornell + NBS: m ≈ Ω ÷ 0,532), não por voltas.
- **Avisos dentro do passo:** quadros antes dos passos 1, 2, 11, 13 e 16; lembretes no passo 7 e em 11.3 (numeração após a correção).
- **Primeiros socorros com fonte:** SAMU 192, partícula no olho (UFV; SAMU-SP). O resto remete ao E1.

### Cortado por falta de fonte

**Saiu com a troca de base (Caminho A antigo):**
1. Prego 15 cm × 6 mm, discos de papelão, vão de 2–3 cm, 1 500 voltas, 25 m de 30 swg, "comprar 75 m de AWG 28" e a conta de 60–75 m (dependia de espessura de esmalte sem fonte).
2. Ímã de botão com furo escareado para parafuso de 6 mm, parafuso, aperto "até não girar solto", calço de ≈ 1 mm e método de folga.
3. Base de madeira, abraçadeiras, grampo de mesa, furadeira manual presa na morsa (projeto editorial de fixação).
4. Lâmpada 6 V / 0,06 A e soquete.
5. Enrolar no mandril da furadeira contando voltas.
6. Resistência esperada do AWG 28/29.

**Valores e procedimentos sem fonte:**
7. Diâmetro do furo, diâmetro externo do tubo, folga ímã–tubo → requisitos ("gira solto; não raspa; se raspar, pare").
8. Ferramenta e broca para furar o tubo.
9. Comprimento de esmalte a tirar (v0.2: 1–2 cm) e grão da lixa.
10. Sobra de "uns 15 cm" nas pontas; "guiar o fio sem enrolar no dedo"; "o fio parte se puxado"; emenda de fio partido (raspar, torcer, isolar) → agora "refaça a bobina".
11. Colar os ímãs no eixo (a Science Buddies recomenda cola forte para giro rápido no rotor dela; aplicar ao clipe seria projeto nosso).
12. Acoplamento do clipe à furadeira manual e, com ele, a contagem de rpm.
13. Conferir polos com bússola nesta montagem (a Science Buddies usa bússola com seis ímãs a 60°; "meia volta" para dois discos seria inferência).
14. "Um disco que se encaixa sozinho no outro já ficou com os polos certos" (leitura de foto sugerida no dossiê); o texto descreve só o que a fonte faz.
15. Molde e medidas do cata-vento.
16. Idade mínima e quadro "Crianças na bancada" da v0.2 (recomendação editorial); ficou a supervisão de adulto (Science Buddies) e o público de ensino médio (Cornell).
17. "Prender cabelo", "rosto fora do plano do giro" (a OSHA 3080 fala só de roupa e bijuterias); "quem usa marca-passo peça a outra pessoa" e "siga o cardiologista"; "recolher fragmentos com fita, sem dedos nus".
18. Teste de Lenz "manivela mais pesada" (não se aplica a gerador soprado; sem fonte para esta montagem). Lenz ficou só na explicação.
19. Potência (P = V² ÷ R) e resistor de carga: sem tensão confiável nem corrente medidas pelo leitor.
20. Leitura do gráfico da Cornell (±1,5 / ±2,5 / ±3 V): o dossiê manda não citar.
21. "Frequência = rotações por segundo" para este gerador (inferência).
22. KidWind simpleGEN ("menos de 100 voltas não acende LED"): outro gerador, empresa.
23. Bateria de lítio/carregador USB (decisão 4): uma frase nas seções 2 e 14.
24. Disponibilidade e preço no Brasil do disco 12 × 3 mm magnetizado na espessura, do fio AWG 32, e bitola de PVC equivalente a 1 in: só em Limitações.

### Leituras nossas da primeira redação: resolvidas na correção

- **Qual exemplo é de 2 e qual de 4 ímãs**: cortado. A tabela (3.3) dá os dois exemplos e a conclusão da fonte ("mais ímãs, mais tensão"); saíram a conta "≈ 1,9 ×" e o "quase dobrou" (11.3).
- **"O campo troca de sentido a cada meia volta"** (3.1 e Fig. E2.3c): cortado do texto e da figura; ficou a frase da Cornell sobre CA.
- **Sopro lento abaixo / médio e rápido acima da faixa de 1,2–1,3 V** (11.2): cortado; no lugar, "a fonte não diz se os LEDs acenderam em cada velocidade".
- **"Só o vermelho acende = sopro fraco"** (seção 12): a coluna agora traz só as tensões da fonte; "soprar mais forte" ficou como tentativa.
- **Óculos ao cortar clipe** (passo 2): mantido, apoiado na regra geral da OSHA 1910.133 (partículas lançadas). Não é dado de peça nem procedimento de montagem; é EPI.

### Correções do editor-chefe após revisão (2026-11-25)

Arquivo sobrescrito (v0.3 ainda não publicada).

**Alta**
- 11.4: a instrução "multímetro em CA... [Science Buddies]" foi trocada. Agora: Cornell (nem CA nem CC leem bem) + Science Buddies (com outro gerador, escala CC mostra se há tensão). Escala indicada: CC, a da fonte; remissão ao E1 5.3. "Tire os LEDs" cortado. Ficha: "Multímetro na escala CC, só como sinal".

**Médias**
- 3.3/11.3, 3.1/Fig. E2.3(c), 11.2, linha do gabarito do fio: ver lista acima. A linha do fio agora diz que é a expectativa do gabarito do professor, com os três motivos da fonte.
- Passo 13 (alicate e percevejo de aço perto dos ímãs): o cata-vento e o furo com o percevejo viraram o **passo 9**, antes de os ímãs irem à bancada (a fonte não depende dessa ordem); o percevejo é guardado antes do passo 11; quadro "⚠ Antes do passo 13" com o alicate de aço [BAG]. **Passos renumerados:** eixo = 10; ímãs = 11 e 12; cata-vento no eixo = 13; LEDs = 14 e 15; sopro = 16. Todas as remissões internas (7, 8, 11.3, 12, quadros) foram atualizadas.
- Tomada × furadeira: seção 1 agora diz "o gerador não vai na tomada; se usar ferramenta elétrica para furar, siga o passo 1". Passo 1, 7 (ferramentas), 8.2 e 15 dizem que na fonte o furo é feito antes pelo professor e que o manual não ensina a furar; 8.4 ganhou "nunca usou furadeira → peça a quem já usa".
- Passo 9 (cata-vento): descrito pela sequência das fotos da Cornell (quadrado; cortes nas diagonais sem chegar ao centro; cantos ao centro; fita; furo com percevejo), sem cotas. **Ponto para o autor:** a descrição das fotos foi conferida pelo revisor do E2; o editor não reabriu as fotos nesta passada.

**Baixas**
- Dura Magnetics: "verificado, fabricante", consulta em 25 nov. 2026 (página relida pela revisão; o editor conferiu a cópia baixada). 8.1 reescrito ("o fabricante avisa que furar ou esmerilhar solta pó altamente inflamável; não mexa no ímã"); 8.4 "dedo ficou preso e machucou → atendimento".
- Materiais: "mais um clipe", de onde saem os pedacinhos (sem tamanho).
- Passo 8: a conta m ≈ Ω ÷ 0,532 e a meta de 24 Ω valem só para AWG 32; com outro fio, não usar.
- Limitações: divergência arame de alumínio (legendas das fotos) × clipe (texto); seguimos o texto.
- Redação próxima de fontes com direitos reservados: frase dos ímãs que se chocam reescrita; primeiro socorro do olho trocado por remissão ao E1 9.2 com resumo próprio.
- Passo 5: "sempre no mesmo sentido [Science Buddies]" virou "como na foto da fonte [Cornell]" + frase explícita de que a Science Buddies, em outro gerador, manda manter o sentido entre camadas. A seta "sempre no mesmo sentido" saiu da Fig. E2.2.
- Passo 15: "o LED precisa de algo que limite a corrente, em geral um resistor em série [Broadcom]".

**Coerência entre capítulos**
- Glossário 3.4: AWG, LED e Resistência saíram (estão no E1 3.6); remissão acrescentada.
- Marca-passo (8.1) alinhado ao novo E1 4.3: falar com o cardiologista antes; distância para estes discos não documentada.
- Seção 10: só legendas; especificação para o ilustrador movida para `rascunhos/01-gerador-FIGURAS-v0.3.md`.
- Chaves: [Ministério da Saúde, s.d.] (era 2025), [OSHA, 1910.133].
- Cortada a linha "Ímãs não se separam" da tabela de problemas (já está em 8.1).

### Remissões ao E1 (conferidas em 2026-11-25)

3.1, 3.3, 3.4, 3.6, 4, 4.1, 4.3, 5, 5.2, 5.3, 5.4, 9 e 9.2 de `rascunhos/E1-principios-e-medicao-v0.3.md`, todas existentes com esses números.

### Decisões do autor 2026-12-05

Decisões da lista do `editorial/R-INDICE.md`, seção 5 (ver "DECISÕES DO AUTOR (2026-12-05)" no fim daquele arquivo).

Parte de Comunicação (`editorial/R-INDICE.md`, decisão 4):

- Seções 2 e 15: "capítulo de baterias" virou "capítulo de baterias, previsto" (E4 no `PLANO-PARTES.md`).
- **Contagem:** 4.620 → **4.622**.

**Ajuste do editor 2026-12-05: remissão ao E4.** Seções 2 e 15: "capítulo de baterias, previsto" virou "Cap. E4, seção 8.1" (o E4 proíbe ligar gerador caseiro em bateria). Contagem: 4.622 → **4.621**.

### Troca da OpenStax, 2026-12-07

Seção 3.3: saiu a fórmula fem₀ = N · A · B · ω, que deixou de estar no Cap. E1 (a nova fonte, NEETS da Marinha dos EUA, não a traz). Os quatro botões continuam.
