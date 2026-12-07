# Gerador com motor de passo (Caminho B)

**Parte: Energia e eletricidade · Capítulo E3**
Selo: **Documentado** · Versão: **v0.3** · Data: **2026-11-25**

> **O que quer dizer o selo "Documentado".** Tudo o que este capítulo afirma vem de fontes publicadas: fabricantes, universidades e órgãos públicos. **Ninguém da equipe construiu nem testou este gerador, e nenhum técnico revisou o projeto.** Onde não achamos fonte, não inventamos: dizemos o que a peça ou o passo **precisa cumprir** e registramos a lacuna na seção 15 ("Limitações"). A lista completa de fontes está na seção 16.
>
> **Antes de começar:** este capítulo supõe que você leu o **Cap. E1, "Princípios e medição"**. Lá estão a ideia de indução, os quatro "botões" do gerador, o uso do multímetro, a conta de potência, a ficha de registro e as regras gerais de segurança.

---

## 1. Título e objetivo

**Gerador com motor de passo: tirar eletricidade de um motor de passo reaproveitado, girado à mão.**

Neste capítulo você vai:

- reconhecer um motor de passo e descobrir, com o multímetro, quais fios formam cada bobina dele;
- montar um **retificador**, o circuito que transforma a corrente que vai e volta numa corrente que vai num sentido só;
- acender um LED com a eletricidade que o motor produz;
- medir a tensão que sai, contar a rotação e calcular a potência;
- saber exatamente **o que esta cartilha ainda não documenta** sobre este gerador.

Este gerador é de **baixa tensão**. O gerador, o motor e o circuito nunca vão na tomada (seção 8).

---

## 2. Aplicação prática

O que dá para fazer com este gerador:

- **acender um LED** enquanto você gira o eixo;
- **ver com os próprios olhos** que o motor elétrico e o gerador são a mesma máquina, usada em sentidos opostos;
- **sentir no braço** que a eletricidade custa esforço: o eixo fica mais pesado quando o circuito puxa corrente (ver Cap. E1, seção 3.3);
- **comparar**, com números anotados, como a tensão muda quando você gira mais rápido ou mais devagar.

O que **não** dá para fazer: ligar qualquer aparelho de tomada, carregar celular ou recarregar pilhas e baterias. Recarga de baterias: Cap. E4, Partes 3 e 4; ligar este gerador nelas é proibido (Cap. E4, seção 8.1).

---

## 3. Princípio de funcionamento

### 3.1 Motor também gera

Um ímã em movimento perto de uma bobina produz tensão nas pontas do fio (ver Cap. E1, seção 3.1). Um motor com ímã dentro faz o mesmo quando alguém gira o eixo dele. Num motor de passo medido pela Texas Instruments, a tensão gerada **só existe enquanto o eixo gira** e cresce de forma **praticamente proporcional à velocidade** [Hein/Texas Instruments, 2015]. É o botão "ω" do Cap. E1, seção 3.4. Com corrente passando, a tensão nos fios depende também dessa corrente e da resistência do enrolamento [Hein/Texas Instruments, 2015].

> **Isso não autoriza ligar o motor na tomada ou na fonte do aparelho "para testar"** (seção 8).

### 3.2 O que é um motor de passo

**Motor de passo** é o motor que anda "aos pulinhos", um ângulo fixo de cada vez. Aparelhos velhos, como impressoras e scanners, às vezes têm um: um site de divulgação examinou um motor de passo tirado de impressora [REUK, s.d.b]. Esta cartilha não documenta quais aparelhos têm motor de passo nem onde ele fica; o motor é reconhecido pelo teste da seção 9 (número de fios e "trancos").

Por dentro, o que interessa para gerar eletricidade:

- **O rotor** (a parte que gira, presa ao eixo) tem ímã. No tipo **híbrido**, norte e sul se alternam muitas vezes ao redor do rotor [Oriental Motor, 2021; Oriental Motor, s.d.].
- Outro tipo, o motor **de ímã permanente**, costuma andar passos maiores, de **3,6° a 30°** [Condit & Jones/Microchip, 2004].
- **O estator** (a parte parada, a carcaça) tem as bobinas. Os motores de passo de duas fases têm **duas bobinas independentes**, chamadas **fase A** e **fase B** [Oriental Motor, 2017/2018; Jones/University of Iowa, s.d.].

Cada vez que um polo norte e depois um polo sul passam na frente de uma bobina, a tensão nela troca de sentido. Por isso **cada bobina produz a sua própria corrente alternada** (CA, a corrente que vai e volta; ver Cap. E1, seção 3.2) [Make, 2012; REUK, s.d.a].

### 3.3 Por que uma ponte para cada bobina

Um LED só acende com a corrente passando num sentido. Para isso se usa a **ponte retificadora**: quatro **diodos** (ver Cap. E1, seção 3.2) ligados em quadrado [Vishay, 2020b]. A ponte recebe a corrente que vai e volta e entrega, nos terminais "+" e "−", uma corrente que vai sempre no mesmo sentido.

Como as duas bobinas são fontes separadas, as fontes de divulgação usam **uma ponte para cada bobina** [REUK, s.d.a; Make, 2012]. Este capítulo segue essa ideia, com um cuidado: **as duas pontes ficam separadas, cada uma com o seu LED.** Nenhuma fonte de fabricante ou de universidade que lemos ensina a juntar as saídas das duas pontes numa saída só (seção 15).

### 3.4 E por que não um motor de brinquedo?

Num projeto da Wentworth Institute of Technology (EUA), um motor de brinquedo de 6 V girava a **11 500 rpm**; com a manivela a cerca de **150 rpm**, os autores usaram engrenagens de cerca de **80 para 1** [Slutskiy et al./Wentworth, s.d.]. Fontes de divulgação dizem que o motor de passo gera melhor porque tem muitos polos [Make, 2012], mas **nenhuma fonte que lemos mediu quanto um motor de passo reaproveitado gera girado à mão** (seção 15).

### 3.5 Palavras deste capítulo

As palavras básicas (tensão, corrente, resistência, potência, carga, curto-circuito, LED, anodo, catodo) estão no Cap. E1, seção 3.6. Aqui entram:

| Palavra | O que quer dizer aqui |
|---|---|
| **Tensão reversa máxima** | A maior tensão que o diodo aguenta "ao contrário", escrita na ficha do fabricante. |
| **Queda de tensão** | A parte da tensão que fica "presa" no diodo quando a corrente passa por ele. |
| **Ficha do fabricante** (datasheet) | Documento técnico em que o fabricante publica os limites da peça. |
| **Barra de conectores** | Tira de bornes com parafuso, para ligar fios sem solda. |
| **"OL"** | O que o multímetro mostra quando não há caminho para a corrente (circuito aberto). |

---

## 4. Nível de dificuldade

Não há fonte que classifique a dificuldade deste projeto. Em vez de uma nota, segue o que ele exige de você:

- **usar o multímetro** em resistência e em tensão contínua (ver Cap. E1, seções 5.2 e 5.3);
- **desmontar** um aparelho velho com chave de fenda;
- **ligar quatro diodos do lado certo**, conferindo um por um;
- **resolver sozinho, ou com ajuda, a fixação da manivela no eixo**, porque esta cartilha ainda não documenta como fazer isso (seção 9, Parte 3, e seção 15).

O circuito não exige solda: tudo se liga numa barra de conectores.

---

## 5. Tempo estimado

**Nenhuma fonte que lemos mede o tempo de montagem deste projeto.** Por isso não damos estimativa. O tempo depende de quanto o motor demora para sair do aparelho, da sua prática com o multímetro e de como você vai resolver a manivela.

