# 05 — Motion graphics

Os grafismos são gerados por código (`../scripts/gfx.py`) com a identidade aprovada nos vídeos anteriores do SIMESPI:
- Montserrat 800/500 em títulos e legendas e Playfair Display itálica nas frases.
- Poppins nos GCs, no padrão aprovado da Posse: barra ciano com o cargo e caixa marinho com o nome.
- Cores: marinho #0A3643 / #061E26, ciano #3BB9D8, azul-claro #B2E2F0. Sem laranja.
- Selo SIMESPI 35 anos no canto superior direito durante o vídeo; assinatura final em fundo branco com SIMESPI | 35 anos | www.simespi.com.br.

Peças e tempos (a lista completa está em `../09_Relatorio_de_execucao/ROTEIRO_EXECUTADO.md`):
- Abertura “2026 / Retrospectiva SIMESPI”.
- Frase “Um ano de representatividade, transformação e conquistas.” e selo 35 anos.
- 4 capítulos: 01 Representatividade, 02 Conhecimento, 03 Pessoas e comunidade, 04 35 anos.
- 15 identificações de acontecimento (nome + data/local), 3 números (188 empresas inscritas, 100 estudantes, 12 mil pessoas) e 2 GCs.
- Encerramento: “35 anos construindo histórias.”, “Juntos, fortalecendo a indústria e construindo o futuro.” e a assinatura.

Os PNGs (com transparência, no estado final da animação) estão em `../07_XML/midia_16x9/` e `../07_XML/midia_9x16/` com os nomes `gNN_<tipo>.png`. No vídeo exportado, todos entram com fade e deslize (easing cúbico, 0,5 s).
