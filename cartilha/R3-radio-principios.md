# Rádio: princípios rudimentares de onda, antena, alcance e lei

**Parte de Comunicação — Comunicação e rádio · Capítulo R3**
Selo: **Documentado** · Versão: **v0.1, 2026-12-05**

> **O que quer dizer o selo "Documentado".** Tudo o que este capítulo afirma vem de fontes publicadas: a Anatel (resoluções e atos em vigor), a Lei Geral de Telecomunicações, o serviço "Rádio do Cidadão" do gov.br, a Cemig, a Defesa Civil do Rio Grande do Sul (com base na cartilha de raios do INPE), a agência de segurança de produtos dos Estados Unidos (CPSC), associações de radioamadores do Reino Unido (RSGB) e dos Estados Unidos (ARRL e o banco de questões da prova de lá, NCVEC) e o serviço de meteorologia da Austrália. **Ninguém da equipe testou estes passos.** Onde não achamos fonte, não inventamos: dizemos o que o passo **precisa cumprir**, marcado como **requisito desta cartilha**, ou registramos a lacuna na seção 15. Quando as fontes discordam, o passo a passo segue a orientação **mais cautelosa e mais legal**, e a outra aparece numa nota. Este capítulo **só ensina a transmitir em faixa de uso livre ou com cadastro e licença**. Não ensina montar transmissor, mexer dentro do rádio, aumentar potência, trocar antena de rádio comunicador nem falar em frequência de polícia, bombeiro ou aviação. **Ninguém sobe** em telhado, escada ou torre para pôr antena. A lista de fontes está na seção 16.
>
> **Antes de começar:** este capítulo explica **como o rádio funciona e o que a lei deixa fazer**. O plano da família está no **Cap. R1**; o **canal e o código** do rádio se escolhem no **passo 9** deste capítulo e se anotam nesse plano. Receber alertas e ouvir notícias: **Cap. R2** (o alerta por SMS **40199** também está no **Cap. B1, passo 2**). Como falar no rádio, frase por frase: **Cap. R4**. Rádio a pilha na mochila de saída: **Cap. B1, seção 6.1**. Choque elétrico: **Cap. S2, Parte 5**. Telefones de emergência, com fonte: **Cap. R1, passo 15**.

---

## 1. Título e objetivo

**Rádio: entender a onda, a antena e o alcance, escolher um par de rádios legal para a família e saber o que se pode e o que não se pode transmitir no Brasil.**

Ao fim deste capítulo, você vai saber:

- o que é uma **onda de rádio**, o que quer dizer **frequência** e **MHz**, e por que a **antena** tem a ver com o tamanho da onda;
- por que um rádio de mão chega **até o horizonte** e outro tipo de rádio pode cruzar o país;
- a diferença entre **ouvir** e **transmitir**;
- quais são os **três caminhos legais** para transmitir: o **rádio comunicador de uso geral**, o **Rádio do Cidadão (PX)** e o **radioamador**;
- o que é **proibido** e por quê;
- como **pedir socorro** pelo rádio sem sair da lei;
- por que a **antena perto da rede elétrica mata** e o que fazer com o rádio numa **tempestade**.

---

## 2. Aplicação prática

Numa crise longa, o celular pode ficar sem sinal e sem carga. Um **par de rádios comunicadores** deixa duas pessoas da família falarem entre si a uma certa distância, sem torre de celular e sem conta para pagar. Um **rádio a pilha** comum deixa a família **ouvir** as notícias e os avisos (Cap. B1, seção 6.1; Cap. R2).

Mas rádio não é só apertar o botão. Quem transmite **divide o ar** com bombeiros, ambulâncias, aviões e vizinhos. Por isso a lei controla **quem transmite, em que faixa e com que aparelho**. Transmitir fora das regras pode **atrapalhar um resgate**, e transmitir **sem a autorização** exigida é **crime** [LGT, arts. 183 e 184].

O que este capítulo **não** faz: ensinar a montar rádio ou antena, ensinar a instalar antena externa, ensinar a sintonizar frequência de polícia ou bombeiro, ensinar o código de chamadas e o jeito de falar (Cap. R4) e tratar de baterias de lítio (seção 15.1).

---

## 3. Princípio de funcionamento

### 3.1 O que é uma onda de rádio

Jogue uma pedra num lago parado: saem **ondas em roda**, uma atrás da outra. O rádio faz parecido, só que com uma onda **invisível**, que anda pelo ar na **velocidade da luz**. A antena do rádio que fala **solta** essas ondas; a antena do rádio que ouve as **pega**.

Duas palavras ajudam:

- **Frequência** é **quantas ondas passam por segundo**. Ela se mede em **hertz** (Hz). **Megahertz (MHz)** quer dizer **um milhão de ondas por segundo**.
- **Comprimento de onda** é a **distância de uma crista à outra**, como de uma onda do lago à seguinte.

As duas andam juntas, como numa gangorra: **quanto maior a frequência, mais curta a onda** [NCVEC-TECH, T3B05]. Uma conta simples dá o tamanho: **comprimento da onda, em metros, é mais ou menos 300 dividido pela frequência em MHz** [NCVEC-TECH, T3B06]. Exemplo (conta desta cartilha): a **100 MHz**, a onda tem cerca de **3 m**.

A própria Anatel dá nome às faixas do radioamador pelo tamanho da onda: a "faixa de **2 metros**" vai de **144 a 148 MHz**, e a de "**70 centímetros**", de **430 a 440 MHz** [ANATEL-926, item 4.2]. Faça a conta: 300 ÷ 146 dá cerca de 2 m.

### 3.2 Por que a antena importa

A antena funciona melhor quando o tamanho dela **combina com o tamanho da onda**. Uma antena muito usada tem **um quarto** do comprimento da onda: a **antena de quarto de onda** [NCVEC-TECH, T9A04, T9A08]. Se você **encurta** uma antena, ela passa a "casar" com uma frequência **mais alta** [NCVEC-TECH, T9A05].

Exemplo (conta desta cartilha): o rádio comunicador de uso geral trabalha perto de **462 MHz** [ANATEL-14448, item 15.1.1]. A onda tem cerca de 300 ÷ 462 ≈ **0,65 m**, e um quarto dela, cerca de **16 cm**.

A antena curta e flexível dos rádios de mão (a "borrachinha") é **menos eficiente** que uma antena de quarto de onda completa [NCVEC-TECH, T9A04]. Mesmo assim, **no rádio comunicador, a antena não se troca**: o regulamento exige que ele use **só a antena que veio com ele** [ANATEL-680, art. 6º]. Trocar a antena para "ir mais longe" é sair da regra.

### 3.3 Até onde a onda chega

Há dois jeitos principais de a onda viajar:

- **Em linha reta, até o horizonte.** É o caminho do **VHF e do UHF**, as frequências mais altas, onde ficam o rádio comunicador (462 e 467 MHz) e as faixas de 2 metros e 70 centímetros. O sinal em UHF **raramente é ouvido além do horizonte de rádio**, porque **não volta** do alto da atmosfera [NCVEC-TECH, T3C01]. Esse horizonte fica **um pouco além** do horizonte que o olho vê, porque o ar curva de leve a onda [NCVEC-TECH, T3C11].
- **Rebatendo lá em cima.** Entre cerca de **50 km e mais de 500 km** de altura fica a **ionosfera**, uma camada de ar eletrizado pelo sol [BOM-HF]. Ela **curva e devolve à Terra** as ondas de **HF**, de **3 a 30 MHz**, e assim o sinal pode chegar **muito longe** [BOM-HF; NCVEC-TECH, T3C02]. Se a frequência é **alta demais**, a onda **atravessa** a ionosfera e vai embora [BOM-HF]. Esse caminho **muda com a hora, o dia, a estação do ano e o sol** [BOM-HF]: não é garantido.

