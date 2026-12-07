# Princípios e medição

**Parte: Energia e eletricidade · Capítulo E1**
Selo: **Documentado** · Versão: **v0.3** · Data: **2026-11-25**

> **O que quer dizer o selo "Documentado".** Tudo neste capítulo vem de fontes publicadas e lidas: livros didáticos, universidades, fabricantes e órgãos públicos. Ninguém da equipe construiu nem testou os geradores desta parte, e nenhum técnico revisou o texto. Por isso o capítulo só afirma o que tem fonte. O que ainda não tem fonte está listado na seção 10, "Limitações", e não aparece como instrução. Algumas fontes foram lidas por cópia arquivada; isso está indicado na lista da seção 11.
>
> As citações curtas entre colchetes, como [GREF/USP, s.d.], remetem à lista completa da seção 11.

---

## 1. Objetivo

Este é o capítulo de fundamentos da Parte de Energia. Ele não ensina a montar nada. Ensina o que vale para os dois geradores desta parte:

- **Cap. E2 — Gerador de bancada:** ímãs girando dentro de uma bobina de fio.
- **Cap. E3 — Gerador com motor de passo:** um motor de passo reaproveitado, girado à mão.

Aqui você vai entender como um ímã em movimento produz eletricidade, usar o **multímetro**, calcular **potência**, contar a **rotação**, preencher a **ficha de registro** e conhecer as **regras de segurança** e os **números de emergência** que valem para toda esta parte. Leia este capítulo antes do E2 e do E3; os dois remetem a ele pelo número da seção, assim: "(ver Cap. E1, seção 6.3)".

Os geradores desta parte são de **baixa tensão**. Eles não ligam nada da tomada e não substituem a rede elétrica. Carregar bateria ou celular com um gerador manual **não** é ensinado nesta cartilha: Cap. E4, seção 8.1. Como poupar a carga do celular e do rádio na crise: Cap. R1, Parte 7, e Cap. R2, Parte 2.

---

## 2. Para que serve medir

Medindo, você descobre se o gerador está funcionando, como a tensão muda com o giro e o que ele pode alimentar (seção 7). A medição também protege: antes de ligar uma peça ao gerador, você confere se ela aguenta (seção 6.3).

---

## 3. Princípio de funcionamento

### 3.1 A ideia em uma frase

**Quando o campo de um ímã muda dentro de um fio enrolado, aparece uma tensão elétrica nas pontas desse fio.** Se o movimento para, a tensão some.

Esse fenômeno se chama **indução eletromagnética** e foi descrito por Michael Faraday no século XIX. Faraday percebeu que um campo magnético que muda pode empurrar corrente por um fio fechado em anel; campo parado não faz isso. Essa regra leva o nome dele: **Lei de Faraday** [GREF/USP, s.d.].

O **campo magnético** é a região em volta de um ímã onde ele atrai ou empurra outras coisas. A **bobina** é um fio comprido enrolado muitas vezes, como um carretel; cada volta do fio é uma **espira**.

### 3.2 Por que a corrente vai e volta

Quando um polo do ímã se aproxima da bobina, a corrente corre num sentido. Quando ele se afasta, ou quando chega o polo oposto, a corrente corre no sentido contrário [GREF/USP, s.d.]. Num gerador que gira, isso se repete a cada volta. A tensão sobe, passa por um máximo, desce, troca de sinal e volta, sem parar [NEETS 2, 1998; NEETS 5, 1998].

Uma corrente que vai e volta assim se chama **corrente alternada**, ou **CA** [Cornell, 2015]. O contrário é a **corrente contínua**, ou **CC**: sempre no mesmo sentido, como a de uma pilha. Para passar de CA a CC usa-se o **diodo**, peça que deixa a corrente passar num sentido e quase nada no outro. O Cap. E3 usa diodos; o E2 não.

Quantas vezes por segundo a corrente vai e volta é a **frequência**, em **hertz (Hz)**: 1 Hz é uma vez por segundo [NIST, 2008]. Para o gerador de bancada, a fonte indica de 5 a 15 Hz [Cornell, 2015]. Esse número explica por que o multímetro mede mal esse gerador (seção 5.4).

### 3.3 Por que a manivela fica pesada quando você liga alguma coisa

Num gerador girado à mão, ligar uma carga (um LED, um resistor) deixa o giro **mais difícil**. A prova com as mãos está na seção 6.5.

Isso é a **Lei de Lenz**: a corrente que nasce na bobina cria o seu próprio campo magnético, e esse campo **se opõe** ao movimento que a produziu [GREF/USP, s.d.]. Quanto mais corrente sai do gerador, mais força é preciso para manter o giro [NEETS 5, 1998].

Em linguagem de casa: **a eletricidade que sai do fio é paga pelo seu braço.** Com os fios soltos quase não passa corrente, e o giro fica leve; quanto mais corrente a carga puxa, mais pesado fica.

### 3.4 Os quatro botões do gerador

A tensão criada pelo próprio gerador tem um nome técnico: **força eletromotriz**, ou **fem** [NEETS 1, 1998]. O ponto mais alto de cada ida e volta da tensão é o **pico** [NEETS 2, 1998].

Um curso de eletricidade da Marinha dos EUA diz de que depende a tensão gerada num fio que corta o campo de um ímã: da **força do campo**, da **velocidade** do movimento, do **comprimento de fio** dentro do campo e do **ângulo** em que o fio corta o campo [NEETS 5, 1998]. Num gerador, o ângulo vem da montagem e muda sozinho a cada volta (seção 3.2). Sobram quatro coisas que você pode mudar. Pense nelas como **quatro botões**: girar qualquer um deles para cima dá mais tensão.

| Botão | Como girar o botão para cima | Por que dá mais tensão |
|---|---|---|
| **N — espiras** | Mais voltas de fio | Mais fio dentro do campo; a tensão de cada volta se soma à das outras [NEETS 5, 1998] |
| **A — área** | Bobina mais larga | Cada volta fica mais comprida. Só ajuda se esse fio a mais também ficar no campo do ímã (raciocínio desta cartilha, a partir da fonte) |
| **B — ímã** | Ímã mais forte, mais ímãs, ou ímã mais perto do fio | Campo mais forte [NEETS 5, 1998] |
| **ω — giro** | Girar mais rápido | O fio corta o campo mais depressa [NEETS 5, 1998]. A letra grega ω ("ômega") é o símbolo da velocidade do giro |

**Os botões não dizem quanto.** A fonte diz de que a tensão depende, não quanto ela cresce. Use os botões para **raciocinar**, não para prever números. Os dados da Cornell University no gerador de bancada mostram os botões funcionando [Cornell, 2015]:

- **Botão B (ímãs):** a fonte dá dois exemplos, 1,82 V e 3,48 V de pico, e conclui que mais ímãs deram mais tensão.
- **Botão ω (giro):** soprando devagar, médio e rápido, o gerador deu 0,97 V, 1,55 V e 2,14 V (valores "RMS", explicados na seção 5.4).
- **Botão B, de novo (distância):** com os ímãs mais perto da parede do tubo, ou seja, mais perto do fio, a tensão foi um pouco maior.
- **Botão N (fio):** no gabarito do professor, a Cornell espera que o comprimento do fio seja o botão de efeito **mais fraco**. Os motivos que ela dá: a velocidade muda muito de um grupo para outro, cada bobina é enrolada de um jeito e os ímãs ficam em posições diferentes.

### 3.5 E um motor girado à mão?

Um motor elétrico que tem ímã dentro também funciona como gerador: se você gira o eixo, ele produz tensão. Num motor de passo estudado pela Texas Instruments, essa tensão só existe com o eixo girando e cresce de forma praticamente proporcional à velocidade [Hein/Texas Instruments, 2015]. É o botão ω de novo. O Cap. E3 trata desse caso.

> **Atenção.** Isso **não** autoriza ligar o motor na tomada nem na fonte do aparelho de onde ele saiu, nem "só para testar" (seção 4.1).

### 3.6 Palavras desta parte

