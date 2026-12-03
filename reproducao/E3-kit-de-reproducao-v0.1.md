# Kit de reprodução — Gerador com motor de passo (Cap. E3)

**O Novo Mundo · Parte de Energia e eletricidade**
Kit v0.1 · 2026-11-25 · acompanha os capítulos E1 e E3 **v0.3**

---

## 1. O que estamos pedindo

*O Novo Mundo* é um manual aberto de autonomia, escrito para quem não tem formação técnica. O capítulo E3 ensina a tirar eletricidade de um motor de passo reaproveitado. Hoje ele tem o selo **"Documentado"**: tudo vem de fontes publicadas, mas **ninguém construiu o gerador**. Por isso faltam partes que nenhuma fonte cobre, sobretudo **a manivela**.

Pedimos que você:

1. **construa** o gerador seguindo o texto do Cap. E3 (v0.3), **criando e documentando** a base, a fixação do motor e a manivela;
2. **meça** o que está pedido na seção 4 e preencha a ficha da seção 6;
3. **conte onde o texto falhou**: passos confusos, peças que faltaram, avisos no lugar errado.

Se o resultado for completo e reproduzível, o capítulo passa a **"Testado"**, com crédito a você (seção 8).

**Não estamos pedindo:** carregar celular, pilha ou bateria; ligar qualquer coisa na tomada; girar com furadeira ou motor. Essas coisas estão **fora** do escopo e não entram no teste.

---

## 2. Quem pode reproduzir

- Um **adulto** com experiência prática em montagem mecânica simples (furar, parafusar, prender peças numa base) **e** em eletrônica básica (identificar diodo e LED, usar multímetro, montar em barra de conectores).
- Se você usa **marca-passo ou CDI**, não participe sem antes falar com o seu cardiologista (Cap. E1, seção 4.3).
- **Crianças não participam** da montagem nem do giro.

---

## 3. O que você vai precisar

Tudo o que está nas seções 6 e 7 do Cap. E3, mais:

- **multímetro digital** (obrigatório);
- **cronômetro** (o do celular serve) para contar a rotação (Cap. E1, seção 6.4);
- **celular ou câmera** para fotos;
- material da **sua escolha** para a base, a fixação e a manivela. Anote tudo (seção 5);
- **opcional:** osciloscópio, se você tiver. Ele responde à pergunta P6.

---

## 4. As perguntas que o seu teste responde

São as lacunas que o capítulo declara (E3, seção 15.2). Responda as que puder; P1 a P5 são as mais importantes.

| # | Pergunta | Como responder |
|---|---|---|
| **P1** | Como prender o motor na base e fixar a manivela no eixo, de um jeito que **passe no teste de puxar e torcer** (E3, passos 8–10)? | Desenho à mão com medidas reais, lista de peças, fotos de cada etapa e o resultado do teste de puxar e torcer antes de **cada** sessão de giro. |
| **P2** | De que aparelho saiu o motor, onde ele ficava e quanto deu de trabalho tirá-lo? | Marca e modelo do aparelho, foto do motor no lugar, etiqueta do motor (se houver) e riscos que você encontrou. |
| **P3** | Quanto o motor gera girado à mão, **em vazio**? | Tensão contínua na saída da ponte (E3, passo 16) em 3 ritmos, com a rotação contada. Cada medida 3 vezes. |
| **P4** | Quanto ele entrega **com carga**? | Tensão com resistor (E3, seção 11.3) em ritmo constante; valor **medido** do resistor; potência por P = V² ÷ R. |
| **P5** | O LED acende? Em que ritmo? | E3, passo 17 e seção 11.4: resistor usado, sim/fraco/não em cada ritmo. |
| P6 | Quanto a leitura do multímetro fica abaixo do pico? *(só com osciloscópio)* | No mesmo ritmo, compare o pico do osciloscópio com a leitura do multímetro em tensão contínua; foto da tela. |
| P7 | O motor de **6 fios** funciona como o texto diz (só as pontas)? *(se tiver um)* | Repita P3 com um motor de 6 fios. |
| P8 | O esforço muda com a carga, como diz o teste de Lenz (Cap. E1, seção 6.5)? | Sua descrição. Não precisa de número. |

**Regra das medições:** anote o que **o aparelho mostrou**, inclusive quando der zero, der errado ou não fizer sentido. Um resultado ruim, bem registrado, vale tanto quanto um bom.

---

## 5. O que registrar além dos números