O que isso quer dizer para a família (explicação desta cartilha, a partir das fontes acima): um rádio de mão fala com quem está **"à vista"** pelo rádio. **Morro, prédio e parede grossa** ficam no caminho da linha reta. Quanto **mais alto** está o rádio, **mais longe** fica o horizonte. Nenhuma fonte lida dá o **alcance em quilômetros** (seção 15.2): o fabricante anuncia números, mas **só o teste** diz até onde o seu par chega (Parte 4).

### 3.4 Ouvir não é transmitir

**Ouvir** (receber) é deixar a onda entrar. **Transmitir** é **soltar** onda no ar, e é isso que a lei controla: a estação que **transmite** precisa de **licença** e de **fiscalização** [LGT, art. 162], e o uso de qualquer frequência depende, em regra, de **autorização** da Anatel [LGT, art. 163].

A própria lei abre uma exceção: **não precisa de autorização** quem usa **equipamento de radiação restrita** definido pela Anatel [LGT, art. 163, § 2º, I]. É nesse grupo que entra o **rádio comunicador de uso geral** (Parte 2).

### 3.5 Palavras deste capítulo

- **MHz (megahertz):** um milhão de ondas por segundo.
- **VHF e UHF:** frequências altas, que andam em linha reta até o horizonte.
- **HF:** de 3 a 30 MHz; pode ir longe rebatendo na ionosfera [BOM-HF].
- **Radiação restrita:** aparelho de **pouca potência**, que a Anatel deixa usar **sem autorização**, desde que **certificado** [LGT, art. 163; ANATEL-680, art. 4º].
- **Certificação (homologação):** aprovação do aparelho pela Anatel. Sem ela, é **proibido usar** [LGT, art. 162, § 2º].
- **PX ou Rádio do Cidadão:** serviço em **27 MHz** que pede **cadastro** gratuito [GOV-PX].
- **COER:** o certificado do **radioamador**, obtido com **prova** [ANATEL-RGST, arts. 274 a 277].

---

## 4. Nível de dificuldade

Não há fonte que classifique a dificuldade. O que cada parte exige:

- **Entender a onda e a antena:** fácil, com a analogia do lago.
- **Usar um par de rádios comunicadores:** fácil. O difícil é **combinar antes** canal e código e **testar** (Cap. R1).
- **Rádio do Cidadão (PX):** médio. Pede **cadastro pela internet**, com conta gov.br, **antes** da crise [GOV-PX].
- **Radioamador:** difícil. Pede **estudo e prova** [ANATEL-RGST, art. 277].
- **Antena externa:** **não é para leigo**. A Cemig indica **técnico especializado** [CEMIG-ANT]; esta cartilha não ensina instalar.

---

## 5. Tempo estimado

| O quê | Tempo | Fonte |
|---|---|---|
| Cadastro do PX, do pedido até a dispensa | **até 30 dias corridos** | [GOV-PX] |
| Validade do COER | **sem prazo** (indeterminada) | [ANATEL-RGST, art. 275] |
| Testar o alcance do par de rádios | uma tarde, com tempo bom | requisito desta cartilha |
| Conferir pilhas e rádios | **uma vez por mês** | requisito desta cartilha |

Nenhuma fonte lida diz quanto tempo leva para estudar para a prova do radioamador (seção 15.2).

---

## 6. Materiais

- **Um par (ou mais) de rádios comunicadores de uso geral** **certificados pela Anatel** [LGT, art. 162, § 2º; ANATEL-680, art. 4º], que trabalham nas faixas de **462 e 467 MHz** [ANATEL-14448, item 15.1.1] (passos 5 a 8).
- De preferência, rádios que funcionam com **pilha comum** (AA ou AAA), e **pilhas de reserva** (requisito desta cartilha: pilha se compra em qualquer lugar e se guarda fácil).
- **Um rádio a pilha comum** (AM/FM), para **ouvir** notícias e avisos (Cap. B1, seção 6.1; Cap. R2).
- **Papel e lápis** para anotar **canal e código** combinados, colado no rádio ou guardado com ele (Cap. R1).
- **Saco plástico com fecho** para guardar o rádio e as pilhas longe da água (requisito desta cartilha).

**O que não entra:** rádio **sem certificação** da Anatel [LGT, art. 162, § 2º]; **antena** comprada à parte para o rádio comunicador [ANATEL-680, art. 6º]; **amplificador** de potência; **kit** para montar transmissor; rádio de radioamador para quem **não tem COER** [ANATEL-RGST, art. 274].

---

## 7. Ferramentas e alternativas

| Situação | Caminho legal | Observação |
|---|---|---|
| Falar com a família no bairro | **Rádio comunicador de uso geral**, certificado | Sem autorização nem taxa [LGT, art. 163, § 2º, I]; até **500 mW** [ANATEL-14448, item 15.1.3] |
| Falar mais longe, em 27 MHz | **Rádio do Cidadão (PX)** | **Cadastro** gratuito na Anatel **antes** de transmitir [GOV-PX] |
| Falar muito longe, com mais potência | **Radioamador** | **COER** com prova [ANATEL-RGST, arts. 274 a 277] |
| Só ouvir notícias | **Rádio a pilha AM/FM** | Ouvir não é transmitir (seção 3.4) |
| Celular sem sinal e sem rádio | **Apito, sino, porta em porta** | Cap. B1, passo 11; Cap. R4 |

---

## 8. Segurança

Este é o **resumo**. Cada aviso aparece também **dentro do passo**, antes dele (seção 9).

- **Ninguém sobe** em telhado, laje sem proteção, escada ou torre para pôr antena ou para "pegar melhor" o sinal (requisito desta cartilha). Na tempestade, a Defesa Civil manda **não subir** em lugar alto, como telhado e terraço [DC-RS-RAIOS].
- **Antena perto da rede elétrica mata.** Na área da Cemig, em dois anos, **sete pessoas se acidentaram** instalando antena e **duas morreram** [CEMIG-ANT]. Nos Estados Unidos, em abril de 1978, **oito pessoas morreram** em três acidentes com antena de **rádio PX**; em dois deles a antena encostou na rede ao ser erguida ou mudada de lugar [CPSC-1978]. A rede leva de **127 a 13.800 volts** [CEMIG-ANT].
- **Na tempestade, longe da antena** e dos aparelhos ligados na tomada; **não use celular no carregador** [DC-RS-RAIOS] (Parte 7).
- **Não abra o rádio.** Abrir aparelho para mexer dentro tem risco de choque [ARRL-ELEC], e a cartilha não ensina consertar nem modificar.
- **Nada de rádio sem certificação, potência a mais ou antena trocada** [LGT, art. 162, § 2º; ANATEL-680, art. 6º]. Além de proibido, pode **atrapalhar** serviços de emergência [ANATEL-680, art. 3º].
- **Pilhas:** do tipo que o fabricante manda, sem misturar novas e velhas (requisito desta cartilha). **Baterias de lítio** e carregadores: fora deste capítulo (seção 15.1).
- **Carregar rádio ou celular no carro ou no gerador:** se alguém sentir **dor de cabeça, tontura, enjoo ou sonolência** perto de motor ligado, pode ser **monóxido de carbono**: **192 na hora**; apague a chama, abra e leve todos para o ar livre (requisito desta cartilha; Cap. A1, seção 9.8; Cap. F4 e Cap. B3, seção 8).