| Palavra | O que quer dizer aqui |
|---|---|
| **Tensão** (volt, V) | A "pressão" que empurra a eletricidade pelo fio. |
| **Corrente** (ampère, A; miliampère, mA) | Quanta eletricidade passa pelo fio. 1 A = 1 000 mA. |
| **Resistência** (ohm, Ω) | Quanto uma peça dificulta a passagem da corrente. |
| **Potência** (watt, W) | Quanta energia é entregue por segundo (seção 6.3). |
| **Carga** | O que está ligado ao gerador e consome a eletricidade: LED, lâmpada, resistor. Não confundir com **recarga** de bateria. |
| **Resistor** | Peça feita para ter uma resistência conhecida. Esquenta com a potência que recebe (seção 6.3). |
| **Curto-circuito** ("curto") | Quando os dois fios de saída se tocam direto, sem nada no meio. |
| **LED** | Um diodo que acende. Tem polaridade: a perna **mais comprida** é o positivo, chamado **anodo**; a **mais curta** é o negativo, chamado **catodo** [Kingbright, 2026]. Se as pernas foram cortadas, o comprimento não serve mais para saber qual é qual. |
| **Bitola** (AWG) | O número que indica a grossura do fio. No padrão AWG, número maior é fio mais fino: o AWG 32 tem 0,203 mm [NBS, 1966]. |
| **Fio esmaltado** | Fio de cobre coberto por um verniz fino que isola. Parece fio de cobre nu, mas não conduz pela superfície. |

---

## 4. Segurança: regras para toda esta parte

Leia esta seção **inteira** antes de começar qualquer montagem. Os Caps. E2 e E3 repetem os avisos dentro de cada passo perigoso, mas as regras de base estão aqui.

### 4.1 Rede elétrica: fora desta parte

> **REGRAS DA PARTE DE ENERGIA**
> 1. **O gerador, o motor e o circuito nunca vão na tomada**, nem "só para testar". Ferramenta elétrica de furar, quando um capítulo a aceitar, segue as regras da seção 4.4.
> 2. **Não reaproveite a fonte nem o cabo de força** do aparelho velho de onde saiu alguma peça.
> 3. **Nunca ligue o gerador à fiação da casa.**
> 4. **Não meça a tomada com o multímetro.** Esta cartilha não ensina isso, nem trata de categoria de multímetro para rede.

O perigo elétrico sério está na rede da casa, e esta parte não trabalha com ela. Toda pessoa queimada por **choque elétrico** deve ir a uma unidade de saúde, **mesmo que a queimadura pareça pequena** [SAMU-SP, 2022].

### 4.2 Ímãs fortes, peças pequenas e crianças

**Este é o risco mais grave desta parte.** Os dois geradores têm ímãs: no Cap. E2 eles ficam à vista; no E3, dentro do motor.

- Os objetos que as crianças mais engolem são moedas e baterias; os ímãs vêm depois. **Entre os ímãs, os casos mais frequentes e mais graves envolvem neodímio**, que tem atração muito mais forte [SBP, 2022].
- Se uma criança engole **dois ou mais ímãs**, ou **um ímã e um objeto de metal** (porca, parafuso, clipe), eles se atraem **através da parede do intestino**. Isso pode furar o intestino, causar infecção e levar à morte. A Sociedade Brasileira de Pediatria classifica esses casos como **urgência** [SBP, 2022].
- **Mesmo um ímã só**, no esôfago ou no estômago, a SBP manda retirar com urgência [SBP, 2022].
- A agência de segurança do consumidor dos EUA (CPSC) **estima** cerca de **26 600 atendimentos** em pronto-socorro por ímãs engolidos nos EUA de 2010 a 2021, e sabe de **7 mortes**, duas fora dos EUA [CPSC, 2022].

**O que fazer:**

- Guarde os ímãs **fora do alcance de crianças pequenas** e de animais, num lugar seguro [BAG, 2025; Science Buddies, 2023].
- **Avise** crianças maiores e adolescentes do perigo [BAG, 2025].
- Quando houver criança ou adolescente na bancada, um **adulto supervisiona** todo o trabalho com ímãs de neodímio [Science Buddies, 2023].
- **Se houver suspeita de que alguém engoliu um ímã, procure atendimento médico imediatamente. Não espere aparecer sintoma** [SBP, 2022; BAG, 2025]. Veja a seção 9.

### 4.3 Ímãs e marca-passo

- Marca-passos e cardiodesfibriladores implantáveis (**CDI**) são feitos para funcionar sem problema em campos magnéticos de até **1 mT** (militesla, unidade de força do campo). Acima disso, o aparelho pode mudar de modo de funcionamento [BAG, 2025].
- O órgão de saúde da Suíça recomenda manter **pelo menos 10 cm** entre o ímã e o aparelho implantado [BAG, 2025].
- Na tabela do mesmo órgão, um cubo de 5 mm passa de 1 mT até **5 cm** de distância; um bloco de 25 × 25 × 13 mm, até **11 cm**; um de 51 × 51 × 25 mm, até **22 cm** [BAG, 2025]. Os ímãs do Cap. E2 e o motor do E3 não estão nessa tabela (seção 10).
- **Quem usa marca-passo ou CDI não manuseia os ímãs nem gira os geradores desta parte sem antes falar com o cardiologista.** Siga também o manual do aparelho.
- Mantenha ímãs longe também de **cartões** com tarja magnética [Science Buddies, 2023].

### 4.4 Dedos, olhos e peças girando

**Dedos presos.** Ímãs fortes se juntam com força e podem **prender a pele** entre eles. Conforme o tamanho, podem **quebrar um dedo** [Dura Magnetics, s.d.]. Não deixe dois ímãs baterem um no outro [Science Buddies, 2023]. Para separar ímãs, **deslize um sobre o outro**, em vez de puxar [Cornell, 2015].

**Lascas.** Quando dois ímãs se juntam de repente, ou um ímã bate numa peça de ferro, ele pode **trincar ou se estilhaçar** [BAG, 2025; Science Buddies, 2023]. Os pedaços atingem quem está perto; o fabricante recomenda **proteção para os olhos** [Dura Magnetics, s.d.].

**Ímã que se solta.** Num giro rápido, um ímã mal preso pode **sair voando**, e isso é um perigo [Science Buddies, 2023]. Cada capítulo diz como o ímã fica preso no gerador dele. Se o ímã se mexer do lugar, pare.

**Não mexa no ímã com ferramenta.** O fabricante avisa que furar ou esmerilhar ímã de neodímio solta um pó **altamente inflamável** [Dura Magnetics, s.d.]. Esta cartilha não ensina a furar, lixar nem cortar ímã: não faça.

**Óculos de segurança.** A norma de segurança do trabalho dos EUA exige proteção para os olhos sempre que houver risco de **partículas lançadas**, e, nesse caso, com **proteção lateral** [OSHA, 1910.133]. Óculos de grau comuns não bastam: quem usa óculos de grau precisa de protetor com grau ou de um protetor que vá **por cima** dos óculos [OSHA, 1910.133]. **Nesta parte, use óculos de segurança com proteção lateral sempre que manusear ímãs ou girar um gerador.**

**Peças girando.** O guia de ferramentas da mesma agência pede [OSHA, 2002]:

- **prenda a peça** com morsa ou grampo, para ficar com as duas mãos livres;
- **tire ou prenda** roupa folgada, gravata, pulseiras, colares e anéis, que podem ser puxados por partes que giram;
- mantenha **quem não está trabalhando a uma distância segura**, principalmente crianças;
- ferramenta elétrica: **tire da tomada** antes de trocar a peça presa nela.

### 4.5 Quando PARAR

Pare de girar e desfaça o que estava fazendo se:

- um ímã **trincou, lascou ou saiu do lugar**. Cada pedaço continua sendo um ímã e continua perigoso para crianças (seção 4.2). Recolha todos os pedaços;
- alguém **pode ter engolido** um ímã: vá ao atendimento **agora** [SBP, 2022] (seção 9);
- alguma peça **esquentou** a ponto de não dar para encostar, ou apareceu **cheiro de queimado** ou **fumaça**;
- alguma coisa **raspa, bate ou balança** onde deveria girar solta, ou uma peça presa (manivela, eixo, base) **ficou frouxa**;
- o capítulo que você está seguindo diz para parar naquele ponto.

Só volte a girar depois de entender e corrigir o que aconteceu.

---

## 5. O multímetro