- **Fotos:** motor no aparelho; motor solto com os fios; medição das bobinas; ponte montada (de cima, legível); base e manivela (3 ângulos); montagem completa; o LED aceso; cada medição com o visor legível.
- **Materiais e onde comprou**, com preço aproximado e data.
- **Ferramentas** usadas.
- **Tempo** de cada parte: tirar o motor, achar as bobinas, ponte, base e manivela, medições.
- **Condições:** data, local (cidade basta), temperatura ambiente aproximada, quem girou e se é destro ou canhoto.
- **Falhas e correções:** o que deu errado, como você percebeu e o que fez.
- **Texto:** para cada passo do Cap. E3, marque "ok", "confuso" (diga por quê) ou "faltou algo" (diga o quê).

---

## 6. Ficha de registro

Use a ficha do Cap. E1, seção 8, com a do Cap. E3, seção 11.5, e complete esta:

**Identificação**

| Item | Anotação |
|---|---|
| Data(s) do teste | |
| Aparelho de origem do motor (marca/modelo) | |
| Etiqueta do motor (se houver) | |
| Número de fios · dá trancos? | |
| Resistência bobina A / bobina B (Ω) | |
| Multímetro (marca/modelo) | |
| Diodos ou ponte pronta (código) | |

**P1 — Base e manivela**

| Item | Anotação |
|---|---|
| Materiais da base e da fixação | |
| Raio da manivela (centro do eixo ao centro do pegador, mm) | |
| Teste de puxar e torcer: passou? (antes de cada sessão) | |
| A manivela afrouxou durante algum giro? O que aconteceu? | |

**P3 — Em vazio (repita para a ponte B, se montou)**

| Ritmo | Voltas contadas | Tempo (s) | rpm | Tensão 1 (V) | Tensão 2 (V) | Tensão 3 (V) |
|---|---|---|---|---|---|---|
| Devagar | | | | | | |
| Médio | | | | | | |
| Rápido (o maior que você **sustenta**) | | | | | | |

**P4 — Com carga**

| Resistor nominal (Ω, W) | Resistor medido (Ω) | rpm | Tensão com carga (V) | P = V² ÷ R (W) | Resistor esquentou? |
|---|---|---|---|---|---|
| | | | | | |

**P5 — LED**

| Resistor do LED (Ω) | Devagar | Médio | Rápido |
|---|---|---|---|
| | sim / fraco / não | sim / fraco / não | sim / fraco / não |

**P6 — Pico x multímetro (opcional)**

| rpm | Pico no osciloscópio (V) | Multímetro CC (V) |
|---|---|---|
| | | |

---

## 7. Segurança: regras do teste

As regras dos capítulos E1 (seção 4) e Cap. E3 (seção 8 e os quadros "⚠ Antes do passo") valem integralmente. Para o teste, acrescentamos:

- **Pare o teste** se a manivela afrouxar, se o motor se mexer na base, se o resistor esquentar a ponto de não dar para encostar o dedo, se aparecer cheiro de queimado ou se alguém se machucar. **Anote o que aconteceu**: isso também é resultado.
- Nada vai na tomada. Nada de furadeira ou motor girando o gerador. Nada de bateria, pilha ou celular ligado na saída.
- Óculos de proteção em todas as etapas de corte, montagem e giro.
- Se algo machucar, siga o Cap. E1, seção 9 ("Quando procurar ajuda").

---

## 8. Como enviar, crédito e privacidade

- Envie a ficha, as fotos e as anotações para **Juliano H. S. Vieira | @JHVSys**.
- **Crédito:** a versão "Testado" do capítulo cita quem reproduziu (nome ou apelido, como você preferir) e a data do teste.
- **Privacidade:** não precisamos do seu endereço nem de documentos. Revise as fotos antes de enviar: nada de rostos de terceiros, placas de carro ou documentos à vista.
- **Licença:** *O Novo Mundo* é publicado sob **Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)**. Qualquer pessoa pode copiar, adaptar e redistribuir, inclusive para fins comerciais, desde que cite a fonte. **Antes de publicar qualquer foto, desenho ou texto seu, pediremos a sua autorização por escrito para incluí-lo sob essa licença.**

---

## 9. Quando o capítulo vira "Testado"

O Cap. E3 passa a "Testado" quando houver **pelo menos uma reprodução** com:

- P1 a P5 respondidas, com fotos e ficha completa;
- o projeto de base e manivela descrito a ponto de outra pessoa conseguir copiá-lo;
- os problemas de texto apontados já corrigidos numa nova versão do capítulo.

As medidas entram no capítulo **como resultado daquela reprodução** (motor, ritmo, condições), nunca como promessa para qualquer motor. Uma segunda reprodução independente, com outro motor, é bem-vinda e fortalece o resultado.
