# Etiquetas de esquemas (`sphinx_tags`)

Este arquivo é uma **lista de etiquetas canônicas** usadas nos esquemas (`.rst`) através da diretiva:

```rst
.. tags:: categoria|id|Etiqueta, categoria|id|Etiqueta
```

Cada etiqueta tem a forma `categoria|id|Etiqueta`, em que `categoria` é `conteudo`, `metodo` ou `tipo` (corresponde às secções abaixo), por ex. `conteudo|espirito-santo|Espírito Santo`.

## Regras

- **Formato**: letras minúsculas, palavras unidas por hífen (`-`).
- **Separação**: por vírgulas (formato exigido por `sphinx_tags`).
- **Identificador vs etiqueta**:
  - **Identificador** da etiqueta é o texto entre backticks (ex. `espirito-santo`) — mantenha-o em **ASCII** (sem caracteres especiais), pois é uma chave técnica (links/URLs, compatibilidade de ferramentas).
  - **Etiqueta** (ex. "Espírito Santo") é apenas para humanos — pode conter caracteres especiais.
- **Eixo do encontro (o mais importante!)**: etiquetamos apenas o que é o **eixo** do encontro (tema/método principal), não o fundo.
  - Se o tema aparece "de passagem" (ex. há oração no início, mas o encontro não é sobre oração) — **não adicione** essa etiqueta.
  - Para métodos: adicione a etiqueta do método apenas se for uma **ferramenta chave de trabalho** no encontro (e não simplesmente "conversamos").
- **Seleção**: geralmente **3–8 etiquetas** por arquivo:
  - 1–3 etiquetas de conteúdo (sobre o que é o encontro)
  - 1–3 etiquetas de método (como trabalhamos)
  - 0–2 etiquetas de tipo/caráter
  - (opcional) 1 etiqueta auxiliar
- **Não etiquetamos nomes de ciclos de retiro** (isso já decorre da estrutura de diretórios em `zrodla_pt/`).

## Conteúdo (sobre o quê)

- `ressurreicao` — Ressurreição
- `espirito-santo` — Espírito Santo
- `igreja` — Igreja
- `comunidade` — Comunidade
- `unidade` — Unidade
- `amor` — Amor
- `servico` — Serviço
- `liberdade` — Liberdade
- `responsabilidade` — Responsabilidade
- `vocacao` — Vocação
- `missao` — Missão
- `discernimento` — Discernimento
- `vontade-de-deus` — Vontade de Deus
- `decisoes` — Decisões
- `desejos` — Desejos
- `busca` — Busca
- `identidade` — Identidade
- `pecado` — Pecado
- `conversao` — Conversão
- `relacionamentos` — Relacionamentos
- `comunicacao` — Comunicação
- `palavra-de-deus` — Palavra de Deus
- `antigo-testamento` — Antigo Testamento
- `oracao` — Oração
- `espiritualidade` — Espiritualidade
- `eucaristia` — Eucaristia
- `maturidade` — Maturidade
- `esperanca` — Esperança
- `reino-de-deus` — Reino de Deus
- `verdade` — Verdade
- `cruz` — Cruz
- `tempo` — Tempo
- `abertura` — Abertura
- `tradicoes-judaicas` — Tradições judaicas


## Métodos ativos (como trabalhamos)

- `perguntas-para-partilha` — Perguntas para partilha
- `discussao` — Discussão
- `mapa-mental` — Mapa mental
- `trabalho-espacial` — Trabalho espacial
- `trabalho-artistico` — Trabalho artístico
- `trabalho-com-texto` — Trabalho com texto
- `trabalho-com-imagem` — Trabalho com imagem
- `trabalho-em-grupo` — Trabalho em grupo
- `trabalho-com-definicao` — Trabalho com definição
- `trabalho-com-simbolos` — Trabalho com símbolos
- `trabalho-com-musica` — Trabalho com música

## Tipo / caráter do encontro

- `formativo` — Formativo
- `evangelizador` — Evangelizador
- `de-integracao` — De integração
- `oficina` — Oficina
- `biblico` — Bíblico
- `de-oracao` — De oração
- `mistagogico` — Mistagógico