### Quando PARAR

- O **tempo fechou**, com trovão ou relâmpago: pare de mexer em antena, cabo e rádio ligado na tomada [DC-RS-RAIOS].
- Alguém fala em **subir** em algum lugar para pôr antena: pare (requisito desta cartilha).
- O seu rádio **atrapalha** outro serviço (alguém avisa, ou você ouve que está "por cima" de outra conversa): **pare de transmitir na hora**, porque a lei manda cessar [ANATEL-680, art. 3º, § 1º].
- O rádio **esquenta**, **incha**, solta **cheiro ou fumaça**: desligue, se puder fazer isso sem se queimar, deixe-o longe de coisas que pegam fogo, **não abra** e não use mais (requisito desta cartilha).

### Quando PROCURAR AJUDA

**Fio de energia caído**, antena encostada na rede ou alguém que tocou nela: **não chegue perto** e **ligue 193** (Cap. S2, Parte 5). Avise também a empresa de energia (requisito desta cartilha). **Não tente afastar** a pessoa nem o fio (requisito desta cartilha).

**Alguém levou choque:** **Cap. S2, Parte 5** (desligar a chave geral antes de tocar, **192**, e RCP no **Cap. S1, Parte 3**).

**Em perigo de vida**, o primeiro caminho é o **telefone**: **192** (SAMU), **193** (Bombeiros), **199** (Defesa Civil) (Cap. A1, seção 10.1) e **190** (Polícia Militar) (Cap. B4, passo 17). Sem telefone, use o **seu rádio legal** (Parte 5).

---

## 9. Passo a passo

### Parte 1 — Saber o que você tem em casa

1. **Separe o que só ouve do que fala.** Rádio de pilha AM/FM, rádio do carro e aplicativo de rádio **só recebem**. Rádio comunicador ("walkie-talkie"), rádio PX e rádio de radioamador **transmitem** quando se aperta o botão de falar. Só os que transmitem entram nas regras deste capítulo [LGT, arts. 162 e 163].

2. **Ouça à vontade o que é para ouvir.** Rádio AM/FM e o canal do **seu próprio par** de rádios comunicadores são para isso (Cap. R2). Nenhuma fonte lida diz que ouvir **qualquer** frequência é livre (seção 15.2). Por isso: **não sintonize** de propósito frequência de polícia, bombeiro ou aviação (requisito desta cartilha) e, se ouvir por acaso, **não repasse** o que ouviu: divulgar conversa de rádio dirigida a outros é crime [CP-151, § 1º, II].

3. **Procure a certificação.** O rádio que transmite precisa ser **certificado pela Anatel**; sem isso, é **proibido usar** [LGT, art. 162, § 2º; ANATEL-680, art. 4º]. Uma pista no rádio comunicador: o aparelho ou o folheto de instruções deve trazer a frase "Este equipamento não tem direito à proteção contra interferência prejudicial e não pode causar interferência em sistemas devidamente autorizados" [ANATEL-680, art. 5º]. A frase sozinha **não prova** a certificação (seção 15.2). Na dúvida, **não transmita** com ele (requisito desta cartilha).

### Parte 2 — Escolher o par de rádios da família

4. **Escolha rádio comunicador de uso geral.** É o rádio feito para "comunicação de voz entre duas pessoas" [ANATEL-14448, item 15.1], nas faixas de **462,53 a 462,74 MHz** e **467,53 a 467,74 MHz**, com **26 canais** [ANATEL-14448, item 15.1.1], e potência de no máximo **500 mW** (meio watt) [ANATEL-14448, item 15.1.3]. Por ser de **radiação restrita** e certificado, **não precisa de autorização** nem de taxa [LGT, art. 163, § 2º, I].

5. **Não se guie pelo número de canais nem pela promessa de alcance.** Rádio vendido com outro número de canais ou feito para outro país pode trabalhar em **outra faixa** ou com **outra potência**; só vale o que é **certificado no Brasil** [LGT, art. 162, § 2º]. O "alcance de tantos quilômetros" da caixa **não é fonte** (seção 3.3).

6. **Prefira pilha comum.** Escolha rádios que funcionem com **pilha que se acha em qualquer mercado**, e tenha **pilhas de reserva** (requisito desta cartilha; Cap. B1, seção 6.1). Rádio que só carrega por cabo depende de energia: **Parte de Energia** (seção 15.1).

7. **Compre pelo menos dois iguais.** Dois rádios **do mesmo modelo** facilitam combinar canal e código e ensinar todos da casa (requisito desta cartilha).

> **⚠ Antes do passo 8.** **Não troque a antena** do rádio comunicador, **não abra** o aparelho e **não instale** nada para aumentar a potência. O rádio deve usar **só a antena que veio com ele** [ANATEL-680, art. 6º], e o limite é **500 mW** [ANATEL-14448, item 15.1.3].

8. **Deixe o rádio como veio de fábrica.** O que deixa o rádio legal é ele estar **como foi certificado** [ANATEL-680, arts. 4º e 6º]. Só o **radioamador com licença** pode modificar o próprio equipamento, e responde por isso [ANATEL-RGST, art. 283]; esta cartilha não ensina.

### Parte 3 — Usar sem atrapalhar ninguém

9. **Use o canal e o código combinados.** A família escolhe **um canal e um código** (o "tom" que o rádio chama de código, privacidade ou CTCSS), mais **um canal de reserva**, e anota tudo no plano (**Cap. R1**). O tom baixo, que não se ouve, pode ficar ligado o tempo todo enquanto se fala [ANATEL-14448, item 15.1.8].

10. **Fale como se o bairro inteiro ouvisse.** O canal é **dividido** com quem estiver perto. Não diga no rádio que a casa está **vazia**, onde fica a **comida guardada** ou o **dinheiro** (requisito desta cartilha). Nenhuma fonte lida explica se o código impede outra pessoa de ouvir (seção 15.2): trate a conversa como **pública**.

11. **Fale pouco e solte o botão.** Transmissões **curtas** deixam o canal livre. Quem está em qualquer canal deve dar **prioridade** às mensagens de emergência ligadas à **segurança da vida** [ANATEL-14448, item 15.1.10]. O jeito de chamar, falar e encerrar está no **Cap. R4**.

12. **Se atrapalhar, pare.** O rádio de radiação restrita **não pode causar interferência** em sistema autorizado e **não tem proteção** contra a interferência dos outros [ANATEL-680, art. 3º]. Se causar, deve **parar de funcionar imediatamente** [ANATEL-680, art. 3º, § 1º]. Mude para o canal de reserva (Cap. R1).

13. **Não ligue o rádio no telefone.** É **proibido** ligar o rádio comunicador às redes de telefonia [ANATEL-14448, item 15.1.9].

### Parte 4 — Testar o alcance antes da crise