O **multímetro** mede tensão, corrente e resistência. Este capítulo trata do **digital**, que mostra números num visor.

### 5.1 As peças do multímetro

- **Seletor:** o botão giratório que escolhe o que medir. Os símbolos mais usados aqui:
  - **V com traço reto** (às vezes "V⎓" ou "DCV"): tensão **contínua** (CC);
  - **V com til** ("Ṽ" ou "ACV"): tensão **alternada** (CA);
  - **Ω**: resistência.
- **Pontas de prova:** os dois cabos, um **preto** e um **vermelho**, com pontas de metal.
- **Bornes:** os furos onde se encaixam as pontas de prova [Fluke, 2020]:
  - **COM**: sempre a ponta **preta**;
  - **VΩ**: a ponta **vermelha**, para medir tensão e resistência;
  - **A** ou **mA**: outro furo, para medir corrente. **Esta parte da cartilha não usa esse furo.**

> **Antes de qualquer medição de tensão: confira se a ponta vermelha está no borne VΩ.** Com a ponta vermelha no borne A ou mA, o multímetro fica em **curto** com o circuito que você está medindo [Fluke, 2020].

**Inspecione o aparelho antes de usar:** rachaduras na caixa ou metal exposto nos cabos das pontas [Fluke, 2019] tiram o multímetro de uso.

**Faixa.** A maioria dos multímetros atuais escolhe a faixa de medida sozinha; nos outros, você escolhe, e a tecla RANGE fixa a faixa à mão [Fluke, 2020]. Se não souber quanto vai medir, **comece pela faixa mais alta** [Fluke, 2020].

### 5.2 Medir resistência (Ω)

> **Antes de medir resistência: o circuito tem de estar desligado** [Fluke, 2020]. Num gerador, "desligado" quer dizer **parado**: a tensão do gerador só existe enquanto ele gira [Hein/Texas Instruments, 2015]. Não gire o gerador com o multímetro na escala Ω.

1. Seletor em **Ω**. Preta em COM, vermelha em VΩ [Fluke, 2020].
2. **Teste as pontas:** encoste uma na outra. O visor deve mostrar um número perto de zero. Esse pouquinho é a resistência das próprias pontas; para medidas baixas, alguns aparelhos têm a tecla REL, que desconta esse valor [Fluke, 2020].
3. Encoste as pontas nos dois terminais da peça. **Não segure as partes de metal das pontas com os dedos**: o seu corpo vira um caminho a mais para a corrente e a leitura cai [Fluke, 2020].
4. Sempre que der, meça a peça **fora do circuito**. Outras peças ligadas junto também diminuem a leitura [Fluke, 2020].
5. **"OL" no visor** quer dizer que a resistência passou do que o aparelho mede. Isso inclui o caso de **não haver ligação nenhuma** entre as pontas: fio partido ou ponta solta [Fluke, 2020], ou esmalte que não foi tirado da ponta do fio [Cornell, 2015].

Sujeira e mau contato também distorcem a leitura [Fluke, 2020].

**Exemplo de uso: estimar o comprimento de um fio.** No fio de cobre, a resistência cresce com o comprimento. A tabela oficial de fios de cobre dos EUA dá, para o fio **AWG 32**, **532 Ω por quilômetro a 20 °C** [NBS, 1966], ou 0,532 Ω por metro. Daí sai a conta **metros ≈ Ω ÷ 0,532**, que só vale para esse fio. O Cap. E2 (passo 8) usa esse método.

### 5.3 Medir tensão contínua (CC)

1. Seletor em **tensão CC**. Preta em COM, vermelha em VΩ [Fluke, 2020].
2. Encoste a ponta **preta no negativo** e a **vermelha no positivo** [Fluke, 2020].
3. Leia o visor.

**O sinal de menos.** Com as pontas trocadas, o multímetro digital mostra um **"−"** antes do número [Fluke, 2020]. Isso revela qual fio é o positivo: se aparecer o "−", é o da ponta preta. Esta cartilha trata só do multímetro digital.

Ao terminar, retire primeiro a ponta vermelha [Fluke, 2020].

### 5.4 Medir tensão alternada (CA) e os limites do multímetro

1. Seletor em **tensão CA**. Mesmos bornes: preta em COM, vermelha em VΩ [Fluke, 2020].
2. Comece pela faixa mais alta, se o aparelho não for automático [Fluke, 2020].
3. Encoste as pontas nos dois fios. Em CA não há lado certo: a tensão alternada não tem polaridade [Fluke, 2020].
4. Não toque nas partes de metal das pontas e não deixe uma ponta encostar na outra [Fluke, 2020].

**Pico e RMS.** Uma tensão que vai e volta não tem um valor só. O **pico** é o ponto mais alto de cada ida e volta (seção 3.4). O **RMS** (sigla em inglês; em português, **valor eficaz**) é um valor que representa a onda inteira; é o número que a escala CA tenta mostrar. Nos dados da Cornell o RMS é sempre **menor** que o pico: 1,95 V RMS para 3,48 V de pico, por exemplo [Cornell, 2015].

**Por que a leitura CA de um gerador manual não é confiável:**

- **A onda não é "certinha".** O multímetro comum, de **resposta média**, pode errar **até 40 % para baixo ou 10 % para cima** em ondas irregulares. Só o **true-RMS** ("RMS verdadeiro", escrito no aparelho) mede certo esse tipo de onda [Fluke, 2019].
- **A frequência é muito baixa.** Para o gerador de bancada (5 a 15 Hz), a Cornell avisa que **nem a escala CA nem a CC do multímetro capturam bem a tensão**; ela mediu com um registrador de laboratório e usou o multímetro só para a resistência do fio [Cornell, 2015].
- **A velocidade da mão muda o tempo todo**, e com ela a tensão (botão ω, seção 3.4).

**Consequência prática:** leitura CA de gerador manual é **sinal de que ele está funcionando**, não medida exata. Cada capítulo diz o que você consegue observar com segurança (no Cap. E2, o LED piscando).

---

## 6. Como medir um gerador

Faça todas as medições **com óculos de segurança** (seção 4.4) e com o gerador **preso na base**, não seguro na mão [OSHA, 2002]. Quem mede e quem anota ficam **fora do alcance** das partes que giram [OSHA, 2002].

### 6.1 Tensão em vazio

**Em vazio** quer dizer: nada ligado na saída do gerador, só o multímetro.

1. Com o gerador **parado**, ligue as pontas do multímetro na saída.
2. Escolha a escala que o capítulo do seu gerador indica (CA ou CC).
3. Gire num ritmo que você consiga manter e leia o visor.
4. Anote na ficha (seção 8), junto com a rotação (seção 6.4).

Em vazio a tensão é a **maior** que o gerador dá naquele giro (seção 6.2). Por isso é ela que se usa para conferir se uma peça aguenta o gerador (seção 6.3).

### 6.2 Tensão com carga

**Com carga** quer dizer: uma peça ligada na saída, consumindo a eletricidade.

1. Use a carga que o capítulo do seu gerador indica.
2. Se a carga for um **resistor**, meça antes a resistência real dele, **fora do circuito** (seção 5.2) [Fluke, 2020]. É o valor medido que entra na conta.
3. **Antes de ligar o resistor, faça a conferência de potência da seção 6.3.**
4. Ligue a carga na saída do gerador, com o gerador parado.
5. Ligue as pontas do multímetro nas duas pontas da carga.
6. Gire num ritmo parecido com o da medição em vazio e anote a tensão.

**Por que as duas leituras diferem.** Todo gerador de tensão tem uma **resistência interna**, que fica dentro dele, em série com a carga. A tensão nas pontas é a fem menos a corrente vezes essa resistência: **V = fem − I × r**. Sem corrente, as duas são iguais; quanto mais corrente, menor a tensão nas pontas [NEETS 1, 1998, p. 3-45]. Por isso a tensão com carga sai **menor** que a em vazio.

### 6.3 Calcular a potência

**Potência** é quanta energia é entregue por segundo. Para qualquer peça, ela é a tensão vezes a corrente [NEETS 1, 1998, p. 3-12]:

> **P = V × I**

Para um **resistor**, dá para calcular só com a tensão medida e a resistência medida [NEETS 1, 1998, p. 3-14]:

