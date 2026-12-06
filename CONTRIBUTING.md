# Como contribuir com O Novo Mundo

Obrigado por querer ajudar. Esta cartilha pode ser lida por alguém sem internet, sem médico e sem bombeiro por perto. Por isso as regras abaixo são mais rígidas do que num projeto comum. Elas valem para todo mundo, inclusive para o editor.

## Jeitos de contribuir

1. **Avisar um erro:** abra uma issue com o modelo "Achei um erro". Diga o capítulo, o passo ou a seção, o que está errado e, se puder, a fonte que mostra o certo.
2. **Sugerir uma fonte:** use o modelo "Tenho uma fonte melhor". Fontes oficiais brasileiras (Ministério da Saúde, Corpos de Bombeiros, Defesa Civil, Funasa, Embrapa, Anatel, normas ABNT e NR) são as mais bem-vindas.
3. **Registrar uma reprodução:** use o modelo "Reproduzi um projeto". Fotos, medidas e o que deu errado valem tanto quanto o que deu certo.
4. **Editar o texto:** mande um *pull request* (PR) mudando os arquivos em `cartilha/`. Mudanças pequenas e focadas são revisadas mais rápido.

## As regras editoriais

Um PR que quebre qualquer uma delas não entra, por melhor que seja o texto.

1. **Nada sem fonte.** Todo número, tempo, distância, dose, medida ou protocolo precisa de uma fonte **lida**, citada entre colchetes junto do dado, como `[Ministério da Saúde, 2024]`, e listada na seção "Fontes e leituras" do capítulo. Sem fonte, o dado sai. Ele pode virar uma frase marcada como **"requisito desta cartilha"** (uma regra de prudência do editor, dita assim) ou ir para a seção de **Limitações**.
2. **Na divergência, vale a orientação mais conservadora.** Se duas fontes confiáveis discordam, a instrução segue a mais segura para quem vai fazer, e a outra aparece numa nota curta.
3. **O aviso vem antes do passo perigoso**, nunca depois.
4. **Saúde:**
    - nenhuma dose de remédio;
    - nenhum procedimento invasivo (sutura, incisão, drenagem, retirar objeto encravado);
    - mudança na Parte de Saúde só com fonte oficial de saúde (Ministério da Saúde, OMS, OPAS, conselhos de ressuscitação, Cruz Vermelha/IFRC).
5. **Água:**
    - cloração só com hipoclorito de sódio 2,5 % (o frasco distribuído pelo SUS);
    - água sanitária só se o rótulo disser que serve para água de beber;
    - soro de reidratação: envelope do SUS, depois colher-medida, e nunca colher de cozinha.
6. **Ninguém desce em poço, cisterna, fossa, vala ou buraco fundo**, nem para socorrer. Nenhum "teste de chama" para ver se o ar está bom ou para identificar material.
7. **Fogo:** nenhum combustível líquido (gasolina, álcool, querosene) para acender ou avivar; nunca ensinar a fazer queimada.
    - **Química:** nada de explosivo, produção de gás ou de substância perigosa, combustível ou veneno caseiro; misturas perigosas só como proibição, sem quantidade nem modo de fazer; nenhum "teste" por cheiro, língua, pele ou chama.
8. **Texto original.** Fontes servem como base de fatos. Não copie nem traduza trechos longos, tabelas ou figuras de ninguém: muitas fontes oficiais têm licença que não permite adaptação (CC BY-NC, CC BY-ND). Escreva com suas palavras e cite.
9. **Linguagem simples**, para leigos. Explique o porquê antes do passo a passo.
10. **Os selos não mudam sem prova.** Um capítulo só passa de "Documentado" a "Testado" com uma reprodução registrada (procedimento, materiais, medidas, fotos).
11. **Vocabulário:** a obra é uma **cartilha**, dividida em **partes** e **capítulos**. Os códigos são estáveis: A = Água, S = Saúde, F = Fogo, B = Abrigo, C = Alimento, E = Energia, R = Comunicação e rádio, Q = Química, T = Ferramentas, N = Ciência. As figuras seguem o padrão `fig-A2-3.svg` = Fig. A2.3.

## Forma dos arquivos

- **Capítulos** em Markdown, em `cartilha/`, com a mesma estrutura de seções dos que já existem (1. Título e objetivo … 16. Fontes e leituras, mais o Registro editorial).
- **Listas** com uma linha em branco antes. Itens aninhados com 4 espaços. Nunca recue um parágrafo comum, porque ele vira bloco de código no PDF.
- **Tamanho:** cada capítulo fica entre 3.500 e 6.000 palavras de texto ao leitor. Conte com `python3 ferramentas/contar_palavras.py cartilha/A1-*.md`.
- **Figuras** em SVG, em `figuras/`:
    - viewBox de 170 de largura, com 1 unidade = 1 mm;
    - só preto, branco e os cinzas `#555`, `#999` e `#ddd`;
    - texto com no mínimo 2,9 de altura;
    - todos os `id` prefixados com o nome da figura;
    - desenho próprio, sem copiar ilustração de fonte nenhuma;
    - adultos em silhueta, e nenhuma cena perigosa mostrada como exemplo a seguir.
- **Antes do PR:** gere o PDF (veja o README) e confira se a sua parte saiu certa.

## Como o PR é revisado

O editor confere cada dado novo contra a fonte citada. Nos pontos de risco (RCP, sangramento, queimadura, cloro, fogo, eletricidade), também abre a fonte original. Pode pedir ajustes. Quando a mudança entra, ela é anotada no Registro editorial do capítulo e aparece na próxima versão do PDF.

## Licença das contribuições

Ao enviar uma contribuição, você concorda em publicá-la sob a mesma licença do projeto: **CC BY 4.0** para texto e figuras, **MIT** para código em `ferramentas/`. Você continua sendo autor do que escreveu e será creditado no histórico do repositório.

## Convivência

Seja respeitoso. Discorde da ideia, nunca da pessoa. Lembre que do outro lado pode estar alguém que vai usar esse texto num dia muito difícil.