---

## 6. Materiais

### 6.1 O motor

| Qtd. | Item | O que ele precisa ter | Observação |
|---|---|---|---|
| 1 | Motor de passo | Reaproveitado de aparelho velho. Com **4 ou 6 fios**. Precisa dar "trancos" quando você gira o eixo com os dedos (seção 9, passo 2). | Motores de 5 ou de 8 fios: separe. Este capítulo não ensina a usá-los (seção 9, passo 3). |

### 6.2 Os diodos

Cada ponte usa **4 diodos**; para as duas bobinas, **8**. Para começar por uma bobina só, bastam 4.

**O requisito:** a **tensão reversa máxima** do diodo precisa ficar **acima** da tensão que a bobina produz. Como esta cartilha não tem medição de quanto um motor de passo reaproveitado gera à mão (seção 15), o capítulo usa, entre os dois diodos documentados, o que aguenta mais tensão ao contrário.

| Diodo | Tensão reversa máxima | Queda de tensão por diodo | Uso |
|---|---|---|---|
| **1N4007** (silício) | **1 000 V** [Vishay, 2020a] | Até **1,1 V a 1 A**; típica 0,93 V [Vishay, 2020a; onsemi, 2024] | **Use este.** |
| **1N5819** (Schottky) | **40 V** [Vishay, 2020c] | Até **0,6 V a 1 A** e **0,34 V a 0,1 A** [Vishay, 2020c; onsemi, 2021] | Perde menos, mas nada garante que o seu motor fique abaixo de 40 V. **Não use nesta versão.** |

**Quanto se perde.** Na ponte, a corrente sempre atravessa **dois diodos**. Com o 1N4007 a 1 A, a perda máxima é 2 × 1,1 V = **2,2 V**. Nas correntes pequenas de um LED ela é menor: a curva típica da Vishay mostra cerca de **0,6 V por diodo a 10 mA** [Vishay, 2020a, Fig. 4], e as curvas da Vishay e da onsemi, de **0,75 a 0,8 V a 100 mA** [Vishay, 2020a; onsemi, 2024] (valores típicos lidos em gráfico, não máximos garantidos).

**Ponte pronta.** Também se vende a ponte inteira numa peça só, com os terminais marcados no corpo: dois "~" (entrada da bobina), "+" e "−" (saída). Exemplo documentado: a série W da Vishay, de **50 V a 1 000 V** de tensão reversa conforme o modelo, com queda de até **1,0 V por diodo a 1 A** [Vishay, 2020b]. O requisito é o mesmo: use a de 1 000 V (W10G) ou outra com a mesma tensão reversa, conferida na ficha do fabricante.

### 6.3 Carga e ligação

| Qtd. | Item | Especificação |
|---|---|---|
| 1 por ponte | LED vermelho de 5 mm | No modelo WP7113ID: **1,9 V típica e 2,3 V máxima a 10 mA**; corrente contínua máxima **30 mA** [Kingbright, 2026]. Branco e azul da mesma linha pedem cerca de **3,3 V a 20 mA** [Kingbright, 2023; Kingbright, 2025]. |
| 1 por LED | Resistor do LED | **Escolha depois de medir** (seção 9, passo 17). Cada LED precisa de algo que limite a corrente, em geral um resistor em série [Broadcom, 2010; Everlight, 2021]. |
| 1 | Resistor de carga | **Escolha depois de medir**, pelo critério da seção 11.2. Serve para medir a potência. |
| 1 | Barra de conectores com parafuso | 5 bornes por ponte (seção 9, passo 13). |
| — | Fio flexível fino | Para ligar a ponte ao LED. |
| 1 | Base firme (tábua) e fixação do motor e da manivela | Só os requisitos da seção 9, Parte 3. **Esta cartilha ainda não documenta como fazer** (seção 15). |

Não há capacitor neste capítulo. Fontes de divulgação usam um na saída [REUK, s.d.a], mas não achamos fonte confiável para escolher o valor (seção 15).

---

## 7. Ferramentas e alternativas

| Ferramenta | Para quê | Alternativa |
|---|---|---|
| **Óculos de segurança com proteção lateral** | Olhos na desmontagem e no giro. Quem usa óculos de grau precisa de protetor por cima ou com grau embutido [OSHA, 1910.133]. | Não há. |
| **Luvas de trabalho** | Proteção (EPI) ao usar ferramentas manuais [OSHA, 2002] | — |
| **Multímetro digital** | Achar as bobinas e medir a tensão | Para as bobinas, o teste do eixo pesado (passo 7). Para medir, nenhuma. |
| Chaves de fenda e Phillips pequenas | Desmontar; apertar a barra de conectores | — |
| Alicates de corte e de bico | Cortar e dobrar fios e pernas | Estilete, cortando para longe do corpo |
| Etiquetas ou fita crepe e caneta | Marcar os fios do motor | Fita isolante |
| Grampo de bancada ou morsa | Prender a base na mesa [OSHA, 2002] | Parafusar numa bancada |
| Cronômetro e fita colorida | Contar a rotação | Celular; caneta permanente |

---

## 8. Segurança

Este é o **resumo**. Cada aviso também aparece **dentro do passo perigoso**, antes dele (seção 9). As regras gerais estão no Cap. E1, seção 4.

**Tomada e aparelho velho**
- **O gerador, o motor e o circuito nunca vão na tomada**, nem "só para testar". Não reaproveite cabo de força nem fonte do aparelho. Não ligue o gerador à fiação da casa (ver Cap. E1, seção 4.1).
- Desmonte com o aparelho **fora da tomada**. **Não abra a fonte de alimentação** nem mexa nas placas perto dela. **Não force nem quebre o vidro do scanner** nem a lâmpada em tubo. **Tire os cartuchos antes e não os abra.** Esta cartilha não documenta esses riscos (seção 15).
- Se for desmontar um aparelho, este capítulo só trata de **impressora jato de tinta e scanner**. Não use outros aparelhos (por exemplo, impressora a laser).

**Peças girando**
- O motor e a base ficam **presos** com grampo ou morsa, não na mão [OSHA, 2002].
- **Roupa folgada, mangas, pulseiras, colares e anéis** podem ser puxados por partes que giram [OSHA, 2002]: tire ou prenda. Prenda também o cabelo comprido (requisito desta cartilha; a fonte não fala de cabelo).
- Outras pessoas, principalmente crianças, a uma **distância segura** [OSHA, 2002].
- **A manivela precisa ficar firme no eixo.** Se balançar ou escorregar, **pare**.
- **Não gire com furadeira nem com outro motor.** A tensão cresce com a rotação [Hein/Texas Instruments, 2015], e esta cartilha não sabe até onde ela vai (seção 15).

**Ímã, multímetro e componentes**
- O motor tem ímã no rotor. **Não abra o motor.** Quem usa marca-passo ou CDI não monta nem gira este gerador sem antes falar com o cardiologista; não há distância segura documentada para motores (ver Cap. E1, seção 4.3).
- Ponta vermelha no **VΩ** para medir tensão; no **A** ou **mA**, o multímetro entra em **curto** com o circuito [Fluke, 2020]. **Nunca meça a tomada.**
- O resistor de carga esquenta com a potência que recebe (ver Cap. E1, seção 6.3). Não encoste nele durante o teste nem logo depois.
- Diodos, LEDs e parafusos são peças pequenas: caixa fechada, **fora do alcance de crianças** (ver Cap. E1, seção 4.2). Criança não desmonta o aparelho nem usa estilete.

