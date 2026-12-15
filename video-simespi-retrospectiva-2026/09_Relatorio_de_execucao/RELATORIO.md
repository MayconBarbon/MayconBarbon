# 09 — Relatório de execução — Retrospectiva SIMESPI 2026

## Entregas
| Peça | Formato | Duração | Arquivo |
|---|---|---|---|
| Vídeo principal | 16:9, 1920×1080, 30 fps, H.264 + AAC 320k, −14 LUFS | 3:29 | `08_Exportados/master/` (14 Mbps) e `08_Exportados/` (revisão, 3,5 Mbps) |
| Versão vertical | 9:16, 1080×1920, 30 fps, H.264, −14 LUFS | 3:29 | `08_Exportados/master/` (12 Mbps) e `08_Exportados/` (revisão) |
| Teaser | 9:16, 1080×1920, 30 fps, H.264, −14 LUFS | 0:38 | `08_Exportados/` (arquivo único, 11 Mbps) |
| Projeto editável | XML para Premiere (xmeml v5), 3 sequências | — | `07_XML/` (ver `06_Projeto_Premiere/PREMIERE.md`) |

## Regras cumpridas
- **Só vídeos editados e finalizados.** Nenhum material bruto. As 17 fontes estão listadas em `01`, todas vindas das pastas de export ou da pasta “FEITO” no Drive.
- **Sempre a última versão.** Aline V2 em vez de V1; Novembro Azul V2 em vez da versão “NovAzul_FABRICIO”; V2 em CORECON, Jornada D2, Aniversário, Brasília, Indústria do Amanhã, Outubro Rosa e APEX. “Legendado” e “Story” foram tratados como formatos, não como versões. Nenhum arquivo foi apagado ou alterado no Drive.
- **Os 14 acontecimentos aprovados estão no vídeo. Nenhum excluído entrou.** REVISTA V1, DamaBier lançamento e COMESPI 15 anos ficaram de fora.
- **Narrativa nova, sem reconstruir as edições.** Os trechos são curtos (1 a 4 s por plano), recompostos em painéis 16:9. A ordem é por tema (6 blocos), não por data. Não há locução nova: o fio condutor são as falas reais do presidente.
- **Vinhetas, assinaturas e selos antigos removidos.** Corte superior de 16% tira o selo “35” das edições. Legendas queimadas ficam fora do recorte. Nenhum plano usa vinheta final das edições.
- **Falas sem alteração de sentido.** São 17 trechos, cortados entre frases. Voz isolada por IA (Demucs) só para separar da trilha original; não há voz sintética.
- **Números apenas verificados:** 35 anos, 188 empresas *inscritas*, 100 estudantes, ~12 mil pessoas, 21 vídeos publicados.
- **Cor:** a correção de cada edição foi mantida, sem LUT. Só contraste +2% e saturação +3% para igualar os painéis.

## Estrutura (minutagem 16:9)
| Bloco | Trecho | Acontecimentos |
|---|---|---|
| Abertura | 0:00–0:15 | “2026”, “Um ano de representatividade, transformação e conquistas.”, selo 35 anos |
| 01 Representatividade | 0:15–0:57 | Posse • Missão a Brasília • ApexBrasil |
| 02 Conhecimento | 0:57–1:36 | COPLACAMPO • CORECON-SP • Jornada Jurídica • Podcast • CongreCerva |
| 03 Pessoas e comunidade | 1:36–2:14 | Indústria do Amanhã • Festa das Crianças • Outubro Rosa • Novembro Azul |
| 04 35 anos | 2:14–2:42 | Vídeo dos presidentes/fundadores • Aniversário na sede |
| Celebra + encerramento | 2:42–3:29 | Celebra SIMESPI com o discurso coberto pelas melhores imagens do ano, “35 anos construindo histórias.”, “Juntos, fortalecendo a indústria e construindo o futuro.”, assinatura |

O roteiro completo, plano a plano, está em `ROTEIRO_EXECUTADO.md`. A lista de falas com timecode de origem está em `03_Selecao_de_falas/FALAS.md`.

## Versão 9:16
Feita a partir da mesma montagem e da mesma trilha, com **reenquadramento individual**. Cada composição em painéis da 16:9 vira uma sequência de planos em tela cheia vertical, que é o formato nativo das fontes. Não há laterais desfocadas. Os títulos e GCs foram recompostos para a área segura do Reels.

