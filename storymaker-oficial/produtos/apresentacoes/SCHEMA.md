# Apresentações do curso — formato dos arquivos de aula

Cada aula é um módulo em `aulas/<id>.js` que exporta `{ meta, slides }`. O `build.js` monta o PPTX com o template mestre no visual da apresentação da DocMe (fundo escuro com textura, arcos laranja e branco, títulos em Poppins ExtraBold maiúsculo, texto em Public Sans, logo do Storymaker Oficial, numeração e a assinatura "Método desenvolvido pela DocMe Comunicação"). Referência completa: `aulas/aula-01.js`.

```bash
S=<scratchpad>
NODE_PATH=$S/deck/node_modules SM_ASSETS=$S/assets SM_CACHE=$S/cache \
  node build.js aulas/aula-02.js $S/out/aula-02.pptx
# ou, com PDF e folha de contato: bash $S/render.sh aula-02 80  → $S/out/aula-02-sheet.jpg
```

## meta

```js
meta: { numero: "02", rotulo: "Aula 02", tipo: "aula" /* ou "bonus" */, curto: "Briefing",
        titulo: "Título completo da aula", duracao: "Aula 02 de 06 · cerca de 12 minutos" /* a capa mostra só "Aula 02 de 06"; os minutos ficam no roteiro de gravação */, proxima: "Aula 03 — ..." }
```

## Marcação de texto

- `**negrito**`, `==destaque laranja==`. `\n` quebra linha (só em títulos de capa).
- Caminhos de imagem são relativos à pasta de assets: `img/…`, `frames/…`, `clips/…`, `covers/…`, `pages/…`.

## Notas do apresentador (`notes`, em todos os slides)

Chaves possíveis (todas texto; use só as que servem): `tempo`, `introduzir`, `explicar`, `exemplos`, `experiencia` (só fatos documentados no repositório), `reforcar`, `acao` (mostrar vídeo, abrir PDF, demonstrar ferramenta), `pergunta`, `transicao`, `cuidado`.

## Tipos de slide

| type | campos | uso |
|---|---|---|
| `capa` | `title` (`"Linha 1\n==Linha 2=="`), `subtitle`, `titleSize?` (padrão 88) | abertura |
| `declaracao` | `eyebrow`, `text`, `sub?`, `size?` (36), `image?: {src, phone?, w?, h?, pos?, caption?}` | introdução, problema, frase-chave |
| `objetivos` | `eyebrow`, `title`, `items[]` (3–4 strings) | objetivos da aula |
| `cards` | `eyebrow`, `title`, `items[]: {icon, titulo, texto, destaque?}` (2–4), `nota?` | conceitos |
| `equacao` | `eyebrow`, `title`, `items[]: {icon, texto}` (2–3), `resultado`, `legenda?` | A + B = C |
| `fluxo` | `eyebrow`, `title`, `items[]: {icon?, titulo, texto?}` (3–6), `destaque?: [índices]`, `legenda?` | passo a passo |
| `linhaTempo` | `eyebrow`, `title`, `items[]: {titulo, texto?}` (3–7), `destaque?`, `legenda?` | horário do evento, cronograma |
| `comparacao` | `eyebrow`, `title`, `esquerda`/`direita: {titulo, icon?, tom?: "certo"/"errado", itens[], imagens?: [{src, label}]}`, `legenda?` | lado a lado, certo × errado |
| `exemplo` | `eyebrow`, `title`, `video?` (`"clip-workshop"`, embute o MP4 no celular) **ou** `frame`, `observe[]` (3), `estrategia`, `fonte: {titulo, detalhe, link?}` | vídeo real com propósito |
| `sequencia` | `eyebrow`, `title`, `frames[]: {src, tag?, alerta?, marca?: [x,y,w,h relativos], label, tc}` (3–6), `legenda?`, `fonte?` | sequência de frames, o que observar |
| `caso` | `eyebrow?`, `title`, `contexto`, `desafio`, `solucao`, `resultado`, `image?: {src, phone?, caption}` | estudo de caso |
| `lista` | `eyebrow`, `title`, `tom: "errado"/"certo"`, `items[]: {titulo, texto?}` (3–6) | erros comuns, boas práticas |
| `material` | `eyebrow?` (padrão "Aprofunde seu conhecimento"), `title`, `nome`, `onde` (capítulo · página), `capa`, `pagina?`, `paginaRotulo?`, `selo`, `resumo`, `uso`, `link?` | e-book / checklist / modelo |
| `pagina` | `eyebrow?` ("Da teoria à prática"), `title`, `pagina`, `zoom: [x,y,w,h relativos]`, `texto`, `rodape?` | página real com ampliação |
| `artigos` | `eyebrow`, `title`, `items[]: {titulo, url, resumo}` (2–3), `nota?` | leitura complementar com QR |
| `tabela` | `eyebrow`, `title`, `cabecalho[]`, `linhas[][]`, `colW[]` (soma 12.03), `nota?` | tabelas curtas |
| `numeros` | `eyebrow`, `title`, `items[]: {valor, texto}` (2–4), `nota?` | números de destaque |
| `galeria` | `eyebrow`, `title`, `items[]: {src, label, pos?}` (até 6), `legenda?` | portfólio |
| `citacao` | `text`, `autor?`, `size?` (até 36) | frase de impacto (slide laranja, título em branco) |
| `exercicio` | `eyebrow?`, `title`, `passos[]` (3–4), `entrega`, `material?`, `icon?` | exercício ligado ao checklist |
| `resumo` | `eyebrow`, `title`, `items[]` (4–6) | resumo |
| `encerramento` | `eyebrow` ("Próxima aula" ou "Fim do curso"), `title`, `sub?` | fechamento |