> **P = V² ÷ R**
> P em watts (W); V em volts (V); R em ohms (Ω). V² quer dizer V × V.

Ela mostra que **a potência cresce com o quadrado da tensão**: tensão dupla no mesmo resistor dá quatro vezes a potência [NEETS 1, 1998, p. 3-13].

**Exemplo com números de fabricante.** Numa nota de aplicação, a Broadcom tem um resistor de 70 Ω com 42 mA passando por ele. A tensão nele é V = I × R = 0,042 × 70 ≈ 2,94 V, e P = 2,94 × 2,94 ÷ 70 ≈ **0,123 W**. O fabricante escolheu um resistor de **1/4 W** (0,25 W): a regra dele é usar potência escrita igual a **2 vezes** a calculada [Broadcom, 2010].

**Conferência antes de ligar um resistor ao gerador:**

> **⚠ Antes de começar.**
> - **O resistor esquenta com a potência que recebe.** A potência máxima escrita nele existe para que ele não passe da temperatura limite [Vishay, s.d.; Vishay, 2003]. Não segure o resistor durante o teste nem logo depois.
> - **A conta abaixo pode sair menor que a real.** O multímetro comum pode ler uma tensão irregular até 40 % abaixo do valor verdadeiro [Fluke, 2019] (seção 5.4). Com a tensão lida baixa, a potência calculada também sai baixa. Por isso a conta **não garante** que o resistor aguenta.
> - **Se o resistor ficar quente a ponto de não dar para encostar o dedo, pare** (seção 4.5).

1. Pegue a **maior tensão em vazio** que você mediu (seção 6.1).
2. Calcule P = V² ÷ R com o valor **medido** do resistor.
3. Confira a potência escrita no resistor (ou na embalagem). Ela deve ser **pelo menos o dobro** da potência calculada [Broadcom, 2010].
4. Se não for, **não ligue esse resistor**. Use o que o capítulo do seu gerador indica, ou um de potência maior.

**Potência de um LED.** No LED vermelho WP7113ID da Kingbright, a ficha dá 1,9 V típicos com 10 mA [Kingbright, 2026]; LEDs de outras marcas e cores têm outros valores, escritos na ficha de cada um. Como o LED não é resistor, usa-se P = V × I: 1,9 × 0,010 = **0,019 W**. O LED precisa de algo que limite a corrente, em geral um resistor em série [Broadcom, 2010]; o capítulo de cada gerador diz como ligá-lo.

### 6.4 Contar a rotação (rpm)

**Rotação** é o número de voltas num intervalo de tempo dividido por esse intervalo [NIST, 2008]. Na prática: conte voltas e cronometre. Esta contagem vale para o gerador girado à mão do Cap. E3; o E2 não pede rotação.

> **⚠ Antes de começar:** quem conta e quem cronometra ficam **fora do alcance** da manivela e das partes que giram [OSHA, 2002]. Óculos em todo mundo que estiver perto.

1. Marque a manivela com um pedaço de fita colorida.
2. Uma pessoa gira num ritmo que consiga manter.
3. Outra pessoa cronometra um tempo e conta quantas vezes a marca passa por um ponto fixo. Anote **as voltas e os segundos**.
4. Conta:

> **rpm = voltas contadas × 60 ÷ segundos cronometrados**

Por que × 60: um minuto tem 60 segundos. Exemplo de conta: 30 voltas em 30 segundos dão 30 × 60 ÷ 30 = **60 rpm**, o ritmo usado no estudo de manivela da seção 7 [Jansen & Slob, 2003].

Se repetir a contagem, anote cada tentativa na ficha.

### 6.5 Teste da Lei de Lenz

Sem multímetro: é a prova, com as mãos, da seção 3.3. Vale para o gerador girado à mão (Cap. E3); o gerador de bancada (E2) é girado por sopro.

> **⚠ Antes do passo 1.** Óculos de segurança (seção 4.4). Gerador **preso na base**, não seguro na mão [OSHA, 2002]. Mãos e roupa longe das partes que giram, exceto a mão na manivela.

1. Gire o gerador com a saída **aberta** (nada ligado). Preste atenção no esforço.
2. Pare. Ligue a carga indicada pelo capítulo do seu gerador.
3. Gire de novo, no mesmo ritmo.
4. Anote na ficha: ficou **mais pesado**? (sim / não / não deu para perceber).

---

## 7. Quanto uma pessoa consegue produzir

O estudo mais útil que encontramos foi feito na Universidade Técnica de Delft, na Holanda [Jansen & Slob, 2003]:

- 8 homens saudáveis, de 19 a 26 anos, giraram uma manivela de 175 mm com uma só mão, a 60 rpm;
- a potência que conseguiram **manter** foi de **54 W em média** (desvio-padrão de 14 W);
- a potência **máxima, por pouco tempo**, foi de 126 W em média;
- os autores **estimam** que **31 W** seriam sustentáveis por 95 % da população.

**Cuidados:** a amostra é de **homens jovens**, e a extensão para "a população" é dos autores. São **watts do braço** (mecânicos), medidos na manivela, não eletricidade. **Nenhuma fonte que lemos mediu quanto um gerador caseiro como os desta parte converte em eletricidade**, por isso esta cartilha não promete número de potência elétrica. Um LED vermelho consome cerca de 0,02 W (seção 6.3); nenhuma fonte diz onde, entre isso e os 31 a 54 W do braço, ficam os geradores desta parte.

---

## 8. Ficha de registro

Copie ou imprima e preencha à mão. Use uma ficha para cada gerador e cada dia de teste.

**Dados do gerador**

| Item | Anotação |
|---|---|
| Capítulo seguido (E2 ou E3) | |
| Data | |
| Quem montou | |
| Quem mediu | |
| Multímetro usado (marca; é true-RMS? sim/não) | |
| Peças principais (como o capítulo pediu; anote o que você usou de fato) | |
| Resistência medida da bobina ou das bobinas (Ω), gerador parado | |
| Comprimento de fio estimado pela resistência (m), se o capítulo pedir | |
| Carga usada (LED, lâmpada ou resistor) | |
| Resistência real medida do resistor de carga (Ω), fora do circuito | |
| Potência escrita no resistor de carga (W) | |

**Medições**

| Teste | Tentativa 1 | Tentativa 2 | Tentativa 3 |
|---|---|---|---|
| Voltas contadas (se o capítulo pedir) | | | |
| Segundos cronometrados (se o capítulo pedir) | | | |
| Rotação (rpm) = voltas × 60 ÷ segundos (se o capítulo pedir) | | | |
| Escala do multímetro (CA ou CC) | | | |
| Tensão em vazio (V) | | | |
| Tensão com carga (V) | | | |
| Potência no resistor P = V² ÷ R (W) | | | |
| Conferência: potência escrita ≥ 2 × P em vazio? (sim/não) | | | |
| Só E3: manivela mais pesada com carga? (sim/não/não deu para perceber) | | | |
| LED ou lâmpada acendeu? (sim/fraco/piscando/não) | | | |

**Observações** (cheiro, aquecimento, ruído, peça frouxa, o que mudou desde o último teste):

| |
|---|
| |
| |
| |

---

## 9. Quando procurar ajuda

> **Em qualquer situação com risco de morte, de sequela ou de sofrimento intenso, ligue 192 (SAMU).** A ligação é gratuita, de telefone fixo ou celular, e o serviço funciona 24 horas por dia, 7 dias por semana [Ministério da Saúde, s.d.].

### 9.1 Números

| Serviço | Número | Para quê |
|---|---|---|
| **SAMU** | **192** | Emergência médica [Ministério da Saúde, s.d.]. |
| **Corpo de Bombeiros** | **193** | Fogo, fumaça, contato com fio de alta tensão. Código nacional do Corpo de Bombeiros [Anatel, 2004]. Gratuito em todo o país [Governo do Paraná, s.d.; SAMU-SP, 2022]. |
| **CIATox do seu estado** | Lista oficial por estado no site do Ministério da Saúde | Intoxicação por produto químico. Em Santa Catarina: **0800 643 5252**, ligação gratuita, 24 horas [Ministério da Saúde, 2025; Governo de SC, 2025]. |
| **Disque-Intoxicação** | **0800 722 6001** | Serviço da Anvisa indicado pelo governo federal para intoxicações [Ministério da Justiça, 2025]. |

