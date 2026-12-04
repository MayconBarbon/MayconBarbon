# PiraBeer 2026 — Aftermovie oficial — V03

**Relatório das correções pedidas sobre a V02**

| Item | Valor |
|---|---|
| Sequência | `PIRABEER_2026_AFTER_MOVIE_OFICIAL_V03` |
| Formato | 1080×1920, 30 fps, 48 kHz, 2:32 (152,5 s) |
| Base | V02 (`Pira_final.xml` + correções da V02) |
| Versões anteriores | `PIRABEER_2026_FINAL/` (V01) e `PIRABEER_2026_FINAL_V02/` preservadas sem alteração |

## 1. Marca da Secretaria de Turismo — sem desfoque, igual em todos os vídeos

Na V02 a marca gravada dos vídeos 26/11 e 28/11 era apagada com desfoque, o que ficou artificial (principalmente no céu das aéreas). Na V03 **nada é apagado**:

- Medi a marca gravada nos dois vídeos, comparando com o logo oficial:

  | Vídeo | Largura | Posição (x, y) | Opacidade |
  |---|---|---|---|
  | 26.11 - Chamada | 439 px | 588,5 / 99 | 48 % |
  | 28.11 - Dia 2 | 364 px | 631 / 176,5 | 70 % |

- **Padrão adotado:** 439 px, posição do 26/11, opacidade 70 %.
- **28/11:** recebe um enquadramento fixo de 1,206× que leva a marca gravada exatamente ao padrão. Os planos desse dia perdem um pouco das bordas, sem animação de zoom.
- **26/11:** a mesma marca oficial é sobreposta no mesmo lugar para a opacidade chegar a 70 %.
- **Demais vídeos (27/11, 29/11, depoimentos, Hop Flyers e composições):** a marca-d'água (V5) entra no padrão, 70 %.
- A marca-d'água V5 **não** entra sobre os planos de 26 e 28, para não duplicar.
- Planos de 26 e 28 ficaram **sem zoom ou "punch"**, porque a escala mudaria o tamanho da marca gravada.
- Fundo da assinatura (aérea 26/11): enquadrado de modo que a faixa da marca fique fora do quadro, já que a assinatura traz os logos grandes.
- Conferido quadro a quadro em 26/11, 27/11, 28/11, 29/11 e nas nuvens: mesma posição, tamanho e opacidade.

As fontes normalizadas seguem em `04_VFX/fontes_marca_padronizada/` (os brutos não são alterados). Script: `07_PROJETOS_EDITAVEIS/scripts/norm_marca.py`.

## 2. Garage Bomb

O plano usado na V02 (D27, 90,6–92,1 s) terminava sobre a tela de encerramento do vídeo original, com o logo grande da Prefeitura. Na V03 entra outro trecho do mesmo show, D27 82,4–83,9 s (00:39), sem nenhuma marca.

## 3. Paulo — menos presença

| Trecho | V02 | V03 |
|---|---|---|
| Apresentação (00:27) | na tela | mantido |
| PassaChopp (00:51) | na tela | mantido |
| "foi bacana a iniciativa" (00:55) | na tela | **retirado** |
| "As bandas tão incríveis" (01:17) | na tela | **só a voz**, na troca Dia 2 → Dia 3 (01:23) |
| "Parabéns a Piracicaba pelo evento" (02:09) | na tela | mantido |

O lugar dele no Dia 2 (01:17) recebeu um plano inédito de público dançando (D28#23).

## 4. Depoimentos nas trocas de música (de um dia para o outro)

| Troca | Tempo | Depoimento |
|---|---|---|
| Abertura → Dia 1 | 00:27 | Paulo (já era assim) |
| **Dia 1 → Dia 2** | 00:55–00:59 | **Ana**, na tela com o GC: "todas as cervejarias são muito boas e as bandas também conta muito". A fala atravessa a aérea e a virada da trilha |
| **Dia 2 → Dia 3** | 01:23–01:25 | **Paulo, só voz**: "As bandas tão incríveis", sobre a aérea, logo antes da Aninha |
| Dia 3 → Euforia | 02:03 | Ana (já era assim) |

O GC da Ana passou para a primeira aparição dela (00:55).

## 5. Troca de música na Aninha

- O som original do palco começa meio segundo antes da imagem dela, por baixo do final do rock, que sai em 1,5 s.
- A música do Dia 3 sobe em 1 s (01:26,5–01:27,5) enquanto a voz da Aninha desce em 1 s. Não há mais corte seco.
- O impacto forte que marcava a troca foi retirado. Fica só um grave suave na batida.

## 6. Gastronomia

O texto "A gastronomia também marcou presença…" (01:53) agora abre com **comida**: o sorvete de casquinha (D29, 98,4 s).

**Limitação:** revisei os três vídeos diários quadro a quadro (1 por segundo) e não existe pizza, hambúrguer, cachorro-quente nem outro prato no material recebido. O sorvete é a única comida filmada; o restante do bloco são drinks e sucos. Não foi gerada nem inventada nenhuma imagem. Se houver vídeos de comida do evento, é só enviar que eles entram nesse bloco.

## 7. Outras correções

- Entrada da colagem das cervejarias (01:38): retirados 4 quadros quase pretos antes do primeiro quadro aparecer.
- Lista de atrações: a abertura (00:03) mostra público, não o Garage Bomb. A lista foi corrigida.

## 8. QC

| Verificação | Resultado |
|---|---|
| Repetição de imagem (trava da EDL: mesmo plano ou trecho sobreposto, inclusive nas composições) | 0 |
| Duplicata visual por hash perceptual | nenhum par suspeito (menor distância 82/256; alerta abaixo de 40) |
| Cervejarias | 18/18, uma vez cada |
| Atrações de palco | 10/10 |
| Quadros pretos involuntários | 0 (só o fade-in inicial e o fade-out final) |
| Quadros brancos | 0 |
| Loudness | −14 LUFS integrado, pico abaixo de −1 dBTP |
| Textos do roteiro | 7/7, literais |
| Marca da Secretaria | presente do início até a assinatura, mesma posição, escala e opacidade em todos os vídeos |

## 9. Pendências (sem confirmação, não considero concluídas)

1. **Comida:** sem pizza, hambúrguer ou hot dog no material (ver item 6).
2. **28/11 reenquadrado:** os planos do Dia 2 ficaram 20 % mais fechados. Foi a única forma de igualar a marca sem desfoque. Se algum enquadramento incomodar, me avise o tempo.
3. **Nomes e quantidade de atrações e grafia dos GCs:** continuam como na V02 (ver relatório da V02).
4. **Efeitos renderizados (V3 do XML):** colagem, "18", freeze, marcador rastreado e assinatura não são editáveis como efeito nativo do Premiere.

## Entregáveis

| # | Arquivo |
|---|---|
| 1 | `02_PREVIEW_MP4/…V03_REFERENCIA.mp4` (1080×1920) e a versão leve 720p |
| 2 | `01_XML/…V03.xml` (caminhos relativos), `…V03_C_CLAUDE.xml` (pasta `C:\Claude\pirabeer2026\`), `…V03_F_PIRABEER.xml` (drive F:) e a relação de arquivos |
| 3 | Motion e VFX: `03_MOTION_GRAPHICS`, `04_VFX`, `05_COMPOSICOES`, `06_SOUND_DESIGN`, `07_PROJETOS_EDITAVEIS`, `08_IDENTIDADE_VISUAL` |
| 4 | `LISTA_ATRACOES_POR_DIA_V03.md` |
| 5 | Este relatório |
