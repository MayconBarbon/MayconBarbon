# 02 — Seleção de imagens

`DECUPAGEM_16x9.csv`: cada plano da versão principal, com o vídeo finalizado de origem, entrada e saída (segundos) e reenquadramento.

Layouts: `full` (tela cheia), `duo`/`tri` (2 ou 3 painéis verticais lado a lado), `wide_l`/`wide_r` (painel largo + painel vertical).
Os vídeos de origem são verticais; na 16:9 eles aparecem em painéis para manter a resolução nativa, sem fundo desfocado.
Corte superior de 16% em todos os verticais para tirar o selo “35” que já vinha nas edições; legendas queimadas (COPLACAMPO, CongreCerva, Indústria do Amanhã) ficam fora do recorte.

As folhas de contato (1 quadro a cada 3 s de cada vídeo finalizado) estão em `folhas_de_contato/`.
