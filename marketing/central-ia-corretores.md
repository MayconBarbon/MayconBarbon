# Central de IA para Corretores · proposta para aprovação

Prévia navegável: arquivos em `videoimovel-site/ia/` (`index.html` gerado por `node build.js` a partir de `src.html` + `prompts.js`).
URL proposta no site: **videoimovel.com.br/ia-para-corretores/**

## Limitação da referência

O post do Instagram (Dhfa_Z2DJih, @gustavorangel) só mostra a legenda sem login: o conteúdo das imagens não é acessível. Por isso os comandos foram escritos a partir das categorias da missão, sem base no texto da referência. Se quiser cruzar os temas, envie prints das telas do post.
Do Prompt na Mão foi aproveitada só a mecânica: campos com exemplo, campos vazios destacados, copiar comando, abrir no ChatGPT/Claude/Gemini, nada sai do aparelho.

## 1. Comandos (26, todos originais)

| Categoria | Comandos |
|---|---|
| Anúncios e descrições | Criador de anúncio imobiliário · Descrição técnica ambiente por ambiente · Um anúncio, cinco formatos · Revisor de anúncio fraco |
| WhatsApp e atendimento | Primeira resposta no WhatsApp · Roteiro de qualificação em 5 mensagens · Resposta a cliente que manda áudio longo · Follow-up para lead que sumiu |
| Prospecção e captação | Abordagem a proprietário que anuncia sozinho · Carta de captação para condomínio ou bairro · Roteiro da reunião de captação · Relatório semanal para o proprietário |
| Compradores e investidores | Mapa do comprador e seleção de imóveis · Apresentação para investidor · Comparativo entre dois imóveis |
| Argumentação e objeções | Respostas para objeções · Mediação de proposta |
| Redes sociais e conteúdo | Calendário de conteúdo do mês · Legenda para post de imóvel · Carrossel educativo · Sequência de stories da semana |
| E-mails comerciais | E-mail de parceria com construtora ou imobiliária · E-mail de pós-venda e indicação |
| Posicionamento e rotina | Posicionamento e bio do corretor · Organizador da semana comercial · Plano de divulgação de um imóvel |

Método comum: papel da IA, dados fornecidos, tarefa em passos, regras (não inventar, marcar [CONFIRMAR]), formato de saída e checagem final. Nenhum comando ensina a criar, editar ou animar vídeo.

## 2. Layout da nova aba

1. Topo: "Central de IA para corretores de imóveis", grátis e sem cadastro, 3 passos.
2. Gerador: busca + filtros por categoria + lista à esquerda; à direita, campos, "Preencher com exemplo", comando montado ao vivo (dados em verde, faltantes em laranja), Copiar e Abrir no ChatGPT / Claude / Gemini. No celular vira uma coluna.
3. Biblioteca: todos os comandos em texto, por categoria (indexável), com "Personalizar no gerador".
4. Perguntas frequentes (com dados estruturados FAQPage).
5. Faixa final com os planos de vídeo.
Identidade: mesmas cores, fontes (Manrope/Inter) e modo escuro do site. Item novo no menu: "IA para corretores".

## 3. Ferramentas interativas

Gerador de comandos personalizados para os 26 itens, sem API de IA: o comando é montado no navegador e o corretor usa a própria conta de IA. Copiar comando; abrir ChatGPT e Claude já com o comando preenchido (Gemini: copia e abre). Link direto para cada ferramenta (ex.: `/ia-para-corretores/#anuncio-completo`).
Evolução opcional (fase 2): testar o resultado dentro da página com uma API de IA (ver custos).

## 4. Conversão para os serviços

- Após copiar um comando de divulgação (anúncio, descrição, cinco formatos, revisor, legenda, plano de divulgação): caixa discreta "Seu anúncio está pronto. Que tal transformar as fotos desse imóvel em um vídeo profissional?" → /#planos.
- Faixa final e item de menu para os planos.
- Fase 2: e-mail opcional para receber os 26 comandos em PDF (isca para lista) e evento de conversão no Meta Pixel / GA4 ao copiar.

## 5. SEO

- Página principal: título "IA para corretores: 26 comandos grátis e gerador de prompts", descrição própria, canonical, dados estruturados WebApplication + FAQPage, texto completo dos comandos no HTML.
- Intenções cobertas: inteligência artificial para corretores, ChatGPT para imobiliárias, prompts para corretores de imóveis, como criar anúncios imobiliários, como descrever imóveis para venda, ferramentas gratuitas para corretores, IA no mercado imobiliário.
- Fase 2 (blog, 1 por semana, cada um linkando para a ferramenta): "Como usar o ChatGPT para criar anúncios de imóveis", "Como descrever um imóvel para venda (com modelo)", "Prompts de WhatsApp para corretores", "IA no mercado imobiliário: o que já dá para usar", "Ferramentas gratuitas para corretores em 2027".
- Links internos: home, blog e /kit/ apontando para a Central.

## 6. Divulgação

Instagram / Facebook (Meta Ads, R$ 20/dia, corretores 25–55, interesses mercado imobiliário, Piracicaba + Campinas + SP capital):
- "Corretor: pare de escrever anúncio do zero. 26 comandos de IA grátis, prontos para copiar." CTA: Usar grátis.
- "A resposta certa no WhatsApp, em 30 segundos. Gerador grátis de mensagens para corretores." CTA: Saiba mais.
- Carrossel orgânico: "5 comandos de IA que todo corretor deveria salvar" → link na bio.

Google Ads (pesquisa, R$ 15/dia): palavras "prompt para corretor de imóveis", "chatgpt para imobiliária", "como fazer anúncio de imóvel", "descrição de imóvel para venda".
- Título: "IA para Corretores, Grátis" / "26 Comandos Prontos para Usar" / "Anúncios, WhatsApp e Captação". Descrição: "Preencha com os dados do imóvel e copie. Sem cadastro. Use no ChatGPT, Claude ou Gemini."

## 7. Custos e requisitos

- Fase 1 (esta prévia): custo zero. Página estática no WordPress (template elementor_canvas, conteúdo em bloco HTML), sem plugin novo, sem API.
- Requisito para publicar: acesso ao WordPress (senha de aplicativo).
- Para medir: Meta Pixel e GA4 instalados (pendente o ID do Pixel).
- Fase 2 (opcional): teste com IA na página exige API paga (cerca de R$ 0,02 a R$ 0,10 por geração) + proteção contra abuso (Turnstile e limite por visitante). Anúncios sugeridos: cerca de R$ 1.050/mês somando Meta e Google.