**Quando PARAR** (ver também Cap. E1, seção 4.5). Pare de girar, solte a saída e só continue depois de achar a causa se: a manivela **balançou, escorregou ou ficou frouxa**; o motor ou a base **se mexeram**; algo **esquentou** a ponto de não dar para encostar o dedo; houve **cheiro de queimado** ou fumaça; a manivela ficou **muito pesada ou travou**; alguém chegou **perto das partes que giram**.

**Quando PROCURAR AJUDA.** Corte, cisco no olho, queimadura e telefones de emergência (**SAMU 192**, **Bombeiros 193**): ver Cap. E1, seção 9 [SAMU-SP, 2022; UFV, 2022; Ministério da Saúde, s.d.]. Queimadura por choque elétrico vai sempre à unidade de saúde, mesmo pequena [SAMU-SP, 2022]. **Não sabe prender a manivela:** peça ajuda a quem tenha experiência em mecânica antes de girar.

---

## 9. Construção passo a passo

### Parte 1 — Conseguir e conhecer o motor

> **⚠ Antes do passo 1.** Aparelho **fora da tomada**. Óculos e luvas. **Não abra a fonte de alimentação** nem mexa nas placas perto dela. Não force nem quebre o vidro do scanner nem a lâmpada em tubo. Tire os cartuchos antes e não os abra. Crianças longe. Nunca ligue o motor nem a fonte do aparelho na tomada para testar (seção 8).

1. **Tire o motor do aparelho.** Corte os fios longe do motor, para ficarem compridos. Descarte o cabo de força e a fonte do aparelho.

2. **Gire o eixo com os dedos, com os fios soltos.** Num motor de passo com ímã você sente **"trancos"** leves: é o ímã do rotor puxando o ferro do estator [Condit & Jones/Microchip, 2004; Jones/University of Iowa, s.d.]. Se o eixo girar quase livre, o motor pode ser do tipo **de relutância variável**, sem ímã no rotor [Jones/University of Iowa, s.d.]. **Este capítulo só trata de motores que dão trancos**; se o seu girar liso, separe-o.

3. **Conte os fios.** O número de fios mostra como as bobinas estão ligadas por dentro [Condit & Jones/Microchip, 2004]. Veja a Fig. E3.1.
   - **4 fios** — duas bobinas, dois fios cada (motor **bipolar**). **Serve.**
   - **6 fios** — duas bobinas, cada uma com um fio extra saindo do meio, a **derivação central** (motor **unipolar**) [Condit & Jones/Microchip, 2004]. **Serve**, usando só as pontas (passo 6).
   - **5 fios** — as duas derivações centrais saem juntas num fio só [Condit & Jones/Microchip, 2004; RepRap Wiki, 2016]. **Separe-o:** este capítulo não ensina a usá-lo.
   - **8 fios** — quatro meias-bobinas [Condit & Jones/Microchip, 2004]. Seria preciso descobrir quais metades formam cada bobina [RepRap Wiki, 2016], e o método publicado que lemos exige equipamento que este capítulo não usa [Jones/University of Iowa, s.d.]. **Separe-o.**
   - **Não confie na cor dos fios.** Os fabricantes publicam as cores só para os próprios motores [Oriental Motor, 2026], e o motor de aparelho velho vem sem ficha. **Meça sempre.**

### Parte 2 — Achar as bobinas

> **⚠ Antes do passo 4.** **Meça com o eixo parado:** girando, o motor produz tensão [Hein/Texas Instruments, 2015], e medir resistência pede o circuito desligado [Fluke, 2020]. Não segure as pontas metálicas do multímetro: o corpo muda a leitura [Fluke, 2020].

4. **Multímetro em resistência (Ω).** Ponta preta no **COM**, vermelha no **VΩ**. Encoste uma ponta na outra: o visor deve mostrar perto de zero [Fluke, 2020].

5. **Motor de 4 fios.** Meça a resistência entre **todos os pares** de fios (Fig. E3.2). **Um número** (qualquer um): mesma bobina. **"OL"**: bobinas diferentes [Fluke, 2020; RepRap Wiki, 2016]. Marque os fios com etiquetas **A1, A2** (bobina A) e **B1, B2** (bobina B) e anote as duas resistências na ficha.

6. **Motor de 6 fios.** Os fios formam **dois grupos de três**; entre grupos, "OL". Dentro de cada grupo, o par com a **maior** resistência é o das **duas pontas**; o fio que sobra é a derivação central [RepRap Wiki, 2016; REUK, s.d.b]. **Use só as pontas** e **isole com fita** as duas derivações centrais, uma separada da outra. A REUK, site de divulgação, ao usar o motor de passo como gerador, deixa os fios comuns (as derivações centrais) sem uso [REUK, s.d.a]; os fabricantes descrevem a mesma ligação para acionar o motor [Oriental Motor, 2026; Pololu, s.d.]. Marque as pontas como **A1, A2, B1, B2**.

7. **Sem multímetro: o teste do eixo pesado.** Gire o eixo com os dedos. Depois **encoste dois fios um no outro** e gire de novo. Se ficou **visivelmente mais pesado**, são da mesma bobina [RepRap Wiki, 2016]. É a Lei de Lenz (ver Cap. E1, seção 3.3). Para medir o gerador, o multímetro continua necessário.

### Parte 3 — Base, fixação do motor e manivela

**Esta cartilha ainda não documenta como prender o motor nem como fixar uma manivela no eixo.** Nenhuma fonte que lemos descreve isso para um motor reaproveitado, por isso não damos projeto, cotas nem peças, só os **requisitos**. Se não souber cumpri-los, peça ajuda a quem tenha experiência em mecânica. Até lá, os passos 11 a 19 podem ser feitos **girando o eixo com os dedos**.

> **⚠ Antes dos passos 8 a 10.** Óculos no rosto. Sem mangas soltas, pulseiras, anéis e colares [OSHA, 2002]; cabelo preso (seção 8). Ninguém perto das partes que giram, principalmente crianças. Nunca gire com furadeira ou outro motor (seção 8).

8. **Motor preso numa base firme, base presa à mesa** com grampo ou morsa; nada seguro na mão [OSHA, 2002]. **Requisito:** empurre o motor em todas as direções; ele não pode se mexer na base, nem a base na mesa.

9. **Manivela firme no eixo.** **Requisito:** puxe e torça a manivela com força antes de girar. **Se balançar, escorregar ou girar em falso, não gire.** Refaça a fixação ou peça ajuda.

10. **Antes de cada uso**, repita os passos 8 e 9. **Se, girando, a manivela afrouxar, pare na hora.**

### Parte 4 — A ponte retificadora

> **⚠ Antes do passo 11.** Óculos no rosto ao cortar pernas de diodo e de LED e ao cortar fios [OSHA, 2002]. Peças pequenas numa caixa fechada, longe de crianças (ver Cap. E1, seção 4.2).

11. **Reconheça o diodo.** A **faixa** pintada no corpo marca o **catodo** [Vishay, 2020a]; o outro lado é o **anodo** (Fig. E3.6).

12. **Entenda a ponte.** Os 4 diodos formam um quadrado. No desenho de ponte publicado pela Vishay [Vishay, 2020b]:
    - o **canto "+"** recebe o **lado da faixa** de dois diodos;
    - o **canto "−"** recebe o **lado sem faixa** dos outros dois;
    - **cada canto "~"** (onde entra a bobina) recebe o lado **sem faixa** de um diodo que vai ao "+" e o lado **com faixa** de um diodo que vem do "−".

