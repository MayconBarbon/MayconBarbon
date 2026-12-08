# Identidade visual e template mestre

Este é o padrão de todas as apresentações do curso Storymaker Oficial. Método desenvolvido pela DocMe Comunicação.

## Arquivos desta pasta

| Arquivo | Para que serve |
|---|---|
| `Template mestre — Storymaker Oficial.pptx` | O template editável: paleta, tipografia, regras e um exemplo de cada modelo de slide (capa, objetivos, cards, equação, fluxo, linha do tempo, comparação, vídeo no celular, sequência de frames, estudo de caso, material, página com zoom, artigos, tabela, números, galeria, citação, exercício, resumo, encerramento). Cada slide tem nas notas como usar o modelo. |
| `Template mestre — Storymaker Oficial.pdf` | O mesmo template em PDF, para consulta rápida (é o guia de identidade visual). |
| `Fontes/` | Poppins (títulos) e Public Sans (texto), as mesmas fontes da apresentação da DocMe. |

## Formato

- 16:9, Full HD (13,33 × 7,5 polegadas; exporta em 1920 × 1080).
- **Visual da apresentação da DocMe, com a logo do Storymaker Oficial:** fundo escuro com textura de tecido, arcos finos laranja e branco no canto, títulos em maiúsculas com uma parte em laranja e outra em branco.
- Três layouts: **capa** (arcos grandes no canto superior esquerdo, logo no canto superior direito), **conteúdo** (arcos pequenos no canto superior direito) e **laranja** (frase de impacto, título grande em branco).
- No layout de conteúdo: identificação da aula no canto superior esquerdo, logo Storymaker Oficial no rodapé à esquerda, assinatura "Método desenvolvido pela DocMe Comunicação" e número do slide no rodapé à direita. Tudo isso está no layout: não precisa repetir em cada slide.
- Cartões no estilo da DocMe: retângulo escuro com um fio laranja no topo. O cartão em destaque é laranja escuro com texto branco.

## Cores

| Cor | Código | Uso |
|---|---|---|
| Fundo | `#1B1A1F` | Fundo de todos os slides (com textura). Só fundo, nunca letra. |
| Cartão | `#26252B` | Cartões e caixas, com fio laranja no topo. |
| Laranja | `#E7570C` | Cor principal: destaques, números, ícones, arcos e o slide de frase. |
| Laranja escuro | `#C2410C` | Cartão em destaque, selos, etiquetas e cabeçalho de tabela, com texto branco. |
| Terracota | `#9A3412` | Caixa do exercício, com texto branco. |
| Branco | `#FFFFFF` | Títulos e texto sobre o fundo escuro; títulos grandes sobre o laranja. |

Texto pequeno sobre o laranja `#E7570C`: grafite escuro `#1F1E24`. Letras nunca pretas.

## Tipografia

- **Poppins ExtraBold** em maiúsculas: capa, títulos (30 pt, diminui até caber em duas linhas), números e frase de impacto.
- **Poppins Bold:** títulos de cartões e frases de abertura.
- **Public Sans** (regular a bold): texto (16 pt), sobretítulos em caixa alta laranja (10 pt, espaçados) e legendas.
- A logo Storymaker Oficial entra como imagem (versão com "Storymaker" em branco para o fundo escuro): não depende de fonte instalada.

### Instalar as fontes

- **Windows:** abra cada arquivo da pasta `Fontes` e clique em "Instalar" (ou selecione todos, botão direito, "Instalar para todos os usuários").
- **Mac:** abra cada arquivo e clique em "Instalar fonte" (Catálogo de Fontes).
- Depois feche e abra o PowerPoint de novo. Sem as fontes instaladas, o PowerPoint troca por outra e o texto pode mudar de tamanho.
- Poppins e Public Sans são fontes livres (SIL Open Font License 1.1), as mesmas do Google Fonts.

## Animações

- Todos os slides entram com transição suave (esmaecer).
- Cartões, etapas, frames e itens de lista aparecem um por clique, na ordem de leitura. Para tirar, use o painel de Animação do PowerPoint.
- Slides com vídeo não têm revelação por clique: o clique fica para dar play no vídeo.

## Vídeos

- No PPTX, os vídeos estão embutidos dentro do celular ilustrado e tocam no próprio slide.
- No PDF, o vídeo não toca: o slide traz o QR code ou o link do vídeo completo e a minutagem.

## Google Slides e Canva

- **Google Slides:** suba o `.pptx` no Google Drive e abra com o Google Slides. Poppins e Public Sans já existem no Google Slides. Confira os vídeos: o Google Slides costuma não manter vídeo embutido de PPTX; nesse caso, insira o vídeo pelo Drive (os arquivos estão na pasta `videos/` de cada aula). As animações por clique podem mudar.
- **Canva:** o Canva importa PPTX (arraste o arquivo para a página inicial). A importação pode trocar fontes, perder animações e vídeos: revise slide a slide antes de usar. Por isso a versão de referência continua sendo o PPTX.

## Como editar ou criar uma aula nova

O template e as aulas são gerados pelo código em `storymaker-oficial/produtos/apresentacoes` (veja `SCHEMA.md` lá). Pequenos ajustes podem ser feitos direto no PowerPoint; mudanças de conteúdo ficam melhores no arquivo da aula (`aulas/aula-0X.js`), para não perder o padrão quando a aula for gerada de novo.

## Regras de conteúdo

- Pouco texto no slide; a explicação fica na fala e nas notas do apresentador.
- Imagens reais da DocMe; nada de imagem genérica de IA ou banco.
- Nomes genéricos de clientes e eventos (congresso de dois dias, workshop de dois dias, lançamento de livro, evento infantil, salão de beleza…).
- Nunca o nome pessoal do fundador. A foto pode aparecer com a legenda "Fundador da DocMe Comunicação".
- Páginas, links e números só quando existem nos materiais. O que falta vira pendência, nunca invenção.