## Teaser 9:16 (0:38)
Abertura “2026” → 8 flashes de acontecimentos no ritmo da trilha → “Um ano de representatividade, transformação e conquistas.” → fala do presidente no Celebra (“Quando a indústria se une, sua voz ganha força…”) sobre flashes do ano → fala dos 35 anos (“Mais do que celebrar…”) → selo 35 anos + “35 anos construindo histórias.” → assinatura.

## Pendências
1. **Trilha licenciada.** O vídeo usa uma trilha guia original (ver `04`). Troque pelas faixas licenciadas da agência antes de publicar. O XML tem a trilha em faixa separada (A3).
2. **Churrasco dos 35 anos (07/07).** Não há vídeo finalizado na pasta recebida. O bloco 35 anos ficou com o vídeo dos presidentes e a celebração na sede. Se existir, entra no bloco 04 (~2:28).
3. **Podcast.** Só os cortes de Aline Santos e Maryse vieram como finalizados. A estreia com o presidente (04/03) e os outros cortes não estavam na pasta.
4. **Nomes sem GC.** O convidado do CORECON-SP e o palestrante da Jornada Jurídica aparecem sem GC porque não deu para confirmar o nome. Envie os nomes para incluir.
5. **Links do Instagram.** Indústria do Amanhã, Festa das Crianças e Novembro Azul foram atribuídos pela cronologia dos posts e precisam ser conferidos. Outubro Rosa não tem link no PDF.
6. **Datas exibidas.** A Festa aparece como “12 de outubro” (data do evento; o post foi em 22/10). O CongreCerva aparece como “3ª edição”, sem data, porque o post de 24/09 é TBT. O Aniversário aparece como “4 de julho”.
7. **Arquivo `.prproj`.** Não pode ser gerado fora do Premiere. Importe o XML e salve o projeto (`06`).
8. **Revisão de nomes e cargos nos GCs:** “Paulo Estevam Camargo — Presidente do SIMESPI” e “Aline Santos — Grupo Exal • Podcast Opinião Empresarial”.

## Ferramentas
ffmpeg/x264 para a montagem e o render, Python (numpy, Pillow, OpenCV) para os grafismos, faster-whisper para transcrever as falas e achar os pontos de corte, e Demucs para separar as vozes. Os scripts estão em `scripts/` e refazem o vídeo a partir dos finalizados.

## Revisão de 15/12/2026

- **Versão cronológica (16:9, 1min53):** `08_Exportados/Retrospectiva_SIMESPI_2026_Cronologica_16x9_revisao.mp4` (revisão) e `08_Exportados/master/Retrospectiva_SIMESPI_2026_Cronologica_16x9.mp4` (master, LFS). XML em `07_XML/Retrospectiva_SIMESPI_2026_Cronologica_16x9.xml`. São os 14 acontecimentos em ordem de data. Outubro Rosa entra entre a Festa das Crianças (12/10) e a Apex (29/10), porque a data exata não foi confirmada. CongreCerva entra em setembro, pela data do post (TBT). O encerramento usa a fala do presidente no Celebra.
- **Correção:** um plano da Posse (segundo 72 do vídeo finalizado) já tem queimado um GC laranja com o nome de outra pessoa (Wander Pereira Rossette Júnior, 1ª Vara da Fazenda Pública). Ele aparecia na versão 16:9 durante a fala do presidente, por cerca de 10 s, e no fim de outro plano da 16:9 e da 9:16. Os dois planos foram trocados por imagens da plateia da própria Posse, sem GC. Uma varredura automática de pixels laranja (`scripts/orange_scan.py`), com conferência visual, não encontrou outros GCs queimados. O teaser não usava esse trecho.
- As versões antigas foram guardadas em `08_Exportados/_versoes_anteriores/`, sem apagar nada.
- **Versão cronológica 9:16 (1min53):** `08_Exportados/Retrospectiva_SIMESPI_2026_Cronologica_9x16_revisao.mp4` e master em `08_Exportados/master/`. Ela é derivada de `edl_c` por `scripts/edl_cv.py`, com os mesmos tempos, falas e grafismos da 16:9. Cada composição em painéis vira planos em tela cheia. XML em `07_XML/Retrospectiva_SIMESPI_2026_Cronologica_9x16.xml`.