13. **Monte a ponte 1 (bobina A) na barra de conectores**, um borne por ponto, diodos D1 a D4 (Fig. E3.3):
    - **Borne "+1":** lado da faixa do **D1** e do **D2**.
    - **Borne "−1":** lado sem faixa do **D3** e do **D4**.
    - **Borne "A1":** lado sem faixa do **D1**, lado da faixa do **D3** e o fio A1 do motor.
    - **Borne "A2":** lado sem faixa do **D2**, lado da faixa do **D4** e o fio A2 do motor.
    - **Um borne livre** para o resistor e o LED (passo 18). São **5 bornes** por ponte.
    - **Ordem na barra:** qualquer ordem funciona se cada perna for ao borne certo. A Fig. E3.3 usa **livre, +1, A1, −1, A2**, porque assim as pernas não se cruzam e o borne livre fica ao lado do +1.
    - **Requisito:** cada perna e cada fio presos pelo parafuso. Puxe de leve depois de apertar; se soltar, refaça. Nenhuma perna encosta em outra fora do borne certo.

    **Ponte pronta:** fios A1 e A2 nos dois terminais "~"; a saída é o "+" e o "−" marcados no corpo [Vishay, 2020b].

14. **Confira a ponte diodo por diodo**, contra o passo 13 e a Fig. E3.3, principalmente o lado da faixa. Esta cartilha ainda não documenta como conferir a ponte com o multímetro (seção 15.2).

15. **Bobina B (opcional):** monte uma **segunda ponte igual** (D5 a D8; bornes "+2", "−2", "B1", "B2"), **separada da primeira**, com o seu próprio LED e resistor. **Não ligue a saída de uma ponte na outra** (seção 3.3; Fig. E3.4).

### Parte 5 — Medir e acender o LED

> **⚠ Antes dos passos 16 a 19.** Óculos no rosto. Motor e manivela testados (passos 8 e 9), ou giro com os dedos. Ponta vermelha no **VΩ**, nunca no A ou mA [Fluke, 2020].

16. **Meça a tensão em vazio** (nada ligado na saída, só o multímetro; Fig. E3.5).
    - Multímetro em **tensão contínua** (ver Cap. E1, seção 5.3); preta no **COM** e no borne "−1"; vermelha no **VΩ** e no "+1" [Fluke, 2020].
    - Gire **aumentando a velocidade aos poucos**, até o ritmo mais rápido que você mantém com a manivela firme. **Anote o maior valor.**
    - **Sinal de menos** no visor: pontas trocadas [Fluke, 2020]. Não é defeito; inverta. Isso confirma qual borne é o positivo.
    - **Limite da leitura:** sem capacitor, a saída da ponte não é lisa como a de uma pilha, e esta cartilha não tem fonte que diga quanto a leitura fica abaixo do pico verdadeiro (seção 15). Use o número para **comparar** as suas medições e para a conta do passo 17.
    - Com a ponte 2, repita e anote separado.

17. **Calcule o resistor do LED** pela regra do fabricante [Broadcom, 2010]:

    > **R = (tensão de alimentação − tensão do LED) ÷ corrente**

    - "Tensão de alimentação" é a **maior** tensão do passo 16. Para o LED vermelho, use **1,9 V** e **10 mA = 0,010 A** [Kingbright, 2026].
    - **Exemplo** (só a conta; não é o seu resultado): com 5 V, R = (5 − 1,9) ÷ 0,010 = **310 Ω**. Use o valor de resistor vendido **logo acima**: mais ohms, menos corrente.
    - **Potência do resistor:** tensão que sobra nele × corrente = (5 − 1,9) × 0,010 = **0,031 W**. O fabricante pede um resistor de **pelo menos o dobro** [Broadcom, 2010]: 0,062 W; um de 1/4 W (0,25 W) passa disso.
    - **Atenção:** se a leitura do passo 16 ficou abaixo do pico, o resistor sai menor do que devia e o LED recebe mais de 10 mA. O máximo contínuo da ficha é **30 mA**; acima do recomendado, o LED perde brilho ou falha antes do tempo [Kingbright, 2026].
    - **Tensão baixa demais:** se a maior tensão do passo 16 não passar de **2,3 V** (máximo da ficha do LED vermelho a 10 mA [Kingbright, 2026]), a conta não serve: girado assim, este gerador não acende o LED. **Nunca ligue o LED sem resistor** [Broadcom, 2010].

18. **Ligue o LED:** borne **"+1"** → resistor → borne livre → **perna longa** do LED (anodo) → **perna curta** (catodo) → borne **"−1"**. No desenho do fabricante, a perna do catodo é a mais curta [Kingbright, 2026]. Se as pernas foram cortadas, o comprimento não serve mais para identificar.

19. **Gire.** O LED acende enquanto você gira e apaga quando você para, porque nada guarda energia neste circuito. Compare o esforço com e sem o LED (ver Cap. E1, seção 6.5).

20. **Faça os testes** da seção 11 e preencha a ficha.

---

## 10. Desenhos e esquemas

Desenhos originais, em preto e branco, sem copiar figuras de nenhuma fonte e sem cotas de base, suporte ou manivela. A especificação completa para o ilustrador está no arquivo à parte `01-gerador-FIGURAS-v0.3.md`.

- **Fig. E3.1 — Tipos de motor pelos fios** (passo 3): 4 fios "serve"; 6 fios "serve: só as pontas"; 5 e 8 fios "separe".
- **Fig. E3.2 — Achando as bobinas** (passos 5 a 7): multímetro em Ω, "mesma bobina → número", "bobinas diferentes → OL", "eixo parado".
- **Fig. E3.3 — A ponte** (passos 12 a 14): esquema com "+", "−", "~", "~" e D1 a D4; a mesma ponte na barra de conectores, com 5 bornes.
- **Fig. E3.4 — Duas pontes separadas** (passo 15): cada bobina com a sua ponte, o seu resistor e o seu LED; "não ligue uma na outra".
- **Fig. E3.5 — Medindo** (passo 16; seção 11): (a) em vazio; (b) com carga, P = V² ÷ R.
- **Fig. E3.6 — Reconhecendo as peças** (passos 11 e 18): diodo com faixa (catodo); LED com perna longa (anodo) e curta (catodo); ponte pronta com "~ ~ + −".

---

## 11. Testes e validação

Sempre de óculos, com motor e manivela testados (seção 9, passos 8 a 10). Anote tudo na ficha (11.5).

### 11.1 Tensão e rotação

Repita a medida do passo 16 em três ritmos (devagar, médio, rápido) e conte a rotação de cada um como no Cap. E1, seção 6.4. A tensão de um motor de passo cresce de forma praticamente proporcional à velocidade [Hein/Texas Instruments, 2015]. Veja se, no seu motor, o dobro da rotação deu perto do dobro da tensão. A perda nos diodos (seção 6.2) e o limite da leitura (passo 16) podem afastar o resultado dessa proporção.

### 11.2 Escolher o resistor de carga

> **⚠ Antes de 11.2 e 11.3.** O resistor vira calor: não encoste nele durante o teste nem logo depois. **Se esquentar a ponto de não dar para encostar o dedo, pare** [Vishay, s.d.] (seção 8). A leitura do passo 16 pode estar abaixo do pico (seção 15.2), e então a conta abaixo sai menor que a real: ela não garante que o resistor aguenta (ver Cap. E1, seção 6.3).

**Critério:** serve um resistor cuja **potência escrita seja pelo menos o dobro** de V² ÷ R, calculado com a **maior tensão em vazio** do passo 16 [NEETS 1, 1998; Broadcom, 2010]. Se o que você tem não passa, use um de mais ohms ou de mais watts.