O CIATox é o **Centro de Informação e Assistência Toxicológica**. Anote antes o número do CIATox do seu estado, tirado da lista do Ministério da Saúde: https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/a/animais-peconhentos/ciatox

### 9.2 O que fazer em cada caso

**Ímã engolido, ou suspeita.** Procure atendimento médico **já**. Não espere aparecer sintoma [SBP, 2022; BAG, 2025]. Mesmo um ímã só é urgência (seção 4.2).

**Cisco, lasca ou partícula no olho** [UFV, 2022; SAMU-SP, 2022]:

1. Peça para a pessoa **piscar** várias vezes. Às vezes a própria lágrima tira a partícula.
2. Se doer ou a partícula não sair, **lave o olho com água corrente e limpa**, **sem esfregar** e sem forçar a saída.
3. Se a partícula continuar lá, a pessoa fecha o olho; cubra com gaze ou pano limpo, **sem apertar o olho**, e leve **imediatamente** ao atendimento médico.
4. **Não coce e não esfregue** o olho.
5. **Se houver um objeto cravado no olho, ou em qualquer parte do corpo, nunca o retire** [SAMU-SP, 2022].

**Queimadura pequena** (por exemplo, encostou num resistor quente) [OMS, Queimaduras, 2026; Ministério da Saúde/BVS, 2004; SAMU-SP, 2022]:

1. Ponha a parte queimada **debaixo de água corrente fria, não gelada**, em jato suave, por **cerca de 20 minutos** [OMS, Queimaduras, 2026].
2. Tire anéis, relógio e roupa da região, **se não estiverem grudados** na pele.
3. Cubra com **pano limpo**.
4. **Não faça:** não fure bolhas; não use gelo; não passe nada na queimadura, nem manteiga, pó de café, creme dental ou qualquer outro produto.
5. **Ligue 192** se houver bolhas numa área maior que 10 mãos da própria pessoa queimada (a mão dela é cerca de 1 % do corpo), ou queimadura no rosto, ou em volta do pescoço, do peito, dos braços ou das pernas [SAMU-SP, 2022].
6. Se for **só vermelhidão dolorosa**, fora das mãos, dos pés, do rosto, do peito, da região genital e do pescoço, leve à unidade de saúde mais próxima. Se atingiu um desses lugares, ligue 192 [SAMU-SP, 2022].
7. **Queimadura por choque elétrico vai sempre para a unidade de saúde, mesmo pequena** [SAMU-SP, 2022].

*Nota: o Ministério da Saúde e o SAMU de São Paulo falam em cerca de 10 minutos de água fria [Ministério da Saúde/BVS, 2004; SAMU-SP, 2022]. Esta cartilha usa o tempo mais longo, da OMS, o mesmo da Parte de Água.*

**Corte** (estilete, borda de chapa) [SAMU-SP, 2022]:

- **Sangrando:** não lave o local que está sangrando. Cubra com **pano limpo e aperte**, e leve para a unidade de saúde. Se não parar, aperte de novo **por cima do mesmo pano**, sem tirá-lo. Se não parar depois de comprimir duas vezes, **ligue 192** e mantenha a compressão.
- **Ferimento sem sangramento forte:** lave com **água** e cubra com **pano limpo**. Não passe produtos nem pomadas.

---

## 10. Limitações

**Desta parte como um todo:**

- **Ninguém construiu nem testou** os geradores desta parte, e o texto não teve revisão técnica. Os seus resultados podem ser diferentes dos números das fontes. Anote-os na ficha (seção 8).
- **Não há número de potência elétrica** para nenhum dos dois geradores. Nenhuma fonte que lemos mediu isso (seção 7).
- **Gerador manual não guarda energia.** A carga só funciona enquanto você gira. Ligar gerador em bateria não é ensinado: Cap. E4, seção 8.1.

**Da medição:**

- O multímetro comum **mede mal** a saída CA de um gerador manual, por dois motivos com fonte: onda irregular [Fluke, 2019] e frequência muito baixa [Cornell, 2015]. Esta cartilha ainda **não documenta** a faixa de frequência que a escala CA de multímetros baratos aceita.
- A conta de comprimento do fio pela resistência (seção 5.2) vale para fio **AWG 32 a 20 °C**. Em outra temperatura, ou em outra bitola, o número muda.
- A **conferência de potência** (seção 6.3) usa uma tensão que o multímetro comum pode medir abaixo do real. O manual não documenta uma margem que cubra esse erro; o critério de parar pelo calor continua valendo.
- A contagem de rpm à mão depende de quem conta. O manual não tem fonte para dizer **quanto tempo** cronometrar nem **quantas repetições** fazer.
- Esta cartilha não ensina a medir **corrente** com o multímetro.

**Da segurança:**

- **Idade mínima** para uma criança participar: não encontramos fonte. Siga a regra de supervisão por adulto (seção 4.2).
- **Distância segura entre um marca-passo e os discos do Cap. E2 ou o motor do Cap. E3:** não documentada. A tabela do órgão suíço não traz essas peças (seção 4.3).
- **Equivalência brasileira dos óculos de segurança** (Certificado de Aprovação, NR-6): não lida. A regra da seção 4.4 vem da norma dos EUA.
- O 0800 do Disque-Intoxicação foi conferido numa nota do Ministério da Justiça, não numa página da Anvisa. Esta cartilha **não afirma** horário nem cobertura nacional para esse número; use também o CIATox do seu estado.
- O número 193 foi conferido no ato da Anatel que distribui os códigos, lido numa reprodução do texto de 2004 (não no Diário Oficial). A gratuidade vem de fonte estadual (Paraná) e do manual do SAMU de São Paulo; a regra federal está no Cap. R1, seção 8.

---

## 11. Fontes

Formato: autor; instituição; título; data; endereço. Entre parênteses, como foi lida: **verificada** (lemos a fonte) ou **verificada, cópia arquivada** (lemos uma cópia guardada por terceiro).

**Princípio físico**

- U.S. Navy, Naval Education and Training Professional Development and Technology Center. *Navy Electricity and Electronics Training Series* (NEETS), set. 1998. Domínio público (obra do governo dos EUA; "Distribution Statement A: approved for public release"). Lidas as cópias do Internet Archive, https://archive.org/details/NEETSModule01 , https://archive.org/details/NEETSModule02 e https://archive.org/details/NEETSModule05 (verificada):
    - Módulo 1, *Introduction to Matter, Energy, and Direct Current* (NAVEDTRA 14173), cap. 3: potência (p. 3-12 a 3-14) e resistência interna da fonte (p. 3-45). — **[NEETS 1, 1998]**
    - Módulo 2, *Introduction to Alternating Current and Transformers* (NAVEDTRA 14174), cap. 1: tensão alternada gerada por giro contínuo; valor de pico. — **[NEETS 2, 1998]**
    - Módulo 5, *Introduction to Generators and Motors* (NAVEDTRA 14177), cap. 1: de que depende a tensão gerada; tensões das espiras que se somam; reação do gerador à corrente. — **[NEETS 5, 1998]**
- GREF — Grupo de Reelaboração do Ensino de Física, Universidade de São Paulo. *Leituras de Física — Eletromagnetismo*, leitura 21, "Dínamo de bicicleta". s.d. https://fep.if.usp.br/~profis/arquivo/gref/eletro21-4.pdf (verificada) — **[GREF/USP, s.d.]**
- Bowers, B.; Dwyer, R. Cornell University, Grass Roots GK-12 (NSF, bolsa 1045513). *Turning on the Lights!* Versão de 25 jul. 2013, revisada em 15 jul. 2015. https://confluence.cornell.edu/download/attachments/172918600/Turning%20on%20the%20Lights.pdf?api=v2 . Sem licença declarada: citado só como fato. (verificada) — **[Cornell, 2015]**
- Hein, M. Texas Instruments. *How to Spin Your Stepper Motor More Efficiently*, partes 1 (SSZTCR0) e 2 (SSZTCP1). maio 2015. https://www.ti.com/lit/pdf/ssztcr0 e https://www.ti.com/lit/pdf/ssztcp1 (verificada) — **[Hein/Texas Instruments, 2015]**

**Medição e unidades**

