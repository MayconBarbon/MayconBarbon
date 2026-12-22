# SIMESPI — Carrossel "Formatura SENAI"

Carrossel de 5 slides (4 de conteúdo + card final) para o feed, em 1080 × 1350 (4:5). Segue o padrão do feed SIMESPI no Canva ("FEED SIMESPI", post "25 anos Danpower", páginas 328 e 329):
- topo azul-marinho com a foto do slide desfocada ao fundo e o padrão de cubos em linha;
- tarja azul com "FORMATURA" em fonte leve e "SENAI" em branco extra-negrito;
- foto ou fotos com cantos arredondados e sombra suave;
- base ciano com o padrão de cubos e o selo SIMESPI 35 anos em branco (v2: substituiu o logo SIMESPI, a pedido; a v1 está em `_versoes_anteriores`).

| Slide | Arquivo | Conteúdo |
|---|---|---|
| 1 (capa) | `..._01_capa.png` | Mesa de honra com as letras SENAI |
| 2 | `..._02_video.mp4` (3,1 s, sem áudio) | Vídeo da entrada no tapete vermelho, ao lado da foto do discurso |
| 3 | `..._03.png` | Formandos com familiares e a mesa |
| 4 | `..._04.png` | Dois formandos, cada um com familiares e autoridades |
| 5 (card final) | `..._05_card_site.png` | Card de site do feed (Canva "FEED SIMESPI", página 326) com "ACESSE O SITE E SAIBA MAIS", ícones e WWW.SIMESPI.COM.BR |

`..._02_video_capa.png` é o quadro estático do slide 2, para usar como capa ou prévia.

**Tratamento das fotos e do vídeo** (`scripts/gera_carrossel.py`):
- balanço de branco parcial, que tira o tom avermelhado da luz do palco;
- níveis automáticos suaves;
- sombras levantadas;
- vibração leve;
- nitidez.

O vídeo recebe exatamente o mesmo tratamento em todos os quadros e foi exportado sem áudio, como pedido.

As fotos parecidas foram descartadas; das 11, ficaram 5.
