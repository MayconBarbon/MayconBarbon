# Identidade visual e template mestre

Este é o padrão de todas as apresentações do curso Storymaker Oficial. Método desenvolvido pela DocMe Comunicação.

## Arquivos desta pasta

| Arquivo | Para que serve |
|---|---|
| `Template mestre — Storymaker Oficial.pptx` | O template editável: paleta, tipografia, regras e um exemplo de cada modelo de slide (capa, objetivos, cards, equação, fluxo, linha do tempo, comparação, vídeo no celular, sequência de frames, estudo de caso, material, página com zoom, artigos, tabela, números, galeria, citação, exercício, resumo, encerramento). Cada slide tem nas notas como usar o modelo. |
| `Template mestre — Storymaker Oficial.pdf` | O mesmo template em PDF, para consulta rápida (é o guia de identidade visual). |
| `Fontes/` | Sora (títulos) e Inter (texto). |

## Formato

- 16:9, Full HD (13,33 × 7,5 polegadas; exporta em 1920 × 1080).
- Fundo branco. Sem fundos escuros e sem degradês.
- Logo Storymaker Oficial no canto superior direito, identificação da aula no canto superior esquerdo, número do slide no canto inferior direito e a assinatura "Método desenvolvido pela DocMe Comunicação" no rodapé. Tudo isso está no layout: não precisa repetir em cada slide.

## Cores

| Cor | Código | Uso |
|---|---|---|
| Laranja | `#E7570C` | Cor principal: destaques, números, ícones. Títulos grandes sobre laranja em branco. |
| Laranja escuro | `#C2410C` | Fundo para texto branco pequeno (selos, etiquetas, etapa destacada, cabeçalho de tabela). |
| Terracota | `#9A3412` | Caixa do exercício. |
| Grafite | `#2B2A30` | Todo o texto. Nunca preto. |
| Creme | `#FDF1EA` | Cartão de resultado, estratégia, boa prática. |
| Cinza claro | `#F4F3F1` | Cartões e caixas neutras. |

Texto pequeno sobre o laranja `#E7570C`: grafite escuro `#1F1E24`. O `#1B1A1F` só aparece como fundo (o celular ilustrado).

## Tipografia

- **Sora** (600, 700, 800): capa (88 pt), títulos (32 pt), destaques e números.
- **Inter** (regular a bold): texto (16 pt), sobretítulos em caixa alta (10 pt, espaçados) e legendas.

### Instalar as fontes

- **Windows:** abra cada arquivo da pasta `Fontes` e clique em "Instalar" (ou selecione todos, botão direito, "Instalar para todos os usuários").
- **Mac:** abra cada arquivo e clique em "Instalar fonte" (Catálogo de Fontes).
- Depois feche e abra o PowerPoint de novo. Sem as fontes instaladas, o PowerPoint troca por outra e o texto pode mudar de tamanho.
- Sora e Inter são fontes livres (SIL Open Font License 1.1), as mesmas do Google Fonts.

## Animações

- Todos os slides entram com transição suave (esmaecer).
- Cartões, etapas, frames e itens de lista aparecem um por clique, na ordem de leitura. Para tirar, use o painel de Animação do PowerPoint.
- Slides com vídeo não têm revelação por clique: o clique fica para dar play no vídeo.

## Vídeos

- No PPTX, os vídeos estão embutidos dentro do celular ilustrado e tocam no próprio slide.
- No PDF, o vídeo não toca: o slide traz o QR code ou o link do vídeo completo e a minutagem.

## Google Slides e Canva

- **Google Slides:** suba o `.pptx` no Google Drive e abra com o Google Slides. Sora e Inter já existem no Google Slides. Confira os vídeos: o Google Slides costuma não manter vídeo embutido de PPTX; nesse caso, insira o vídeo pelo Drive (os arquivos estão na pasta `videos/` de cada aula). As animações por clique podem mudar.
- **Canva:** o Canva importa PPTX (arraste o arquivo para a página inicial). A importação pode trocar fontes, perder animações e vídeos: revise slide a slide antes de usar. Por isso a versão de referência continua sendo o PPTX.

## Como editar ou criar uma aula nova

O template e as aulas são gerados pelo código em `storymaker-oficial/produtos/apresentacoes` (veja `SCHEMA.md` lá). Pequenos ajustes podem ser feitos direto no PowerPoint; mudanças de conteúdo ficam melhores no arquivo da aula (`aulas/aula-0X.js`), para não perder o padrão quando a aula for gerada de novo.

## Regras de conteúdo

- Pouco texto no slide; a explicação fica na fala e nas notas do apresentador.
- Imagens reais da DocMe; nada de imagem genérica de IA ou banco.
- Nomes genéricos de clientes e eventos (congresso de dois dias, workshop de dois dias, lançamento de livro, evento infantil, salão de beleza…).
- Nunca o nome pessoal do fundador. A foto pode aparecer com a legenda "Fundador da DocMe Comunicação".
- Páginas, links e números só quando existem nos materiais. O que falta vira pendência, nunca invenção.