- Fluke Corporation. *How to Measure DC Voltage with a Digital Multimeter* (14 out. 2020); *How to Measure AC Voltage with a Digital Multimeter* (15 out. 2020); *How to Measure Resistance with a Digital Multimeter* (14 out. 2020). https://www.fluke.com/en-us/learn/blog/digital-multimeters/ (verificada) — **[Fluke, 2020]**
- Fluke Corporation. *What is true-RMS?* (17 jul. 2019), https://www.fluke.com/en-us/learn/blog/electrical/what-is-true-rms ; *Guide to Digital Multimeter Safety* (13 dez. 2019), https://www.fluke.com/en-us/learn/blog/safety/multimeter-guide (verificada; o guia de segurança foi relido em 25 nov. 2026) — **[Fluke, 2019]**
- Thompson, A.; Taylor, B. N. National Institute of Standards and Technology. *Guide for the Use of the International System of Units (SI)*, NIST SP 811. 2008. https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication811e2008.pdf (verificada) — **[NIST, 2008]**
- National Bureau of Standards (hoje NIST). *Copper Wire Tables*, NBS Handbook 100. 1966. https://nvlpubs.nist.gov/nistpubs/Legacy/hb/nbshandbook100.pdf (verificada) — **[NBS, 1966]**

**Componentes e potência**

- Broadcom (Avago). *Application Note 1005 — Operational Considerations for LED Lamps and Display Devices* (AV02-0871EN). 22 jul. 2010. https://docs.broadcom.com/doc/AV02-0871EN (verificada) — **[Broadcom, 2010]**
- Vishay. *Resistors FAQ*. s.d. https://www.vishay.com/en/landingpage/rifaq/ (verificada) — **[Vishay, s.d.]**
- Vishay. *General Information* (resistores de filme), doc. 20103. 20 fev. 2003. https://www.vishay.com/docs/20103/geninfo.pdf (verificada) — **[Vishay, 2003]**
- Kingbright. *WP7113ID — T-1 3/4 (5mm) Solid State Lamp*, Spec. DSAF0012, Rev. V.14A. 2026. https://www.kingbrightusa.com/images/catalog/SPEC/WP7113ID.pdf (verificada; a polaridade das pernas está no desenho, não no texto) — **[Kingbright, 2026]**

**Potência humana**

- Jansen, A.; Slob, P. Delft University of Technology. *Human Power; Comfortable One-Hand Cranking*. ICED 03, Estocolmo, 19–21 ago. 2003. https://www.designsociety.org/download-publication/23972/human_power_comfortable_one-hand_cranking (verificada) — **[Jansen & Slob, 2003]**

**Segurança**

- Sociedade Brasileira de Pediatria, Departamento Científico de Gastroenterologia. *Ingestão de Corpos Estranhos*. 2022. https://www.sbp.com.br/fileadmin/user_upload/Manual_Ingestao_de_Corpos_Estranhos_versao_site.pdf (verificada) — **[SBP, 2022]**
- U.S. Consumer Product Safety Commission. Comunicado 22-219. 7 set. 2022. https://www.cpsc.gov/Newsroom/News-Releases/2022/CPSC-Approves-New-Federal-Safety-Standard-for-Magnets-to-Prevent-Deaths-and-Serious-Injuries-from-High-Powered-Magnet-Ingestion (verificada) — **[CPSC, 2022]**
- Bundesamt für Gesundheit (BAG/FOPH), Suíça. *Magnets* (fact sheet). 1 maio 2025. https://www.bag.admin.ch/dam/en/sd-web/v8XQEESvnPtg/Fact%20sheet%20magnets.pdf (verificada) — **[BAG, 2025]**
- Dura Magnetics. *Neodymium Magnet Safety and Handling Considerations*. s.d. https://www.duramag.com/techtalk/neodymium-magnets/neodymium-magnet-safety-and-handling . Consultada em 25 nov. 2026. (verificada, fabricante) — **[Dura Magnetics, s.d.]**
- De Brabandere, S. Science Buddies. *Shed Light on Electric Generators: Do More Coils Generate More Electricity?* (Elec_p078). Última edição 22 nov. 2023. Lida pela cópia do Internet Archive de 29 mar. 2024: https://web.archive.org/web/20240329141330/https://www.sciencebuddies.org/science-fair-projects/project-ideas/Elec_p078/electricity-electronics/electric-generators-do-more-coils-generate-more-electricity (verificada, cópia arquivada) — **[Science Buddies, 2023]**
- U.S. Occupational Safety and Health Administration. *29 CFR 1910.133 — Eye and face protection*. https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.133 (verificada) — **[OSHA, 1910.133]**
- OSHA. *Hand and Power Tools* (OSHA 3080). 2002 (revisada). https://www.osha.gov/sites/default/files/publications/osha3080.pdf (verificada) — **[OSHA, 2002]**

**Emergência e primeiros socorros**

- Ministério da Saúde. *SAMU 192*. s.d. (rodapé ©2025). https://www.gov.br/saude/pt-br/composicao/saes/samu-192 (verificada) — **[Ministério da Saúde, s.d.]**
- Governo do Estado do Paraná. *Acionar Corpo de Bombeiros — 193*. s.d. https://www.parana.pr.gov.br/servicos/Seguranca/Bombeiros/Acionar-Corpo-de-Bombeiros-193-0A30a4rk (verificada) — **[Governo do Paraná, s.d.]**
- Anatel. *Ato nº 43.151, de 15 de março de 2004* (designa os códigos de acesso aos serviços de utilidade pública; Anexo, "Serviços Públicos de Emergência": 193, Corpo de Bombeiros). DOU 17/3/2004. Lido em reprodução: https://www.normasbrasil.com.br/norma/ato-43151-2004_615.html (DOU não conferido); a mesma obra é [ANATEL-43151] no Cap. R1 — **[Anatel, 2004]**
- Lopes, C. O. Prefeitura de São Paulo, SMS, SAMU-192. *Manual de Primeiros Socorros para Leigos*. 2022. https://prefeitura.sp.gov.br/documents/d/saude/manual_primeiros_socorros_para_leigos-pdf (verificada) — **[SAMU-SP, 2022]**
- OMS. *Burns* (fact sheet). 21 out. 2026. https://www.who.int/news-room/fact-sheets/detail/burns — **[OMS, Queimaduras, 2026]**
- Ministério da Saúde, Biblioteca Virtual em Saúde. *Dicas em Saúde: Queimaduras*. maio 2004. https://bvsms.saude.gov.br/bvs/dicas/54queimaduras.html (verificada) — **[Ministério da Saúde/BVS, 2004]**
- Universidade Federal de Viçosa, Segurança do Trabalho. *DDS-13: Primeiros socorros para os olhos*. jan. 2022. https://www.segurancadotrabalho.ufv.br/wp-content/uploads/2022/01/dss13_primeiros-socorros-para-os-olhos.pdf (verificada) — **[UFV, 2022]**
- Ministério da Saúde. *CIATox* (lista de centros por estado). Publicada em 15 dez. 2023, atualizada em 13 jun. 2025. https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/a/animais-peconhentos/ciatox (verificada) — **[Ministério da Saúde, 2025]**
- Governo de Santa Catarina, DIVE/SUV. *Alerta nº 0008/2025*. 2 out. 2025. https://lacen.saude.sc.gov.br/arquivos/NA_0008_2025-DIVE_SUV.pdf (verificada) — **[Governo de SC, 2025]**
- Ministério da Justiça e Segurança Pública. *Nota oficial: Governo Federal estabelece protocolo de ação diante de intoxicações por metanol*. 29 set. 2025. https://www.gov.br/mj/pt-br/assuntos/noticias/nota-oficial-2014-governo-federal-estabelece-protocolo-de-acao-diante-de-intoxicacoes-por-metanol (verificada) — **[Ministério da Justiça, 2025]**

---

*Nota de direitos: todo o texto deste capítulo é original. Fatos, fórmulas e números foram tirados das fontes acima e explicados com palavras nossas. Nenhum trecho, tabela ou figura das fontes foi copiado ou traduzido.*

---

## Registro editorial v0.3

*Seção interna. Não vai para o leitor.*