Exemplo (só a conta, não é o seu resultado): 5 V em 100 Ω → 5 × 5 ÷ 100 = **0,25 W**; o dobro é 0,5 W → resistor de **1/2 W ou mais**.

Antes de ligar, meça o valor real do resistor em Ω, **fora do circuito** [Fluke, 2020].

### 11.3 Tensão com carga e potência

1. Ligue o resistor na saída da ponte, no lugar do LED, com o gerador parado.
2. Multímetro em tensão contínua nas pontas do resistor.
3. Gire num ritmo constante e anote a tensão. Ela sai **menor** que a em vazio (ver Cap. E1, seção 6.2).
4. Calcule a potência real: P = V² ÷ R, com a tensão **com carga** e o valor **medido** do resistor [NEETS 1, 1998].
5. Compare o esforço com e sem o resistor (teste de Lenz, Cap. E1, seção 6.5).

### 11.4 O LED

Com o resistor do passo 17, gire em três ritmos e anote se o LED acendeu (sim / fraco / não).

### 11.5 Ficha de registro

Use a ficha do Cap. E1, seção 8, com estes campos a mais:

| Item | Anotação |
|---|---|
| Aparelho de origem do motor; número de fios; dá trancos? | |
| Resistência da bobina A e da bobina B (Ω) | |
| Diodos (1N4007 ou código da ponte pronta); pontes montadas (A, ou A e B separadas) | |
| Resistor do LED (Ω e W); valor medido do resistor de carga (Ω) | |
| Tensão em vazio e rpm: devagar / médio / rápido | |
| LED acendeu? (sim / fraco / não) | |

---

## 12. Problemas comuns

Nada foi testado pela equipe. Onde a fonte não dá a causa, a tabela só diz o que fazer com segurança.

| Sintoma | O que a fonte diz | O que fazer |
|---|---|---|
| Eixo gira liso, sem trancos | Motor sem ímã no rotor [Jones/University of Iowa, s.d.] | Separe-o. |
| "OL" em todos os pares | "OL" = sem caminho para a corrente [Fluke, 2020] | Encoste as pontas no cobre limpo e meça de novo. |
| Resistência muda ao segurar as pontas | O corpo forma um caminho a mais [Fluke, 2020] | Segure só pela parte isolada. |
| Resistência não para quieta | Girando, o motor produz tensão [Hein/Texas Instruments, 2015] | Meça com o eixo parado. |
| Sinal de menos no visor | Pontas trocadas [Fluke, 2020] | Não é defeito; inverta. |
| Nenhuma tensão na saída | — | Pare. Confira cada ligação contra o passo 13 e a Fig. E3.3, e os pares de fios (passos 5 e 6). |
| LED não acende | Branco e azul pedem cerca de 3,3 V [Kingbright, 2023; Kingbright, 2025] | Confira a perna longa; veja o passo 17 ("tensão baixa demais"); use LED vermelho [Kingbright, 2026]. |
| LED queimou | Sem resistor ou resistor pequeno [Broadcom, 2010] | Refaça o passo 17 com a **maior** tensão e use mais ohms. |
| Resistor muito quente | — | **Pare.** Refaça a 11.2 [Broadcom, 2010]. |
| Manivela fica muito pesada ou trava | Fios encostados deixam o eixo mais pesado [RepRap Wiki, 2016] | **Pare**, solte a saída e confira as ligações contra a Fig. E3.3. |
| Manivela frouxa | — | **Pare.** Passos 9 e 10, ou peça ajuda. |

---

## 13. Manutenção e armazenamento

- **Antes de cada uso:** repita os testes de fixação do motor e da manivela (seção 9, passos 8 a 10).
- **Peças pequenas** (diodos, LED, resistores, parafusos): numa caixa fechada, fora do alcance de crianças (seção 8).
- **Ligações na barra de conectores:** puxe de leve cada perna e cada fio antes de girar; reaperte o que estiver frouxo.
- **Compare com a ficha:** antes de usar de novo, meça a tensão em vazio num ritmo parecido com o anotado. Se mudou muito, confira as ligações (passos 13 e 14).
- **Multímetro:** antes de confiar nele, confira se a caixa e as pontas não têm rachaduras nem metal exposto, e teste-o numa fonte de tensão conhecida [Fluke, 2019].

---

## 14. Variações

- **Motor DC comum com engrenagens** (projeto da Wentworth, seção 3.4). Engrenagens precisam de proteção que impeça o contato, nunca retirada durante o uso [OSHA, 2002]. **Esta cartilha não ensina a montar engrenagens.**
- **Juntar as duas bobinas numa saída só.** Não documentado (seção 15). Mantenha as pontes separadas.
- **Carregar bateria, celular ou pilha.** Ver Cap. E4, seção 8.1. Nunca ligue bateria, celular ou pilha direto neste gerador.

---

## 15. Limitações

### 15.1 Quanto uma pessoa consegue produzir

Uma pessoa sustenta de 31 a 54 W **mecânicos** numa manivela (ver Cap. E1, seção 7) [Jansen & Slob, 2003]. **Nenhuma fonte que lemos mediu quanto disso um motor de passo girado à mão entrega em eletricidade.**

### 15.2 O que esta cartilha ainda não documenta

**Construção**
- Como **prender o motor** na base e como **fixar a manivela no eixo**: não há projeto, cotas nem peças com fonte. Só os requisitos da seção 9, Parte 3.
- **Quais aparelhos têm motor de passo** e onde ele fica: o manual só sabe que um site de divulgação tirou um de impressora [REUK, s.d.b].
- Quanto um **motor de passo reaproveitado gera** girado à mão: nenhuma fonte confiável mediu. Motores diferentes geram tensões diferentes.
- Se a tensão do seu motor fica **abaixo dos 40 V** do diodo 1N5819. Por isso esta versão usa só o 1N4007 ou ponte pronta de tensão alta.
- Como **juntar as saídas das duas pontes** numa saída só (em série ou em paralelo).
- **Capacitor** na saída: a capacitância e a margem de tensão. Por isso não há capacitor nesta versão, e o LED só acende enquanto você gira.
- Como **conferir a ponte com o multímetro** (modo diodo ou Ω).
- Como usar motores de **5 fios** e de **8 fios** como gerador.
- O motor de 6 fios: a única fonte que trata da ligação "só as pontas" **para gerar** é de divulgação [REUK, s.d.a]; as de fabricante tratam dela para **acionar** o motor.

**Medição**
- Quanto a leitura do multímetro em tensão contínua fica **abaixo do pico verdadeiro** numa saída de ponte sem capacitor. Por isso o resistor do LED (passo 17) pode sair menor do que devia, e a conferência do resistor de carga (11.2) não tem margem documentada.
- O que fazer quando a tensão do gerador não passa da tensão do LED: o manual só diz que, nesse caso, o LED não acende e não pode ser ligado sem resistor (passo 17).

**Segurança**
- Distância segura entre um **motor de passo** e um **marca-passo** ou CDI.
- Se a fonte de alimentação de impressoras e scanners **guarda carga** depois de desligada, o que há dentro da **lâmpada de scanner**, e os riscos do **vidro** do scanner e da **tinta** dos cartuchos.
- **Cabelo comprido:** a regra de prender o cabelo (seção 8) é requisito desta cartilha; a fonte de ferramentas lida não fala de cabelo [OSHA, 2002].
- O que acontece com as peças em **rotação alta** (furadeira, motor). Por isso a proibição de girar com eles.

---

