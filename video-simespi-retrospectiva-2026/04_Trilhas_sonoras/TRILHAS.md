# 04 — Trilhas sonoras

## O que está no vídeo agora
A trilha da montagem é uma **trilha guia original**, feita por síntese para este projeto (96 BPM, ré maior). Não usa samples nem músicas de terceiros.
Ela serve para mostrar o ritmo, os pontos de virada e o crescendo pedidos. **Antes de publicar, deve ser trocada por faixas licenciadas.**
A geração automática de música (ElevenLabs) foi descartada a pedido da Doc.Me, e as bibliotecas licenciadas da agência não estão acessíveis daqui.

Arquivos:
- `trilha_guia_16x9.mp3` (3:29) e `trilha_guia_teaser.mp3` (0:38): a trilha guia sozinha, sem ducking.
- No XML, a faixa **A3** já tem a trilha guia no lugar certo. Basta trocar a mídia pela faixa licenciada e reajustar.

## Mapa das atmosferas (versão 16:9 e 9:16, mesma minutagem)
| Trecho | Bloco | Atmosfera | O que procurar na faixa licenciada |
|---|---|---|---|
| 0:00–0:57 | Abertura + Representatividade | **1. Impacto e protagonismo** | Ostinato de cordas ou piano com pulso, percussão orquestral leve, 90–110 BPM, tom maior. Palavras de busca: *corporate cinematic, inspiring pulse, epic strings ostinato*. Sem drops eletrônicos. |
| 0:57–2:14 | Conhecimento + Pessoas | **2. Desenvolvimento e pessoas** | Piano em arpejo, cordas suaves, pulso discreto e espaço para as falas. Palavras de busca: *uplifting piano, hopeful documentary, warm corporate*. |
| 2:14–3:23 | 35 anos + Celebra | **3. Legado e celebração** | Piano e cordas amplas em crescendo até um ápice em ~3:02 e resolução na assinatura. Palavras de busca: *emotional cinematic build, inspirational orchestral crescendo, legacy*. |
| 3:23–3:29 | Assinatura | Resolução | Acorde final sustentado (cauda de 4 a 6 s). |

Pontos de impacto (boom/riser) na guia: 0:15 (abertura → capítulo 01), 0:57.8 (capítulo 02), 1:36.6 (capítulo 03), 2:14.4 (capítulo 04), 3:02.8 (ápice do Celebra).

**Teaser 9:16 (0:38):** atmosfera 1 até 0:12, atmosfera 3 até 0:32, resolução até o fim.

## Mixagem usada
- Falas com a voz isolada (Demucs) e nivelamento de cada trecho.
- Trilha abaixa 72% durante as falas (ducking com ataque e soltura suaves).
- Master em **−14 LUFS integrado**, com pico limitado (padrão de Instagram e YouTube).
- Na troca de trilha, manter o ducking: em Premiere, use *Essential Sound → Music → Ducking* sobre A1 ou keyframes.

## Retrospectiva cronológica — v5 (18/12): trilha do Manifesto SIMESPI
Pedido do cliente: "Ainda achamos a trilha sem emoção. Consegue trocar por essa?" (referência: *Editado manifesto – simespi v5 LIBRAS legendado.mp4*, 2025).
- Música separada da narração do manifesto com Demucs (htdemucs, two-stems). O manifesto usa duas músicas em sequência:
  - A: 0–59 s, ~120 BPM;
  - B: 60–167 s, ~125 BPM, com final para logo.
- Edição (`scripts/music_manif.py`), 113,8 s:
  - A 0–8 s na abertura da fachada;
  - crossfade de 1,2 s sob a fala da Posse;
  - B de 60,2 s até o fim, alinhada para que o final da música (o mesmo final de logo do manifesto) caia na assinatura.
  - Os crescendos da música B caem nos respiros sem fala: 0:27–0:40, 0:53–1:12, 1:16–1:29 e 1:44–1:53.
- A trilha original foi mixada abaixada sob a narração. O ganho foi devolvido com uma curva lenta (só sobe, no máximo +16 dB).
- Ducking sob as falas: 65%. A voz fica cerca de 10 dB acima da música.
- Arquivo limpo, sem ducking: `trilha_cronologica_v5_manifesto.mp3`.
- **Licença:** confirmar que a licença da faixa usada no manifesto cobre este novo vídeo.