**Data:** 2026-11-25 · **Base:** v0.2 (`rascunhos/01-gerador-manual-v0.2.md`), seções 3, 8 (parte geral), 11 e ficha 11.6 · **Novas fontes:** dossiês `pesquisa/rodada3-base-caminho-A.md` e `pesquisa/rodada3-pendencias.md`.

### Decisões do autor aplicadas

1. Capítulo único dividido; este é o E1 (fundamentos). Padrão de 16 seções adaptado para 11 seções.
2. Nova base do Caminho A (Cornell GK-12) usada aqui só para dados de princípio e de medição (botões B e ω, pico × RMS, 5–15 Hz, alerta do multímetro). A Open University não aparece no E1.
3. Marcas "recomendação editorial", "cálculo nosso" e "dedução nossa" eliminadas. Ficaram só fatos com fonte, requisitos em linguagem simples e contas aritméticas explicadas (rpm, P = V²/R com o exemplo da Broadcom, comprimento de fio pela NBS, potência do LED, 3 voltas/s = 180 rpm).
4. Lítio e carregador USB: fora desta parte; uma frase na seção 1 e na seção 7.
5. Avisos dentro dos passos: borne VΩ (5.1), gerador parado para medir Ω (5.2), resistor quente e conferência de potência antes de ligar (6.2, 6.3), distância da manivela ao contar rpm (6.4).

### Cortado por falta de fonte

- **Legenda das quatro marcas** (fonte / cálculo nosso / dedução nossa / recomendação editorial) e todo o texto marcado como recomendação editorial.
- §1 e §2 da v0.2: "Caminho B é a opção principal", "tende a gerar mais", e a frase sobre "nunca mais achar que energia é de graça".
- §3.2: "quatro diodos formam uma ponte retificadora" (detalhe do E3; sem fonte lida para a frase genérica).
- §3.5: geometria do rotor (50 dentes, 7,2°, 3,6° a 30°), duas fases A/B, "uma ponte por bobina", defasagem entre bobinas (vão para o E3, conforme as fontes desse capítulo).
- §3.6 inteira: motor de brinquedo a 11 500 rpm e engrenagens 80:1 (Wentworth, ano e congresso pendentes) e a frase da Make. Também cortado "usar engrenagens" no botão ω.
- §3.7: "tensão nominal" e "mandril" (não usados no E1); "anodo/catodo" mantido só para LED, agora com fonte (Kingbright).
- §8 (abertura): o quadro da rede passou a regra de escopo desta parte, sustentada por SAMU-SP (choque elétrico) e Fluke (CAT); a frase "o perigo elétrico está na furadeira e no aparelho desmontado" foi cortada.
- §8.1: quadro "Crianças na bancada" (só adulto manuseia, criança gira o Caminho B montado, caixa fechada, contar ímãs). Substituído pela supervisão adulta da Science Buddies e pelas orientações do BAG.
- §8.2: "aplique a mesma cautela" ao motor de passo (vai para Limitações).
- §8.3: espaçador de papelão/madeira entre ímãs; "momento de maior risco é aproximar o ímã do prego" (do Caminho A antigo).
- §8.4: "sem ímã com furo, faça o Caminho B" e a proibição de colar o ímã (contradita pela Science Buddies, que manda colar para giro rápido; o E2 decide).
- §8.5: "cabelo comprido: prenda"; "ninguém dentro do raio da manivela" virou "fora do alcance" com OSHA 3080; regra da furadeira elétrica e ponta do prego vão para os capítulos de montagem.
- §8.6 (esmalte), §8.7 (capacitor), §8.12 (ferro de solda), §8.13 (desmontar impressora): não entram no E1; pertencem ao E2 ou E3.
- §8.9 inteira (bateria de lítio): removida desta parte (decisão 4).
- §8.10 (quando parar): cortados "você está cansado", "a manivela travou = curto", "> 30 V com 1N5819", "recolher pedaços com fita adesiva grossa". Mantidos como requisitos simples: ímã trincado ou fora do lugar, ingestão, calor/cheiro/fumaça, peça que raspa ou ficou frouxa.
- §8.11: "levar um ímã igual ou a embalagem"; conduta para "dedo preso com deformação"; conduta para "líquido do capacitor" e "bateria com fumaça" (sem fonte; vão para Limitações). Ordem "apertar e depois lavar" do corte (leitura nossa) não usada: o texto separa "sangrando" e "sem sangramento forte", como a fonte.
- §11.1: fator 1,6 para medir sem capacitor; capacitor de 63 V; leitura em CC na saída das pontes (E3).
- §11.2: "escolha o resistor pela conta usando o passo 18 da seção 9.2".
- §11.3: exemplos 5 V/100 Ω → 0,25 W → 1/2 W e 15 V/100 Ω → 2,25 W → 5 W (valores sem fonte); substituídos pelo exemplo da Broadcom (70 Ω, 42 mA).
- §11.4: tempo de 30 s, "repita três vezes e tire a média", exemplo 40 voltas/30 s; referência de 150 rpm da Wentworth.
- §11.6 (ficha): campos de série/paralelo, capacitor, diodos, diâmetro do eixo, número de fios do motor; linha "voltas em 30 s × 2".
- §15.2: tabela inteira de cargas. Coluna de classificação editorial (Folgado / Possível / No limite / Impossível) e linhas do LED branco, rádio Sony e eletrodomésticos cortadas por falta de fonte; linhas da porta USB e do carregador de celular retiradas por tamanho e por coerência com a decisão 4 (têm fonte: USB-IF 2010 e Apple 2008).
- §15.1: "dezenas de watts de esforço viram poucos watts de eletricidade" (recomendação editorial).
- Referência à faixa de frequência da escala CA (sem fonte; vai para Limitações).
- Fontes da v0.2 retiradas da lista do E1 por não serem citadas aqui: USB-IF, Apple, Open University, Oriental Motor, AN907, Jones/Iowa, RepRap, REUK, Make, Lin, onsemi, 1N5819, TDK, Nichicon, Chemi-Con, Everlight, Sony ICF-28, Roadrunner, NFPA, CPSC 21-065, CBMPR 2025, Wentworth.

### Pontos para conferência

- Polaridade do LED: vem do **desenho** da ficha Kingbright (perna "Cathode" mais curta), não de frase do texto. A frase "se as pernas foram cortadas, o comprimento não serve mais" é consequência direta, mantida no glossário.
- "Gerador parado = circuito desligado" (5.2) junta Fluke (medir resistência com o circuito desligado) e Texas Instruments (a tensão só existe com o eixo girando).
- 193: fonte estadual (PR) + SAMU-SP; sem página federal.
- 0800 722 6001: fonte do Ministério da Justiça; o texto não afirma horário nem cobertura.
- Definição de RMS (5.4): o capítulo só diz que é o valor que a escala CA tenta mostrar e que é menor que o pico nos dados da Cornell; não dá a relação matemática, que não foi lida em fonte desta rodada.
- Kingbright WP7113ID: o dossiê rodada2 data a revisão V.14A em 08 jan. 2026 e o rodada3 em 01/08/2026 (provável formato EUA). A bibliografia traz só o ano.

### Correções do editor-chefe após revisão (2026-11-25)

Arquivo sobrescrito (v0.3 ainda não publicada). Fontes relidas nesta passada: OpenStax 21.2 (curl), Fluke *Guide to Digital Multimeter Safety* (curl), Dura Magnetics (cópia baixada pela revisão do E2), SBP 2022 e GREF (cópias da revisão do E1), SAMU-SP 2022 (pdftotext da rodada 3).

**Altas**
- 6.2: a queda de tensão com carga deixou de ser atribuída à TI (que trata do motor acionado). Agora vem de OpenStax 21.2: V = fem − I·r, válido para "qualquer fonte de tensão"; tensão nos terminais = fem só sem corrente.
- 6.3: quadro "⚠ Antes de começar" dentro da conferência: leitura pode estar até 40 % abaixo [Fluke, 2019], a conta não garante o resistor, critério de parar pelo calor repetido. Limitação nova na seção 10. Nenhum fator de correção inventado.