> **⚠ Antes dos passos 14 a 17.** Teste **com tempo bom**, sem trovão. **Ninguém sobe** em telhado, laje sem proteção, muro, árvore, escada ou caixa d'água para "pegar mais longe" (requisito desta cartilha). Na rua, cuidado com o trânsito: quem fala no rádio **para** antes de falar.

14. **Combine o teste.** Uma pessoa fica em **casa**, outra vai até o **ponto de encontro** da família (Cap. B1, passo 8) e até a casa de **parentes e vizinhos** do plano (Cap. R1), com o rádio no **canal e no código combinados** (requisito desta cartilha).

15. **Fale de cada lugar e anote.** Em cada ponto, chame e espere resposta. Anote: **ouviu bem, ouviu mal ou não ouviu** (requisito desta cartilha). Esse papel é o **mapa de alcance** da família e vai junto com o plano (Cap. R1).

16. **Mude de lugar, não de rádio.** Onde não pegou, tente **ao lado**, **fora de casa**, **longe de parede grossa** ou numa **janela de andar alto**, **sem se debruçar** (requisito desta cartilha). Morro e prédio no meio cortam a linha reta (seção 3.3).

17. **Repita de tempos em tempos.** Prédio novo, árvore que cresceu e pilha fraca mudam o resultado (requisito desta cartilha). Refaça o teste quando revisar o plano da família (Cap. B1, passo 13).

### Parte 5 — Pedir socorro pelo rádio

> **⚠ Antes do passo 18.** **Telefone primeiro.** Se houver qualquer telefone que funcione: **192, 193, 199 ou 190** (seção 8, "Quando PROCURAR AJUDA"). Rádio comunicador **não fala** com o SAMU nem com os bombeiros.

18. **Peça socorro no seu canal legal.** O rádio comunicador **pode** ser usado para **enviar uma mensagem de emergência** [ANATEL-14448, item 15.1.7.2], e todos devem dar **prioridade** a ela em **qualquer canal** [ANATEL-14448, item 15.1.10]. No PX, quem está transmitindo deve dar **prioridade** e **deixar espaço entre as falas** para quem precisa pedir socorro [ANATEL-RGST, art. 289]. Diga **quem é, onde está e o que aconteceu**, e peça que alguém **ligue** para o número certo (requisito desta cartilha; frases prontas no **Cap. R4**).

19. **Não invada a frequência dos outros.** Nenhuma norma brasileira lida autoriza um leigo a falar em frequência de **polícia, bombeiro, aviação** ou **radioamador** por estar em perigo (seção 15.2). Use **só** o rádio e o canal que você pode usar (requisito desta cartilha). *Nota: há quem diga que "em perigo, vale qualquer frequência". O regulamento internacional admite qualquer meio à estação em perigo, mas foi feito para navios e aeronaves; não achamos norma brasileira que deixe um leigo fazer isso (Cap. R4, seção 15.1).*

20. **Ouviu um pedido de socorro? Abra espaço.** **Pare** a conversa, **deixe o canal livre** [ANATEL-14448, item 15.1.10; ANATEL-RGST, art. 289] e, se puder, **ligue** para o número certo e passe o que ouviu (requisito desta cartilha).

### Parte 6 — Ir mais longe dentro da lei: PX e radioamador

21. **Rádio do Cidadão (PX), em 27 MHz.** Serve para conversa, para comando à distância e para **atender emergência**, como catástrofe, incêndio e acidente [GOV-PX; ANATEL-RGST, art. 27]. **Não precisa de autorização**, mas precisa de um **cadastro simples e gratuito** no sistema **Mosaico** da Anatel, que gera a **dispensa de autorização**; pede conta **gov.br prata ou ouro** e leva **até 30 dias** [GOV-PX]. Pode usar quem tem **mais de 18 anos**, e **de 10 a 18 anos** com pedido do responsável [ANATEL-RGST, art. 286]. Cada estação recebe um **indicativo de chamada** da Anatel [ANATEL-RGST, art. 288].

22. **Faça o cadastro agora, não na crise.** Sem internet, não há cadastro. Se a família quer PX, **cadastre antes** e **só transmita depois** de receber a dispensa (requisito desta cartilha, com base em [GOV-PX]). *Nota: textos antigos falam em "licença" para o PX; a regra em vigor é o cadastro [GOV-PX; ANATEL-RGST]. Esta cartilha não dá canais nem potência do PX, por falta de norma vigente lida (seção 15.2).*

23. **Radioamador: é com prova.** Para ter estação de radioamador, a pessoa precisa do **COER**, que **qualquer pessoa** que mora no Brasil pode tirar, e que **não vence** [ANATEL-RGST, arts. 274 e 275]. Há três classes, por prova: **C** (técnica e ética, legislação, eletrônica e eletricidade básicas), **B** e **A** [ANATEL-RGST, art. 277]. A classe C pode usar até **100 W** [ANATEL-926, item 5.2], sempre **a menor potência que resolve** [ANATEL-926, item 5.1]. Para emergências, as comunicações dos radioamadores têm **prioridade** [ANATEL-926, item 6.4].

24. **Como começar no radioamador.** A prova hoje é **pela internet**, com inscrição no site da Anatel [ANATEL-3448]. Procure uma **associação de radioamadores** da sua cidade para estudar (requisito desta cartilha). **Até ter o COER e a autorização da Anatel, não transmita** em faixa de radioamador, nem com rádio emprestado [ANATEL-RGST, art. 274; LGT, art. 183].

25. **O que é proibido, em uma lista.** Transmitir **sem licença, sem cadastro ou fora da faixa** liberada; usar **rádio sem certificação** [LGT, art. 162, § 2º]; **trocar a antena** do rádio comunicador [ANATEL-680, art. 6º] ou passar de **500 mW** [ANATEL-14448, item 15.1.3]; **interferir** em sistema autorizado [ANATEL-680, art. 3º]; falar em frequência de **polícia, bombeiro ou aviação** (passo 19); **rádio pirata**. Fazer telecomunicação **clandestina** é **crime**, com pena de **detenção de 2 a 4 anos** [LGT, art. 183] e **perda dos equipamentos** [LGT, art. 184].

### Parte 7 — Antena, rede elétrica e raio

> **⚠ Antes dos passos 26 a 30.** **Ninguém sobe** em telhado, escada ou torre para pôr, arrumar ou tirar antena, em tempo algum (requisito desta cartilha). **Não toque** em antena ou fio que esteja **encostado** na rede elétrica: **193** (Cap. S2, Parte 5).

26. **Antena externa só por profissional, fora da crise.** A Cemig diz que o ideal é **contratar um técnico especializado** [CEMIG-ANT]. Esta cartilha **não ensina instalar** antena.

27. **Distância da rede: a maior das regras.** Se houver antena externa, ela fica **tão longe da rede** que, **caindo para qualquer lado**, fique a **mais de 3 m** de qualquer fio [CEMIG-ANT; NCVEC-TECH, T0B06], e a distância até o fio **nunca** é menor que **duas vezes a altura** da antena com o mastro [RSGB-SAFE]. *Nota: outra fonte aceita uma vez e meia a altura [CPSC-1978]; ficamos com a maior distância.* Bambu, cano, vara de pesca e mastro de madeira **não protegem** de choque [CEMIG-ANT; RSGB-SAFE].