`selo` do material: `INCLUSO NO CURSO`, `BÔNUS DO CURSO`, `GRATUITO`, `VENDIDO À PARTE`, `EM DESENVOLVIMENTO`. Venda dentro das aulas: só o slide do Kit Operacional de Campo, no fim da aula 6 e do bônus.

Ícones: nomes do Feather (`react-icons/fi`), por exemplo `FiCamera`, `FiMic`, `FiSmartphone`, `FiFilm`, `FiClock`, `FiUsers`, `FiCheckCircle`, `FiBattery`, `FiScissors`, `FiSend`, `FiDollarSign`.

Animações: elementos dos tipos `objetivos`, `cards`, `equacao`, `fluxo`, `linhaTempo`, `comparacao`, `sequencia`, `caso`, `lista`, `numeros`, `galeria` aparecem em sequência a cada clique (pós-processamento `animar.py`). Todos os slides entram com transição suave.

## Regras de conteúdo

- Nada de nomes de clientes ou eventos: usar os nomes genéricos (congresso de dois dias, workshop de dois dias, lançamento de livro, evento infantil, salão de beleza, confraternização de fim de ano…).
- Fundador: desde o Plano Mestre (09/12/2026) as aulas usam o nome dele, **Maycon**, com mais de 20 anos de audiovisual e +100 eventos pela DocMe, e a voz em primeira pessoa ("eu", "na minha produtora"). Foto com a legenda "Maycon · Fundador da DocMe Comunicação".
- Não inventar páginas, capítulos, links, números ou experiências. Se faltar, usar `[PREENCHER]` na nota e registrar a pendência.
- Sem promessa de renda. Valores só onde o roteiro da aula já usa, com o aviso de que são referência e não promessa.
- Crianças: o vídeo do aniversário só vai para o curso com autorização dos pais; nunca em anúncio.
- Letras nunca pretas; o `build.js` já aplica as cores da marca. Fontes: Poppins e Public Sans instaladas (estão na pasta 00 da entrega).

## Gerar tudo (pasta de entrega)

```bash
npm install            # uma vez
node empacotar.js      # template, aulas e bônus → "STORYMAKER OFICIAL — APRESENTAÇÕES DO CURSO"
python3 matriz.py matriz.json "../../STORYMAKER OFICIAL — APRESENTAÇÕES DO CURSO/Matriz de integração do curso.xlsx"
```

O `empacotar.js` gera, para cada aula: PPTX (passa pelo `animar.py`: transições e revelação por clique), validação, PDF (LibreOffice), roteiro de gravação (MD e PDF, a partir das notas), cópias dos vídeos e frames usados (com nomes genéricos) e `Materiais, vídeos e links.md`. Precisa de LibreOffice e do Playwright com Chromium.
A biblioteca de imagens e trechos de vídeo fica em `assets/` (frames reais, trechos curtos, capas e páginas dos PDFs). Os vídeos completos ficam no Google Drive da DocMe.