**Médias**
- 6.3: cortado o parágrafo "Por que a folga" (ligação Broadcom ↔ Vishay 70 °C era inferência); a regra do dobro ficou como dado do fabricante. Exemplo Broadcom reduzido a uma conta.
- 4.4: Dura Magnetics relida e marcada "verificada, fabricante" (consulta 25 nov. 2026); "quebrar um dedo" mantido (está na página). Regra do pó reescrita como aviso do fabricante + requisito ("este manual não ensina a furar, lixar nem cortar ímã"); cortado "o ímã pode se estilhaçar" ao furar.
- 9.1/9.2: "pilha, bateria" saiu da linha do CIATox. Não foi acrescentada a linha de bateria engolida (baterias estão fora desta parte; opção prevista pela revisão). Queimadura reescrita conforme SAMU-SP p. 53: ligar 192 com bolhas > 10 % (mão da pessoa = 1 %) ou queimadura no rosto ou em volta de pescoço, tórax, braços, pernas; só vermelhidão fora de mãos/pés/rosto/tórax/genital/pescoço → unidade de saúde; senão 192. (A sugestão "nos demais casos, procure atendimento" foi ajustada: a fonte diz "senão aguarde o SAMU".)
- 4.3: "10 cm bastam" cortado; dimensões reais da tabela BAG (5 mm; 25 × 25 × 13 mm; 51 × 51 × 25 mm). Requisito novo: marca-passo/CDI não manuseia ímãs nem gira geradores sem falar com o cardiologista. Limitação: distância para os discos do E2 e o motor do E3 não documentada.
- 3.1: frase de Faraday reescrita com estrutura própria (era quase literal do GREF).
- 4.2: acrescentado "mesmo um ímã só, no esôfago ou estômago, retirada urgente" (SBP, tabela de ímãs); "estão entre os mais perigosos" trocado pela formulação da SBP.
- 3.3/6.5: instrução de girar tirada da 3.3 (agora remete à 6.5); 6.5 ganhou quadro de aviso antes do passo 1 e diz que vale para o E3; campo da ficha marcado "Só E3".

**Baixas**
- 6.4: contagem de rpm declarada só para o E3; "ou o cata-vento" cortado; exemplo da furadeira da Cornell trocado por conta trivial (30 voltas/30 s = 60 rpm, o ritmo de Jansen & Slob); marcador rad/s cortado. Ficha: rpm "se o capítulo pedir".
- 4.1: regra 1 reescrita (gerador, motor e circuito nunca na tomada; ferramenta de furar segue 4.4); frase CAT II cortada.
- Seção 11: Fluke 2019 "relida em 25 nov. 2026"; aviso do selo menciona cópias arquivadas; Dura verificada; OpenStax 21.2 acrescentada; Vishay 1N4007 retirada (não é mais citada).
- 3.2/3.6/6.3: cortados corrente reversa do 1N4007, peso do AWG 32/28; "mediu" → "indica"; LED identificado como WP7113ID, com aviso de que outros LEDs variam.
- Remissões: padronizadas por número nos três capítulos e conferidas (ver índice).

**Coerência com o E2 (não estava na revisão do E1)**
- 3.4: botão B deixou de afirmar "2 ímãs = 1,82 V; 4 ímãs = 3,48 V; quase dobrou" (a Cornell não rotula os exemplos); botão N agora diz que é a expectativa do gabarito do professor, com os três motivos da fonte. Mesma redação do E2.
- Chave de citação da Cornell unificada como [Cornell, 2015] nos três capítulos; [OSHA, 1910.133] e [Ministério da Saúde/BVS, 2004] idem.

**Cortes de tamanho:** exemplo de comprimento de fio reduzido (o procedimento completo fica no E2, passo 8); seção 7 condensada (cortados reteste de 146 W e a faixa "40 a 68 W", que era leitura nossa do desvio-padrão); bullet "engrenagens e polias" (fora do escopo do E1); nota do multímetro de ponteiro; "Polaridade" do glossário; frase "Desconfie de quem prometer...".

**Também cortado nesta passada:** limitação "fogo de bateria e líquido de capacitor" (baterias e capacitor estão fora desta parte).

### v0.2 — decisões do autor 2026-12-02

- **D5, queimadura (9.2, passo 1):** água corrente fria, não gelada, por **cerca de 20 minutos** [OMS, Queimaduras, 2026], antes ~10 min. A OMS passou a abrir a lista de fontes do bloco. Os ~10 min do MS/BVS 2004 e do SAMU-SP 2022 (dossiê `pesquisa/rodada3-pendencias.md`) foram para nota logo após o passo 7. Trecho da OMS usado (dossiê `pesquisa/02-rodada2-enchente-agua-fumaca.md`): "approximately 20 minutes is commonly advised for smaller burns where this can be done safely". Referência OMS acrescentada às Fontes com a mesma chave e o mesmo endereço do Cap. A2. Alinha E1 com A1 e A2 e fecha a pendência do `A-INDICE.md`.
- Conferidos E2 e E3: nenhum tempo de resfriamento de queimadura; o E3 remete ao E1, seção 9, sem número. Nada a alinhar.

### Decisões do autor 2026-12-05

Decisões da lista do `editorial/R-INDICE.md`, seção 5 (ver "DECISÕES DO AUTOR (2026-12-05)" no fim daquele arquivo).

Parte de Comunicação (`editorial/R-INDICE.md`, decisão 4 e remissões inversas):

- **Seção 1 e 15:** "capítulo de baterias" virou "capítulo de baterias, previsto" (registrado como E4 no `PLANO-PARTES.md`); a seção 1 remete ao Cap. R1, Parte 7, e ao Cap. R2, Parte 2, para poupar a carga do celular e do rádio.
- **Contagem:** 5.311 → **5.333**.

**Ajuste do editor 2026-12-05: remissão ao E4.** Seções 1 e 15: "capítulo de baterias, previsto" virou "Cap. E4, seção 8.1" (o E4 proíbe ligar gerador caseiro em bateria). Contagem: 5.333 → **5.328**.

### Rodada de pendências 2026-12-06

- **193 com fonte federal: RESOLVIDO.** Ato Anatel nº 43.151/2004, Anexo, "Serviços Públicos de Emergência": 193 = Corpo de Bombeiros (lido na reprodução NormasBrasil em 2026-12-06; é a mesma reprodução LegisWeb usada no R1 como [ANATEL-43151]; DOU de 17/3/2004 não conferido, in.gov.br barra robô). O ato não fala de gratuidade: "gratuito" segue com PR e SAMU-SP, e a seção 10 remete ao R1, seção 8 (RGST, arts. 125 e 143). Tabela 9.1, seção 10 e Fontes ajustadas; nova chave **[Anatel, 2004]** (no estilo autor-ano deste capítulo).
- **CPSC 2022 (26 600): RESOLVIDO.** Comunicado 22-219 (7/9/2022) aberto no site da CPSC em 2026-12-06: "CPSC estimates 26,600 magnet ingestions were treated in hospital ERs from 2010 through 2021"; "CPSC is aware of seven deaths", das quais duas fora dos EUA. Seção 4: "registra 7 mortes" virou "sabe de 7 mortes, duas fora dos EUA".
- Contagem: 5.328 → **5.366**.

### Troca da OpenStax, 2026-12-07

A *College Physics 2e* da OpenStax (CC BY-NC-SA, com veto a uso em IA) saiu do texto e da seção 11. Entrou a série NEETS da Marinha dos EUA (1998, domínio público), módulos 1, 2 e 5, lida no Internet Archive. Faraday e Lenz ficam só com o GREF/USP, que já os trazia.

- **3.4 reescrita.** A NEETS não traz a fórmula fem₀ = N · A · B · ω nem a regra "dobrar o botão dobra a tensão". Saíram a fórmula e a coluna "No caso ideal". Os quatro botões ficaram, com os fatores da NEETS 5 (campo, velocidade, comprimento de fio, ângulo). O botão A ficou marcado como raciocínio desta cartilha. "Fem" e "pico" passaram a ser definidos no início da 3.4.
- **3.3:** acrescentado que mais corrente pede mais força no giro (NEETS 5, reação do gerador).
- **6.2 e 6.3:** V = fem − I × r, P = V × I e P = V² ÷ R conferidos na NEETS 1, p. 3-12 a 3-14 e 3-45. Saiu "essa forma só vale para resistores", que a nova fonte não diz.
- E2, seção 3.3, e E3, seções 11.2, 11.3 e 15, ajustados junto.