28. **Antes da tempestade, solte o cabo.** Quando o tempo **ameaçar**, **antes do primeiro trovão**, desligue da tomada o rádio que usa energia da casa e **solte o cabo** da antena externa do aparelho (requisito desta cartilha, coerente com [DC-RS-RAIOS]).

29. **Durante a tempestade, não toque em nada disso.** Não fique na **rua** nem em área descampada, e fique **longe** de antena, de varal de metal e de portão de ferro; dentro de casa, **longe de tomadas** e de aparelhos ligados na rede, e **não use celular no carregador** [DC-RS-RAIOS]. Use só o rádio **a pilha**, longe da janela (requisito desta cartilha). Se o tempo fechou antes de soltar o cabo, **deixe como está** e afaste-se (requisito desta cartilha).

30. **Antena caiu na rede?** Afaste todos, **não chegue perto** do fio nem da antena, **ligue 193** e avise a empresa de energia (Cap. S2, Parte 5; requisito desta cartilha).

### Parte 8 — Pilhas e energia do rádio

31. **Pilhas de reserva, conferidas.** Guarde pilhas novas **na embalagem**, em lugar seco, e **teste os rádios uma vez por mês** (requisito desta cartilha).

32. **Tire as pilhas do rádio guardado.** Rádio que vai ficar muito tempo parado fica **sem pilhas**, para não vazar (requisito desta cartilha). Pilha **vazada**: não toque com a mão (requisito desta cartilha).

33. **Bateria de lítio e carregador: outro capítulo.** Rádio com bateria recarregável e carregamento por placa solar ou cabo: **Cap. E4**, Partes 3 e 4 (seção 15.1).

34. **Nunca carregue no carro ou no gerador em lugar fechado.** Motor ligado solta monóxido de carbono (Cap. A1, seção 9.8). Sinais em alguém por perto: **192 na hora**; apague a chama, abra e leve todos para o ar livre (requisito desta cartilha; Cap. F4 e Cap. B3, seção 8).

---

## 10. Desenhos e esquemas

- **Fig. R3.1 — A onda e o seu tamanho** (seção 3.1). Pedra caindo num lago, com ondas em roda; ao lado, duas ondas desenhadas como linhas, uma longa ("frequência baixa") e uma curta ("frequência alta"), com a régua "crista a crista" e a conta "300 ÷ MHz ≈ metros".
- **Fig. R3.2 — Até o horizonte ou rebatendo no céu** (seção 3.3; passos 14 a 16). Curva da Terra com dois rádios de mão ligados por uma linha reta até o horizonte; um morro no meio cortando outra linha. Em cima, a ionosfera como uma faixa, com uma onda de HF subindo e voltando longe, e uma onda de frequência alta passando reto para o espaço.
- **Fig. R3.3 — Ouvir e transmitir: o que precisa de quê** (passos 1 a 4 e 21 a 25). Quadro com quatro colunas: rádio AM/FM (só ouve); rádio comunicador certificado (sem autorização, até 500 mW, antena original); PX 27 MHz (cadastro antes); radioamador (COER com prova). Embaixo, riscados com X: rádio sem certificação, antena trocada, amplificador, frequência de polícia e bombeiro.
- **Fig. R3.4 — Mapa de alcance da família** (passos 14 a 17). Planta simples do bairro com a casa, o ponto de encontro e a casa de um parente e a de um vizinho atrás do morro, cada um com um sinal de "ouviu bem", "ouviu mal" ou "não ouviu"; uma pessoa testando dentro de um cômodo do andar alto, longe da janela.
- **Fig. R3.5 — Antena e rede elétrica** (passos 26 a 30). Casa com mastro de antena tombando, desenhado em arco, mostrando que mesmo caído fica a mais de 3 m do fio; marca "pelo menos 2 vezes a altura" até o poste. Ao lado, escada encostada perto da rede, riscada com X, sem ninguém nela.
- **Fig. R3.6 — Tempestade: longe da antena** (passos 28 e 29). Antes: mão soltando o cabo da antena do rádio, com céu escurecendo. Durante: família no meio do cômodo, longe da janela e da tomada, com rádio a pilha; celular no carregador riscado com X; lá fora, a antena com a palavra "longe".

---

## 11. Testes e validação

- [ ] Todos os rádios que transmitem são **certificados** pela Anatel (passo 3) [LGT, art. 162, § 2º].
- [ ] O par de rádios comunicadores tem a **antena original** e nada foi aberto ou ligado nele (passo 8) [ANATEL-680, art. 6º].
- [ ] **Canal, código e canal de reserva** estão anotados no plano e colados no rádio (passo 9; Cap. R1).
- [ ] O **mapa de alcance** foi feito com tempo bom, sem ninguém subir (passos 14 a 16).
- [ ] Todos da casa sabem **pedir socorro** no canal combinado e sabem os números **192, 193, 199 e 190** (Parte 5).
- [ ] Se a família usa PX, o **cadastro na Anatel** saiu antes de transmitir (passo 22) [GOV-PX].
- [ ] Nenhuma antena fica a menos de **duas vezes a altura** de um fio, nem a menos de **3 m** dele se cair (passo 27) [RSGB-SAFE; CEMIG-ANT].
- [ ] Pilhas de reserva conferidas no mês (passo 31).

---

## 12. Problemas comuns

| Problema | O que fazer | Fonte |
|---|---|---|
| O outro rádio não ouve | Confira **canal e código** iguais; troque as pilhas; mude de lugar, não de antena | [ANATEL-680, art. 6º]; Cap. R1 |
| Pega em casa e não pega no ponto de encontro | Morro ou prédio no caminho; teste outro ponto e anote no mapa | seção 3.3 [NCVEC-TECH, T3C01] |
| Alguém sugere "antena melhor" para o rádio comunicador | Não: só a antena original | [ANATEL-680, art. 6º] |
| Outra conversa entra no seu canal | O canal é dividido; mude para o canal de reserva | [ANATEL-680, art. 3º]; Cap. R1 |
| Ouviu pedido de socorro | Pare de falar, deixe o canal livre e ligue para o número certo | [ANATEL-14448, item 15.1.10] |
| Quer falar mais longe | PX com cadastro ou radioamador com COER; nunca mais potência no rádio comunicador | [GOV-PX; ANATEL-RGST, art. 274; ANATEL-14448, item 15.1.3] |
| Rádio comprado sem saber se é certificado | Não transmita com ele | [LGT, art. 162, § 2º] |
| Pilha vazou dentro do rádio | Não toque com a mão; não abra o rádio | requisito desta cartilha; [ARRL-ELEC] |
| Começou a trovejar com a antena externa ligada | Não mexa mais; afaste-se da antena e da tomada | [DC-RS-RAIOS] |

---

## 13. Manutenção e armazenamento

- **Todo mês:** ligue os rádios, fale de um cômodo para o outro e confira as pilhas (requisito desta cartilha).
- **Rádio guardado:** sem pilhas, num **saco plástico fechado**, longe de calor e de umidade, junto com o papel do **canal e código** (requisito desta cartilha).
- **Pilhas:** na embalagem, em lugar seco; não misture novas e velhas no mesmo aparelho (requisito desta cartilha).
- **A cada revisão do plano da família:** refaça o **mapa de alcance** (passo 17; Cap. B1, passo 13).
- **Antena externa:** só profissional mexe, e só com tempo bom [CEMIG-ANT].

---

## 14. Variações