## 16. Fontes e leituras

Formato: autor ou instituição; título; data; URL; chave de citação. Todas foram lidas por nós. **Divulgação** marca sites não acadêmicos e sem autor, usados só onde o texto diz.

**Motor de passo**
- Oriental Motor USA Corp. *Basics of Stepper Motors*. s.d. https://www.orientalmotor.com/stepper-motors/technology/stepper-motor-basics.html — [Oriental Motor, s.d.]
- Oriental Motor USA Corp. *Stepper Motor Basics: PM vs VR vs Hybrid*. 8 jan. 2021, atualizado em 19 maio 2026. https://blog.orientalmotor.com/stepper-motor-basics-pm-vs-vr-vs-hybrid — [Oriental Motor, 2021]
- Oriental Motor. *Technical Reference: Stepper Motors*, p. H-38 a H-44. 2017/2018. https://www.orientalmotor.com/products/pdfs/2018-2019/technical-reference/Technical_Reference_Stepper_Motors.pdf — [Oriental Motor, 2017/2018]
- Oriental Motor USA Corp. *Unipolar / Bipolar Connections for 2-Phase Stepper Motors*. ©2026. https://www.orientalmotor.com/stepper-motors/technology/unipolar-bipolar-connections.html — [Oriental Motor, 2026]
- Pololu. *Application Note: Connecting Stepper Motors to Bipolar Drivers and Controllers* (0J88). s.d. https://www.pololu.com/docs/0J88/all — [Pololu, s.d.]
- Hein, M. Texas Instruments. *How to Spin Your Stepper Motor More Efficiently*, Parte 1 (SSZTCR0) e Parte 2 (SSZTCP1). maio 2015. https://www.ti.com/lit/pdf/ssztcr0 e https://www.ti.com/lit/pdf/ssztcp1 — [Hein/Texas Instruments, 2015]
- Condit, R.; Jones, D. W. Microchip Technology Inc. / University of Iowa. *AN907 — Stepping Motors Fundamentals* (DS00907A). 2004. https://ww1.microchip.com/downloads/en/AppNotes/00907a.pdf — [Condit & Jones/Microchip, 2004]
- Jones, D. W. University of Iowa. *Stepping Motor Types*. s.d. https://homepage.cs.uiowa.edu/~jones/step/types.html — [Jones/University of Iowa, s.d.]
- RepRap Wiki (comunitário). *Stepper wiring*. Editado em 13 maio 2016. https://reprap.org/wiki/Stepper_wiring (licença GFDL) — [RepRap Wiki, 2016]
- REUK. *Stepper Motor Basics*. s.d. https://reuk.co.uk/Stepper-Motor-Basics.htm (divulgação; relida em 25 nov. 2026) — [REUK, s.d.a]
- REUK. *Examining a Stepper Motor*. s.d. https://reuk.co.uk/Examining-a-Stepper-Motor.htm (divulgação; relida em 25 nov. 2026) — [REUK, s.d.b]
- Ragan, S. M. Make. *How to use a stepper motor as a DC generator*. 25 jan. 2012. https://makezine.com/2012/01/25/how-to-use-a-stepper-motor-as-a-dc-generator (divulgação) — [Make, 2012]
- Slutskiy; Moreira; McGuire; Basnet. Wentworth Institute of Technology. *Open-Source Hand-Crank Phone Charger*. s.d. [PENDENTE: ano e congresso]. https://peer.asee.org/42192.pdf — [Slutskiy et al./Wentworth, s.d.]

**Componentes**
- Vishay General Semiconductor. *1N4001 thru 1N4007* (doc. 88503). 29 abr. 2020. https://www.vishay.com/docs/88503/1n4001.pdf — [Vishay, 2020a]
- Vishay General Semiconductor. *W005G thru W10G — Glass Passivated Single-Phase Bridge Rectifier* (doc. 88769). 9 jul. 2020. https://www.vishay.com/docs/88769/w005g.pdf — [Vishay, 2020b]
- Vishay General Semiconductor. *1N5817, 1N5818, 1N5819* (doc. 88525). 1 jul. 2020. https://www.vishay.com/docs/88525/1n5817.pdf — [Vishay, 2020c]
- onsemi. *1N4001–1N4007* (1N4001/D, Rev. 18). jun. 2024. https://www.onsemi.com/download/data-sheet/pdf/1n4001-d.pdf — [onsemi, 2024]
- onsemi. *1N5817–1N5819* (1N5817/D, Rev. 11). ago. 2021. https://www.onsemi.com/download/data-sheet/pdf/1n5817-d.pdf — [onsemi, 2021]
- Kingbright. *WP7113ID — T-1 3/4 (5mm) Solid State Lamp* (DSAF0012, Rev. V.14A). 2026. https://www.kingbrightusa.com/images/catalog/SPEC/WP7113ID.pdf (perna curta = catodo está no desenho) — [Kingbright, 2026]
- Kingbright. *WP7113QWC/D* (branco; DSAI6407, Rev. V.6B, 9 out. 2023). https://www.kingbrightusa.com/images/catalog/SPEC/WP7113QWC-D.pdf — [Kingbright, 2023]
- Kingbright. *WP7113QBC/D* (azul; DSAG3481, Rev. V.18B, 26 mar. 2025). https://www.kingbrightusa.com/images/catalog/SPEC/WP7113QBC-D.pdf — [Kingbright, 2025]
- Broadcom (Avago). *Application Note 1005* (AV02-0871EN). 22 jul. 2010. https://docs.broadcom.com/doc/AV02-0871EN — [Broadcom, 2010]
- Everlight Electronics. *LED Application Introduction* V1.0. 1 out. 2021. https://en.everlight.com/wp-content/uploads/2021/10/LED-Application-IntroductionV1.0EN.pdf — [Everlight, 2021]
- Vishay. *Resistors FAQ*. s.d. https://www.vishay.com/en/landingpage/rifaq/ — [Vishay, s.d.]

**Medição e potência**
- Fluke Corporation. *How to Measure DC Voltage with a Digital Multimeter* (14 out. 2020), https://www.fluke.com/en-us/learn/blog/digital-multimeters/how-to-measure-dc-voltage-with-a-digital-multimeter ; *How to Measure Resistance with a Digital Multimeter* (14 out. 2020), https://www.fluke.com/en-us/learn/blog/digital-multimeters/how-to-measure-resistance — [Fluke, 2020]
- Fluke Corporation. *Guide to Digital Multimeter Safety* (13 dez. 2019; relido em 25 nov. 2026). https://www.fluke.com/en-us/learn/blog/safety/multimeter-guide — [Fluke, 2019]
- U.S. Navy. *Navy Electricity and Electronics Training Series* (NEETS), Módulo 1, *Introduction to Matter, Energy, and Direct Current* (NAVEDTRA 14173), cap. 3, p. 3-12 a 3-14. Set. 1998. Domínio público. https://archive.org/details/NEETSModule01 — [NEETS 1, 1998]
- Jansen, A.; Slob, P. Delft University of Technology. *Human Power; Comfortable One-Hand Cranking*. ICED 03, Estocolmo, ago. 2003. https://www.designsociety.org/download-publication/23972/human_power_comfortable_one-hand_cranking — [Jansen & Slob, 2003]

**Segurança e primeiros socorros**
- OSHA. *Hand and Power Tools* (OSHA 3080). 2002. https://www.osha.gov/sites/default/files/publications/osha3080.pdf — [OSHA, 2002]
- OSHA. *29 CFR 1910.133 — Eye and face protection*. https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.133 — [OSHA, 1910.133]
- Ministério da Saúde. *SAMU 192*. s.d. https://www.gov.br/saude/pt-br/composicao/saes/samu-192 — [Ministério da Saúde, s.d.]
- Prefeitura de São Paulo, SMS, SAMU-192. *Manual de Primeiros Socorros para Leigos*. 2022. https://prefeitura.sp.gov.br/documents/d/saude/manual_primeiros_socorros_para_leigos-pdf — [SAMU-SP, 2022]
- Universidade Federal de Viçosa, Segurança do Trabalho. *DDS-13: Primeiros socorros para os olhos*. jan. 2022. https://www.segurancadotrabalho.ufv.br/wp-content/uploads/2022/01/dss13_primeiros-socorros-para-os-olhos.pdf — [UFV, 2022]

---

*Nota de direitos: todo o texto deste capítulo é original. Fatos, fórmulas e números foram tirados das fontes acima e explicados com palavras nossas. Nenhum trecho, tabela ou figura das fontes foi copiado ou traduzido.*

---

## Registro editorial v0.3

*Seção interna. Não vai para o leitor.*

**Base:** Caminho B da v0.2 (`rascunhos/01-gerador-manual-v0.2.md`, seções 3.5, 3.6, 6.2, 7, 8, 9.2, 10, 11, 12, 13, 14, 15), dossiês `rodada2-motor-passo.md`, `rodada2-medicao.md`, `rodada2-seguranca.md`, `rodada3-pendencias.md`. Regra aplicada: decisão 3 do autor (sem revisor técnico; corta tudo sem fonte lida; nada de "recomendação editorial", "cálculo nosso" ou "inferência" para peças, cotas, tensões nominais, fixação ou procedimentos).