**Radioamador como serviço à comunidade.** O regulamento deixa ter estação de radioamador também **associações de radioamadores**, **escolas e universidades**, **escoteiros** e **entidades de defesa civil** [ANATEL-RGST, art. 274]. Um grupo do bairro ou um abrigo coletivo (Cap. B4) pode procurar uma dessas entidades antes da crise, em vez de cada família tentar sozinha (requisito desta cartilha).

**Radioamador no PX.** Quem já tem licença de radioamador pode operar no PX **sem cadastro próprio** [ANATEL-RGST, art. 287].

**Faixas pelo tamanho da onda.** Para quem vai estudar para o COER: as faixas do radioamador têm nome em metros, como "**40 metros**" (HF), "**2 metros**" e "**70 centímetros**" [ANATEL-926, item 4.2], e a conta 300 ÷ MHz da seção 3.1 ajuda a entender esses nomes [NCVEC-TECH, T3B06, T3B07].

---

## 15. Limitações

### 15.1 O que esta cartilha não ensina, e por quê

- **Montar transmissor, amplificador ou antena**, e **modificar rádio**: é proibido para quem não é radioamador licenciado [LGT, art. 162, § 2º; ANATEL-680, art. 6º; ANATEL-RGST, art. 283], e pode atrapalhar resgates.
- **Instalar antena externa:** as mortes registradas vieram justamente da instalação [CEMIG-ANT; CPSC-1978]. A fonte brasileira indica técnico especializado [CEMIG-ANT]. Para-raios de cabo de antena também é serviço de profissional [NCVEC-TECH, T0A07].
- **Subir em telhado, escada ou torre:** as fontes de radioamador admitem subir em torre com treino e ajudante [NCVEC-TECH, T0B02, T0B03; CPSC-1978]; esta cartilha não, em tempo algum.
- **Afastar com vara a pessoa que levou choque:** consta em fonte estrangeira [RSGB-SAFE]; esta cartilha manda **não chegar perto** e ligar **193** (Cap. S2, Parte 5).
- **Ouvir polícia, bombeiro ou aviação:** não achamos regra clara sobre só ouvir (seção 15.2).
- **Baterias de lítio, carregadores e placa solar:** estão no Cap. E4.
- **Consertar rádio:** abrir o aparelho tem risco de choque [ARRL-ELEC].

### 15.2 Lacunas de fonte

- **Alcance em quilômetros:** nenhuma fonte lida dá número para rádio comunicador, PX ou VHF. Por isso o teste do mapa de alcance (Parte 4).
- **Canais e potência do PX:** não achamos norma em vigor com esses números. Por isso não damos canal de emergência do PX.
- **Ouvir é livre?** A lei pede licença para quem **transmite** [LGT, art. 162], mas não achamos regra clara sobre só ouvir outros serviços. A mesma lei põe a **recepção** na definição de telecomunicação [LGT, art. 60, § 1º], e o Código Penal pune quem **divulga** conversa de rádio dirigida a outros [CP-151, § 1º, II] e quem instala ou usa aparelho de rádio **sem cumprir a lei** [CP-151, § 1º, IV]. Por isso o passo 2 manda **não sintonizar**.
- **O código do rádio comunicador:** a norma fala dos tons [ANATEL-14448, item 15.1.8], mas não diz se impedem outros de ouvir. Tratamos a conversa como pública.
- **Pedido de socorro em qualquer frequência:** não lemos norma brasileira que autorize. O regulamento da UIT foi lido para o Cap. R4 e vale para navios e aeronaves (Cap. R4, seção 15.1). Por isso o socorro fica **só no canal legal**; a palavra "MAYDAY" e o jeito de pedir socorro estão no **Cap. R4, Parte 9**.
- **Selo da Anatel:** não lemos como ele é nem como consultar o código do aparelho.
- **Radioamador:** o Ato da Anatel de 2026 não revoga o Ato 926: cita-o como a norma de faixas e potência [ANATEL-3448-ATO, itens 2.11 e 7.5]. A cartilha da Anatel não foi lida (bloqueio do site). Detalhes da prova, número de questões e tempo de estudo ficaram fora. A associação nacional de radioamadores não foi citada: o site estava com links estranhos injetados.
- **Raio:** a cartilha original do INPE não foi lida, só o folheto da Defesa Civil do RS baseado nela. Soltar o cabo antes da tempestade é requisito nosso.
- **ARRL:** a página de segurança elétrica cita um livro que não lemos.

---

## 16. Fontes e leituras

Formato: autor ou instituição; título; data; URL; licença; chave de citação. Lidas por nós em 2026-12-05. Normas e leis foram só **parafraseadas**, salvo a frase do art. 5º da Res. 680, citada para o leitor reconhecê-la. **Nenhuma fonte tem licença compatível com CC BY 4.0 para cópia:** texto, tabelas e desenhos deste capítulo são nossos, usando só os fatos.

**Lei e Anatel**

- Presidência da República. *Lei nº 9.472, de 16 de julho de 1997* (Lei Geral de Telecomunicações), arts. 60, § 1º, 162, 163, 183 e 184, texto compilado. https://www.planalto.gov.br/ccivil_03/leis/l9472.htm; ato oficial — [LGT]
- Presidência da República. *Decreto-Lei nº 2.848, de 7 de dezembro de 1940* (Código Penal), art. 151, § 1º, II e IV (violação de comunicação radioelétrica; estação ou aparelho radioelétrico sem observância de disposição legal), texto compilado, conferido em 2026-12-06. https://www.planalto.gov.br/ccivil_03/decreto-lei/del2848compilado.htm; ato oficial, só paráfrase — [CP-151]
- Anatel. *Resolução nº 680, de 27 de junho de 2017* (Regulamento sobre Equipamentos de Radiocomunicação de Radiação Restrita), com alterações; os artigos citados são os do **Anexo** (Regulamento); texto compilado atualizado em 12 nov. 2026. https://informacoes.anatel.gov.br/legislacao/resolucoes/2017/936-resolucao-680; ato oficial — [ANATEL-680]
- Anatel. *Ato nº 14.448, de 4 de dezembro de 2017* (Requisitos Técnicos para Avaliação da Conformidade de Equipamentos de Radiação Restrita), item 15; texto compilado atualizado em 14 out. 2025. https://informacoes.anatel.gov.br/legislacao/atos-de-certificacao-de-produtos/2017/1139-ato-14448; ato oficial — [ANATEL-14448]
- Anatel. *Resolução nº 777, de 28 de abril de 2025* (Regulamento Geral dos Serviços de Telecomunicações), arts. 26, 27 e 274 a 289; atualizado em 3 dez. 2026. https://informacoes.anatel.gov.br/legislacao/resolucoes/2025/2022-resolucao-777; ato oficial — [ANATEL-RGST]
- Anatel. *Ato nº 926, de 1º de fevereiro de 2024* (Requisitos Técnicos e Operacionais do Serviço de Radioamador), itens 4 a 6. https://informacoes.anatel.gov.br/legislacao/atos-de-requisitos-tecnicos-de-gestao-do-espectro/2024/1919-ato-926; ato oficial — [ANATEL-926]
- Anatel. *Prova online — Manual de instruções do candidato*, versão 2026-04.1 (cita o Ato nº 3.448, de 11 mar. 2026). https://sistemas.anatel.gov.br/anexar-api/publico/anexos/download/0a5f21136202dc8e4135caab170cfb45; licença não declarada — [ANATEL-3448]
- Anatel (SOR). *Ato nº 3.448, de 11 de março de 2026* (Requisitos Operacionais para o Serviço de Radioamador), itens 2.11 e 7.5. Boletim de Serviço Eletrônico e DOU 13/3/2026; lido no portal de legislação da Anatel ("não substitui o publicado no DOU"): https://informacoes.anatel.gov.br/legislacao/atos-de-requisitos-operacionais-de-outorga-e-licenciamento/2148-ato-3448-26; ato oficial — [ANATEL-3448-ATO]
- Anatel / gov.br. *Obter Serviço Rádio do Cidadão*. Sem data na página. https://www.gov.br/pt-br/servicos/obter-servico-radio-do-cidadao; licença não declarada — [GOV-PX]