### Fonte nova lida nesta passada
- **Vishay, W005G–W10G, doc. 88769, rev. 09-Jul-2020** (https://www.vishay.com/docs/88769/w005g.pdf), baixada para `scratchpad/r3c01c/`, extraída com pdftotext e com o desenho da página 1 lido na imagem renderizada. Dá: (a) o **desenho interno da ponte** (cantos +, −, ~, ~ e o sentido de cada diodo), que agora sustenta o passo 12/13 (antes a disposição da ponte não tinha fonte citada); (b) VRRM de 50 a 1 000 V por modelo; (c) VF máx. 1,0 V por diodo a 1 A; (d) "Polarity: as marked on body". Isso reabre a ponte pronta (Registro v0.2 nº 18) com fonte. Direitos reservados: só citado, desenho não reproduzido.

### Cortado por falta de fonte
1. **Projeto de base, suporte e manivela** (chapa em "L", fita perfurada, acoplador com parafuso de pressão, furo colado com epóxi, pegador de parafuso com tubo, medir o eixo com paquímetro). Substituído por requisitos (motor preso, manivela firme, teste de puxar e torcer, parar se balançar). Também saiu a cota de 175 mm como referência de construção (Jansen & Slob ficou só na seção 15.1, como dado do estudo).
2. **Cotas da Fig. 1.9** (base, braço) e a própria figura do conjunto montado.
3. **Capacitor eletrolítico inteiro**: 63 V, regra "≥ 2 × a tensão medida", capacitância PENDENTE, ordem "ligar o capacitor antes de medir", aviso de capacitor estufado, óculos "sempre com capacitor". Sem capacitor, o circuito fica mais simples e o risco de estouro sai.
4. **Fator 1,6 (2/π)** para corrigir a leitura sem capacitor. Virou limitação explícita (a leitura pode ficar abaixo do pico).
5. **Limite de 30 V e troca 1N5819 → 1N4007**; a dedução "cada diodo da ponte recebe ao contrário cerca do pico". O 1N5819 saiu da montagem; ficou só como dado comparativo com a razão de não usar.
6. **Ligação das saídas das pontes em série e em paralelo**, a conta "≈ 1,4 ×" e a defasagem de ≈ 90° entre as bobinas (dedução). Ficou "duas pontes separadas, cada uma com o seu LED".
7. **Motor de 5 fios com duas pontes** (agora "separe-o") e **método simplificado para 8 fios** (agora "separe-o"; citado só que o método de Jones exige equipamento que o capítulo não usa).
8. **Teste do LED sem multímetro** (LED + 330 Ω girando devagar): o resistor de 330 Ω e o "girar devagar" eram nossos. Ficou só o teste do eixo pesado (RepRap).
9. **"Sem ímã no rotor, não gera"** (dedução). Virou escopo: "este capítulo só trata de motores que dão trancos".
10. **"O motor de passo dispensa engrenagens"** e **"tende a gerar mais"** (dedução/recomendação). Ficou só a frase de divulgação (Make) e a declaração de que ninguém mediu.
11. **Exemplos de resistência de bobina** (REUK 117/234 Ω; RepRap "< 100 Ω") e a relação "centro = metade". Não eram essenciais; a regra "número = mesma bobina; OL = diferentes" e "maior resistência = pontas" ficou.
12. **Conferência da ponte com o multímetro** (modo diodo ou Ω): continua sem fonte; virou limitação.
13. **Contagem de 9 posições na barra de 12** (cálculo nosso sobre a montagem com duas pontes juntas). Com pontes separadas, cada ponte usa 5 bornes, contagem direta da lista.
14. **Dínamo de bicicleta** (variação 14.2 da v0.2): sem fonte não comercial. Cortado.
15. **Variação carregador USB / bateria de lítio** (14.3 e 8.9 da v0.2): removida pela decisão 4; uma frase remete ao capítulo de baterias.
16. **Ferro de solda** (8.12 da v0.2): todo editorial e PENDENTE. Barra de conectores é o único método.
17. **Tabela de tempo** (5–8 h) e **classificação de dificuldade** ("Médio"): eram recomendação editorial. Seção 5 diz que não há fonte; seção 4 lista o que o projeto exige.
18. **Resistor extra de 330 Ω** da lista de materiais e o **exemplo "330 Ω, 1/4 W para 5 V" como especificação de compra**. Ficou a fórmula da Broadcom com um exemplo aritmético marcado como exemplo.
19. **Tabela "o que alimenta" (15.2 da v0.2)** e **Fig. 1.12**: o E1 trata de potência e cargas; no E3 ficou só o resumo de Jansen & Slob.
20. **Capacitor descarregando por fuga do Schottky** (linha de problemas): Schottky e capacitor saíram.
21. **"Tempo de 30 s e 3 repetições"** como método fixo: ficou "por exemplo, 30 segundos", com a definição do NIST.
22. **Conduta para eletrólito na pele e fogo de bateria**: sem fonte (rodada 3) e fora de escopo.
23. **Idade mínima** para criança na bancada: continua sem fonte; o capítulo só diz o que a criança não faz (desmontar, estilete) e remete ao E1.

### O que foi mantido e por quê
- Identificação de bobinas (Fluke, RepRap), trancos (AN907, Jones), tipos de motor pelos fios (AN907), cores não padronizadas (Oriental, página de ligações).
- 6 fios "só as pontas": fonte de fabricante (Oriental 2026; Pololu) para **acionamento** e, após a correção, REUK (divulgação) para **gerar**. Ver "Correções do editor-chefe".
- Uma ponte por bobina (REUK, Make: divulgação), mantida por decisão do autor.
- 1N4007 como diodo da montagem: escolhido pelo requisito "tensão reversa acima da gerada" + falta de medição do motor; os números são do datasheet. **Ponto para o autor:** é a única escolha de peça que decorre de raciocínio, ainda que mínimo (comparar 1 000 V com 40 V).
- Quedas do 1N4007 em correntes baixas: citadas como leitura de curva típica, conforme a rodada 3 permitiu.
- Perna longa = anodo: desenho da ficha Kingbright (rodada 3). Frase sobre pernas cortadas mantida como observação óbvia; pode ser cortada.
- Tensão proporcional à rotação (TI); multiplicação de rotação (Wentworth) só como contexto.
- Primeiros socorros e números de emergência: rodada 3 (MS, Governo do PR, SAMU-SP 2022, BVS 2004, UFV 2022). O 0800 e o CIATox não entraram porque o E3 não tem produto químico.

### Avisos dentro dos passos (decisão 5)
Quadros "⚠ Antes do passo" nos passos 1, 4, 8–10, 11, 16–19 e antes de 11.2/11.3, além do resumo da seção 8.

### Correções do editor-chefe após revisão (2026-11-25)

Arquivo sobrescrito (v0.3 ainda não publicada). Relidas nesta passada (curl, cópias em `scratchpad/ed04-dl/`): REUK *Stepper Motor Basics* e *Examining a Stepper Motor*; Fluke *Guide to Digital Multimeter Safety*; fichas Kingbright WP7113QWC/D e WP7113QBC/D (cópias da rodada 2).

**Altas**
- Origem do motor: cortadas "move a cabeça de impressão... e o carro do scanner" e "podem ser de um tipo ou de outro". Agora: aparelhos como impressoras e scanners às vezes têm motor de passo; a REUK (divulgação) examinou um tirado de impressora [REUK, s.d.b]; o motor é reconhecido só pelo teste (fios e trancos). Título, 1, 6.1 e passo 1 deixaram de dizer "motor de impressora"; Limitações: "quais aparelhos têm motor de passo e onde ele fica". O escopo de desmontagem (só jato de tinta e scanner) continua como requisito de segurança.
- Motor de 6 fios: opção (a). A REUK *Stepper Motor Basics* (divulgação), relida, diz que no uso como gerador com pontes "os fios comuns do motor não são usados"; citada e rotulada como divulgação no passo 6. A REUK *Examining* sustenta também "maior resistência = pontas" (117/234 Ω). Item de 15.2 corrigido. **Ponto para o autor:** se divulgação não puder sustentar procedimento, cortar o motor de 6 fios ("separe-o").

**Médias**
- Tamanho: especificação do ilustrador movida para `rascunhos/01-gerador-FIGURAS-v0.3.md` (seção 10 só com legendas); 15.1 reduzida a duas linhas com remissão ao E1 §7; tabela de primeiros socorros da seção 8 trocada por remissão ao E1 §9 (com 192/193 e choque elétrico); 11.4 (rpm) e 11.5 (Lenz) viraram remissões ao E1 §6.4 e §6.5; 3.2, 3.4, passo 3 e 14 enxugados. Resultado: 5,8 mil palavras até o fim da seção 15; com as Fontes, cerca de 6,5 mil (ver rejeições no índice).
- Remissões ao E1: todas por número e conferidas (3.1, 3.2, 3.3, 3.4, 3.6, 4, 4.1, 4.2, 4.3, 4.5, 5.2, 5.3, 6.2, 6.3, 6.4, 6.5, 7, 8, 9).
- Passo 17: novo item "Tensão baixa demais" (≤ 2,3 V, máximo da ficha do LED a 10 mA → a conta não serve, não acende; nunca ligar o LED sem resistor). Lacuna em 15.2.
- Resistor de carga: seção 11 reorganizada (11.2 escolher o resistor; 11.3 tensão com carga e potência), com quadro "⚠ Antes de 11.2 e 11.3" (calor, parar se não der para encostar, leitura pode estar abaixo do pico) e critério escrito como requisito (potência escrita ≥ 2 × V²/R com a maior tensão em vazio) [OpenStax; Broadcom]. A queda com carga passou a remeter ao E1 §6.2 (OpenStax 21.2); "parte nos diodos" cortado.

**Baixas**
- Quadro "⚠ Antes do passo 11" (óculos ao cortar pernas e fios [OSHA, 2002]; peças pequenas).
- Cabelo: separado da citação da OSHA, escrito como requisito deste manual e listado em 15.2.
- Luvas: "EPI ao usar ferramentas manuais [OSHA, 2002]". Multímetro: "fonte de tensão conhecida [Fluke, 2019]", sem "pilha nova".
- 0,6 V a 10 mA atribuído só à Vishay (Fig. 4); 0,75–0,8 V a 100 mA às duas.
- LED branco/azul: "3,3 V a 20 mA" [Kingbright, 2023; Kingbright, 2025]; fichas QWC/D e QBC/D listadas com URL.
- Seção 12 reescrita como "o que a fonte diz / o que fazer", sem causa inventada; "trava" ligada à fonte RepRap (fios encostados = eixo mais pesado). Seção 13 sem frase de diagnóstico.
- Vidro do scanner e cartuchos: requisito no quadro do passo 1 e na seção 8; lacuna em 15.2.
- Fontes: URLs exatas da Fluke; chaves de citação explícitas; Vishay desambiguada (2020a = 1N4007; 2020b = ponte W; 2020c = 1N5819); REUK dividida em s.d.a/s.d.b. Saíram da lista por não serem mais citadas: NIST SP 811, Tang/Oriental (*Wiring basics*), BAG, Governo do Paraná, BVS 2004.

**Coerência entre capítulos**
- Figuras renumeradas Fig. E3.1 a E3.6. "Cardiodesfibrilador" → CDI. Marca-passo alinhado ao E1 4.3. "Anodo/catodo" saiu do glossário (está no E1 3.6). Ponte retificadora agora citada à Vishay 2020b e diodo remetido ao E1 3.2.
- "Todo LED precisa do seu próprio resistor" → "precisa de algo que limite a corrente, em geral um resistor em série" (mesma redação do E2).

### Pendências
- Ano e congresso do artigo da Wentworth: [PENDENTE] (não essencial, só na bibliografia).

### Decisões do autor após a v0.3 (2026-11-25)
- **REUK aceita como fonte de divulgação**, sempre identificada assim no texto. O motor de 6 fios continua, e a reprodução deve confirmá-lo (kit de reprodução, P7).
- **Caminho para o selo "Testado":** reprodução por voluntário, conforme `../reproducao/E3-kit-de-reproducao-v0.1.md`. A manivela e a fixação continuam como requisito até lá.

### Decisões do autor 2026-12-05

Decisões da lista do `editorial/R-INDICE.md`, seção 5 (ver "DECISÕES DO AUTOR (2026-12-05)" no fim daquele arquivo).

Parte de Comunicação (`editorial/R-INDICE.md`, decisão 4):

- Seções 2 e 15: "capítulo de baterias" virou "capítulo de baterias, previsto" (E4 no `PLANO-PARTES.md`).
- **Contagem:** 5.199 → **5.201**.

**Ajuste do editor 2026-12-05: remissão ao E4.** Seção 2: recarga de baterias no "Cap. E4, Partes 3 e 4", e ligar este gerador nelas é proibido (Cap. E4, seção 8.1); seção 15: "Ver Cap. E4, seção 8.1". Contagem: 5.201 → **5.205**.

### Troca da OpenStax, 2026-12-07

Seções 11.2, 11.3 e 15: a *College Physics 2e* da OpenStax (CC BY-NC-SA, com veto a uso em IA) saiu. P = V² ÷ R passou a citar a NEETS da Marinha dos EUA, Módulo 1, p. 3-14 (1998, domínio público). O texto ao leitor não mudou.