**Segurança no Brasil**

- Agência Minas, com orientações da Cemig. *Cemig dá dicas de segurança para quem vai instalar antena externa*. 26 jan. 2017. https://www.agenciaminas.mg.gov.br/noticia/cemig-da-dicas-de-seguranca-para-quem-vai-instalar-antena-externa-2015; licença não declarada — [CEMIG-ANT]
- Defesa Civil do Rio Grande do Sul, com informações da cartilha "Proteção contra raios" do ELAT/INPE. *Saiba como agir em caso de descargas elétricas* (folder). Fev. 2026. https://defesacivil.rs.gov.br/upload/arquivos/202602/25125014-folder-descargas-eletricas.pdf; licença não declarada — [DC-RS-RAIOS]

**Física do rádio**

- NCVEC Question Pool Committee (EUA). *2026-2030 Technician Class Question Pool*, Element 2, errata de 19 fev. 2026 (questões T0A07, T0B02 a T0B06, T3B05 a T3B07, T3C01, T3C02, T3C11, T9A04, T9A05, T9A08). https://ncvec.org/index.php/2026-2030-technician-question-pool; licença a conferir; usado só para fatos — [NCVEC-TECH]
- Bureau of Meteorology, Space Weather Services (Austrália). *Introduction to HF Radio Propagation*. Sem data. https://www.sws.bom.gov.au/Category/Educational/Other%20Topics/Radio%20Communication/Intro%20to%20HF%20Radio.pdf; © Commonwealth of Australia — [BOM-HF]

**Segurança no exterior**

- Radio Society of Great Britain. *Antenna Safety*. Sem data (© 2026). https://rsgb.org/main/get-started-in-amateur-radio/antennas/antenna-safety/; © RSGB — [RSGB-SAFE]
- U.S. Consumer Product Safety Commission. *Eight Killed In CB Antenna Accidents* (comunicado 78-031). 1º maio 1978. https://cpsc.gov/Newsroom/News-Releases/1978/Eight-Killed-In-CB-Antenna-Accidents; governo dos EUA — [CPSC-1978]
- American Radio Relay League. *Electrical Safety*. Sem data. https://www.arrl.org/electrical-safety; © ARRL; lida parcialmente (cita livro não lido) — [ARRL-ELEC]

---

## Registro editorial

*Seção interna. Não vai para o leitor.*

### v0.1 (2026-12-05)

**Base:** dossiê `pesquisa/R-R3-fontes.md` (rodada 1; 12 chaves ✅, 2 🟡: [ANATEL-3448], usada só para "prova online", e [ARRL-ELEC], usada só para "não abra o rádio"; [LABRE] ❌ fora). Conferidos nos downloads: Ato 14.448, itens 15.1.1, 15.1.3, 15.1.7.2 e 15.1.10; RGST, art. 289; LGT, art. 163, § 2º, I. Remissões conferidas no repositório: A1, seções 9.8 e 10.1; B1, seção 6.1 e passos 2, 8, 11 e 13; B3, seção 8; B4, passo 17; F4, seção 8; S1, Parte 3; S2, Parte 5. Os Caps. R1, R2 e R4 ainda não existem: remissões a conferir quando forem escritos. Telefones: 192, 193 e 199 vêm do A1 (10.1); 190 do B4 (passo 17); não há fonte deles neste dossiê. Gravado em partes.

**Divergências resolvidas pela regra da mais cautelosa e mais legal** (com nota no texto):

1. D1 socorro: só no canal do próprio rádio legal e pelo telefone; nota sobre "qualquer frequência" (passo 19).
2. D2 PX: cadastro, não licença; cadastrar antes da crise (passo 22).
3. D3 distância da rede: mais de 3 m se cair e pelo menos 2 vezes a altura; 1,5 vez em nota (passo 27).
4. D4 raio: soltar o cabo antes; durante, não tocar (passos 28 e 29).
5. D5 subir: ninguém sobe (seção 8; Parte 7; 15.1).
6. D6 alcance: sem número; teste (Parte 4).

**Requisitos desta cartilha (sem frase direta na fonte):** não sintonizar polícia, bombeiro, aviação e não repassar; na dúvida sobre certificação, não transmitir; pilha comum e reserva; dois rádios iguais; falar como se fosse público; mapa de alcance e o método do teste; testar na janela sem se debruçar; dizer quem, onde e o quê e pedir que liguem; avisar a empresa de energia; não afastar fio nem pessoa; soltar o cabo antes da tempestade; rádio a pilha longe da janela; pilhas fora do rádio guardado, pilha vazada sem tocar, teste mensal; procurar associação de radioamadores; grupo do bairro procura entidade (seção 14); desligar rádio que esquenta.

**Cortado por falta de fonte ou por regra da cartilha:** alcance em km; canal 9 e canais e potência do PX; MAYDAY e SOS; aparência do selo; número de questões e nota da prova do COER; nome da LABRE e rede de emergência de radioamadores; valor da multa da LGT; quarto de onda real de 48 cm (detalhe técnico); FRS/GMRS dos EUA; Anexo I da Res. 680 (tabela desalinhada); SMS 40199 tratado só por remissão ao B1 e ao R2.

**Decisões que dependem do autor:**

1. **Baterias de lítio:** a tarefa mandava remeter ao E2, mas o E2 é o gerador de bancada e a decisão 4 da Parte de Energia tirou baterias de E1 a E3. A v0.1 remete ao "capítulo de baterias, ainda não escrito" (passo 33; 15.1). Confirmar destino.
2. **Frase do art. 5º da Res. 680** citada literalmente (passo 3), para o leitor reconhecê-la. Confirmar.
3. **Ouvir:** a v0.1 manda não sintonizar polícia, bombeiro e aviação e não repassar, sem fonte (passo 2). Confirmar ou pedir pesquisa (CF, art. 5º, XII; LGT).
4. **Frase do monóxido** usada com "apague a chama" também para motor de carro e gerador (passos 34 e seção 8), como manda a regra; avaliar se "desligue o motor" fica melhor.

**Pendências antes de publicar:** ler o Ato 3.448/2026 e a cartilha da Anatel sobre radioamador; confirmar vigência dos arts. 274 a 289 do RGST frente aos acórdãos de prorrogação; ler a cartilha do ELAT/INPE; conferir a licença do banco NCVEC; achar norma vigente do PX.

### Revisão cética 2026-12-05

**Conferido nos downloads:** Res. 680, Anexo, arts. 3º (e § 1º, renumerado pela Res. 760/2023), 4º, 5º e 6º, sem marca de revogação (os arts. 3º, 5º e 6º revogados pela Res. 792/2026 são os **da Resolução**, não os do Anexo); Ato 14.448, item 15 inteiro (faixas, Tabela XII com 26 canais, 500 mW, 15.1.7.2, 15.1.8, 15.1.9, 15.1.10); LGT, arts. 162, § 2º, 163, § 2º, I, 183 e 184 (parágrafo único com redação da Lei 15.181/2025); RGST, arts. 27, 274, 275, 277, 283, 286 a 289; Ato 926, itens 4.2 (2 m = 144–148 MHz; 70 cm = 430–440 MHz; 40 m), 5.1, 5.2 e 6.4, sem marca de revogação (atualizado em 5/3/2024); folder DC-RS. Contas (300 ÷ 462 ≈ 0,65 m; ÷ 4 ≈ 16 cm; 300 ÷ 100 = 3 m) certas. Remissões A1 9.8 e 10.1, B1 6.1 e passos 2, 8, 11, 13, B3 e F4 seção 8, B4 passo 17, S1 Parte 3, S2 Parte 5 conferidas.

**Corrigido:**

1. (Alta) **R1 não tem canal nem código de rádio** (conferido no R1): o "Antes de começar" dizia que estavam lá. Agora o canal e o código se escolhem no passo 9 e se anotam no plano do R1.
2. (Média, legal) Seção 2: "transmitir fora das regras é crime" generalizava o art. 183; agora "transmitir sem a autorização exigida é crime" [LGT, arts. 183 e 184]. Trocar antena ou passar de 500 mW é proibido, mas não lemos que seja crime.
3. (Média, legal) Passo 24: o COER sozinho não basta; precisa também da autorização (RGST, arts. 274 e 275).
4. (Média, segurança) Passo 28: soltar o cabo "antes do primeiro trovão", para não haver mão no cabo com raio por perto.
5. (Média, segurança) Passo 29: acrescentado "não fique na rua nem em área descampada" [DC-RS-RAIOS]; o R4 remete aqui.
6. (Média, segurança) "Quando PARAR": rádio que incha ou solta fumaça não manda mais "tirar as pilhas" (mexer em bateria inchada é risco sem fonte); agora desligar se der, afastar do que queima, não abrir, não usar.
7. (Média, coerência) Passo 19 e 15.2 diziam que não havia fonte de "qualquer frequência" nem de MAYDAY; o R4 leu a UIT (n. 4.9 e 32.13BA). Texto alinhado ao R4: a regra internacional existe, mas é para navios e aeronaves; socorro só no canal legal; MAYDAY fica no R4.
8. (Baixa) Seção 16: os artigos da Res. 680 são os do Anexo.

**Não corrigido (para o autor):** decisões 1 a 4 da v0.1 continuam abertas. Sobre a 4: o **R1 já acrescenta "Desligue o motor."** depois da frase única (R1, seção 8); convém decidir uma forma só para R1, R3 e R4. Vigência do Ato 926 frente ao Ato 3.448/2026 não confirmada (o 3.448 não foi lido e pode tê-lo alterado): os 100 W da classe C e o item 6.4 dependem disso. Os números 190 a 199 vêm por remissão (A1, B4); o R1, passo 15, tem fonte da Anatel para os quatro e seria a remissão mais forte.

### Fechamento 2026-12-05

- Seção 10, Fig. R3.5: saiu a pessoa em cima do telhado; fica só a escada encostada perto da rede, riscada, sem ninguém (regra: o errado só como objeto riscado; ninguém em telhado ou escada).
- Seção 10, Fig. R3.6: saiu a pessoa perto da antena; fica o celular no carregador riscado e a antena com a palavra "longe".
- "Antes de começar": telefones agora remetem ao **R1, passo 15** (fonte [ANATEL-SUP]) em vez de A1 10.1 e B4 17, como sugeriu a revisão cética. A seção 8 continua com A1 10.1 e B4 17, que também valem.

### Decisões do autor 2026-12-05

Decisões da lista do `editorial/R-INDICE.md`, seção 5 (ver "DECISÕES DO AUTOR (2026-12-05)" no fim daquele arquivo).

- **1 (MAYDAY):** coerente com o R4: socorro só no canal legal; a regra da UIT é de navios e aeronaves (passo 19, 15.2); MAYDAY e o português obrigatório ficam no R4, passo 35.
- **2 (ouvir outros serviços):** passo 2: "não sintonize" segue como requisito desta cartilha; "não repasse" agora tem fonte [CP-151, § 1º, II] (divulgar comunicação de rádio dirigida a terceiro). 15.1 e 15.2 ajustadas. Nova chave [CP-151].
- **4 (baterias):** passo 33 e 15.1 apontam o "capítulo de baterias, previsto"; pilhas comuns continuam na Parte 8.
- **11 (frase literal do art. 5º da Res. 680):** mantida.
- **Ato 926 x Ato 3.448/2026:** lido o Ato 3.448 no portal de legislação da Anatel. Ele aprova os requisitos **operacionais** do serviço, não tem artigo de revogação e cita o Ato 926 como referência (item 2.11) e como a norma de faixas, emissões e potências (item 7.5). A página do Ato 926 no mesmo portal não traz marca de revogação. A citação [ANATEL-926] (itens 4.2, 5.1, 5.2, 6.4) fica; nova chave [ANATEL-3448-ATO] na 15.2; a entrada [ANATEL-3448] (manual da prova) deixou de dizer "não lido".
- **Contagem:** 5.655 → **5.684**.

**Ajuste do editor 2026-12-05: remissão ao E4.** Passo 33: "Cap. E4, Partes 3 e 4"; 15.1: "estão no Cap. E4". A Parte 8 (pilhas comuns do rádio) fica como está. Contagem: 5.694 → **5.678**.

### Rodada de pendências 2026-12-06

- **Letra do Código Penal, art. 151: CONFIRMADO, com acréscimo.** Texto compilado baixado do Planalto em 2026-12-06 (HTML, latin-1). § 1º, II: "quem indevidamente divulga, transmite a outrem ou utiliza abusivamente comunicação telegráfica ou radioelétrica dirigida a terceiro, ou conversação telefônica entre outras pessoas" (igual à paráfrase do passo 2 e da 15.2); § 1º, IV: "quem instala ou utiliza estação ou aparelho radioelétrico, sem observância de disposição legal"; sem nota de revogação na página. Pena do caput: detenção de 1 a 6 meses ou multa (não entrou). § 4º: ação depende de representação, salvo § 1º, IV e § 3º.
- **LGT sobre só escutar: CONFIRMADO SEM REGRA EXPRESSA.** Texto compilado baixado do Planalto: art. 60, § 1º define telecomunicação como "a transmissão, emissão ou recepção" por radioeletricidade; arts. 162 e 163 tratam de estação **transmissora** e de uso de radiofrequência; art. 3º, V garante ao usuário "a inviolabilidade e o segredo de sua comunicação". Nenhum artigo diz se o leigo pode ou não **só ouvir** polícia, bombeiro ou aviação. Mudou: 15.2 cita art. 60, § 1º e CP, § 1º, IV como motivo de manter o "não sintonize" (requisito desta cartilha, passo 2, sem mudança). Seção 16: artigos acrescentados às chaves [LGT] e [CP-151].
- Contagem: 5.678 → **5.716**.
