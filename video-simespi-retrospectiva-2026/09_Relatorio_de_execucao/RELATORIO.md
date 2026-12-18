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

## Revisão de 16/12/2026 (noite) — versão cronológica rev2 (16:9 e 9:16, 1:52,8)

Alterações pedidas pelo cliente, todas aplicadas:

| Pedido | O que foi feito |
|---|---|
| Não abrir com a fachada do Golden Hall; abrir com a imagem do SIMESPI do final do vídeo Dama Bier | Abertura com a vista aérea da sede do vídeo finalizado *SIMESPI_DamaBier_institucional_v15* (80,8 s), recortada sem a legenda queimada e sem o selo. Em seguida, imagens do institucional (parede SIMESPI, fachada, sala de curso, auditório). |
| Não é "Missão a Brasília": destacar só o encontro com o vice-presidente em SP | Bloco renomeado: **"Encontro com o vice-presidente"**, com a linha "10 de agosto • Geraldo Alckmin • São Paulo". |
| Retirar a data de 18/08 da Indústria do Amanhã e pôr imagens de outros eventos | Bloco "Indústria do Amanhã / 18 de agosto / 100 estudantes" retirado. Os planos genéricos da Indústria do Amanhã na abertura e no encerramento também saíram. |
| Cortar os 3 da Acipi se abraçando (01:43) | Saíram os planos Celebra 35,0 s (trio e abraço) e 100,6 s (abraço e chope). No lugar entram o auditório cheio e a sede vista de frente, ambos do institucional. |
| Faltaram imagens de cursos (nas salas) | Novo bloco **"Cursos e capacitações — Ao longo do ano • Sede do SIMESPI"** com salas de aula, auditório e plateia, tirado do **institucional 2026, versão validada "Dezembro 2026"** (Drive). |
| Excluir a imagem de bebidas alcoólicas do Celebra | Saíram os planos Celebra 12,2 s e 21,0 s (garrafas e bar). Entraram o telão 35 anos (9,2 s) e casais no painel (32,0 s). Nenhum trecho de bar, garrafas ou chope foi usado. |
| Música mais animada | Nova trilha guia original **music_up.py**: 124 BPM, pop corporativo energético (bumbo 4x4, palmas, chimbal, baixo sincopado, arpejo de synth). Antes era 96 BPM, mais cinematográfica. Continua sendo trilha GUIA: para a versão final, sugere-se uma faixa licenciada no mesmo estilo. |

**Fontes novas (finalizadas):**
- `SIMESPI INSTITUCIONAL 2026 (horizontal)_Dezembro 2026.mp4` (183 s, 1920x1080).
- `SIMESPI INSTITUCIONAL 2026 (vertical)_Dezemdro 2026.mp4` (183 s, 2160x3840). A 9:16 usa os planos nativos do vertical em 4K.
- `SIMESPI_DamaBier_institucional_v15_16x9.mp4`.

Nos dois institucionais a legenda queimada da base, o selo 35 anos e o crédito "Imagens: DocMe" ficam fora do recorte.

**QC:**
- Duração 112,8 s nas duas versões; loudness integrado −14,0 LUFS.
- Contact sheets conferidos: sem Golden Hall na abertura, sem bebidas, sem o abraço e sem legendas do institucional.
- Varredura de laranja: os acertos são conteúdo de cena (telhados da vista aérea, COPLACAMPO, CongreCerva). Nenhum grafismo laranja.

**Versões anteriores preservadas** (nada foi apagado):
- `08_Exportados/_versoes_anteriores/*Cronologica*_v1.mp4` e `master/*Cronologica*_v1.mp4`.
- `07_XML/_versoes_anteriores/*Cronologica*_v1.xml` e as pastas `midia_cronologica_*_v1`.

## Revisão de 17/12/2026: versão cronológica rev3 (16:9 e 9:16, 1:53,8)

| Pedido | O que foi feito |
|---|---|
| No início, mostrar a fachada pelo institucional e ir direto para a Posse | A abertura tem dois planos do institucional Dezembro 2026: a fachada com o "2026" e a sede vista de cima, de frente. Em seguida vem a Posse, a partir de 0:05. A vista aérea do Dama Bier saiu. |
| Centralizar o SIMESPI | Fachada e sede reenquadradas com a marca/prédio no centro, tanto na 16:9 quanto na 9:16. |
| Retirar a cena de baixa qualidade (auditório) e as vizinhas | Saíram todas as imagens de celular com o crédito "Imagens: DocMe" do institucional: o auditório cheio e o evento COMESPI. Saíram da abertura, do bloco de cursos e do encerramento. O bloco de cursos ficou só com salas de aula e auditório em 4K, nos trechos sem fusão. |
| Cabeças cortadas | Saíram as fotos em grade do Novembro Azul (NA 60,2 e 63,2). No lugar entram a plateia e a palestra (NA 50,3 e 57,3). |
| Alckmin de novo não precisa | Saiu do encerramento. Ele aparece só no bloco "Encontro com o vice-presidente". |
| Usar bastante o institucional e mostrar a importância do SIMESPI para a indústria | O encerramento ganhou uma montagem do institucional sob a fala do presidente ("Quando a indústria se une, sua voz ganha força..."): distrito industrial, solda, usinagem, aço, equipe na fábrica, CNC e painel. Depois vem a frase do próprio institucional, "Geramos empregos, movimentamos cadeias produtivas e impulsionamos a inovação.", sobre a vista industrial. Por fim, "35 anos construindo histórias." sobre Piracicaba vista de cima. |
| Música corporativa, com sentimento de realização e homenagem, cordas, violino, empolgante; pode usar mais de uma trilha emendada sob falas | Nova trilha guia orquestral (music_orch.py), com três faixas: 1) Inspiração, 100 BPM, spiccato de cordas, piano e violino; 2) Conquista, 116 BPM, ostinato, percussão épica e violino solo; 3) Homenagem, 88 BPM, cordas legato, violino solo, tímpanos e acorde final. As emendas são fusões de 1,6 s que ficam sob a fala do aniversário (0:40,5) e sob a fala do encerramento (1:36). |

**QC:**
- Duração 113,8 s; loudness −14,1 LUFS.
- Contact sheet completa da 9:16 conferida. Os pontos de corte do institucional foram medidos quadro a quadro, sem fusões nem legendas queimadas.
- As versões v2 foram preservadas em `_versoes_anteriores`.

## Retrospectiva cronológica — rev4 (17/12, noite): trilha mais empolgante

Pedido: "Trocar a música algo empolgante, está muito leve".

- Imagem idêntica à rev3; só o áudio foi trocado.
- Nova trilha-guia: `scripts/music_epic.py`, orquestral épica/corporativa, com 3 trechos emendados por crossfade embaixo das falas, mantendo a regra "emendar embaixo de alguém falando":
  - abertura: 122 BPM, D–A–Bm–G;
  - meio: 128 BPM, Em–C–G–D;
  - final em clima de hino: 120 BPM, acorde final com metais e tímpano.
  - Instrumentação: ostinato de cordas em semicolcheias, violinos solando, metais, percussão épica (taiko/caixa/pratos).
  - A trilha é cerca de 4 dB mais densa que a da rev3, então o abaixamento sob as falas ficou mais forte (duck 0.9, antes 0.72). A voz continua cerca de 9 dB acima da música, como na rev3.
- Mixagem refeita com `scripts/remix_only.py`, a partir das stems e com o vídeo copiado sem reencode.
- QC:
  - 16:9 e 9:16 com 113,8 s;
  - −14,0 LUFS;
  - pico −1,3 dBFS;
  - nível da música constante entre −13 e −18 dB nos blocos de 5 s.
- Arquivos:
  - `08_Exportados/*_revisao_v4.mp4`;
  - `master/*_v4.mp4`;
  - XML com a `trilha_guia.mp3` nova;
  - v3 arquivada em `_versoes_anteriores` (vídeo, master, XML e mídia).
- Observação: é trilha-guia gerada. Para a versão final, o recomendado é licenciar uma faixa "epic corporate / inspiring orchestral" no mesmo andamento.

## Retrospectiva cronológica — rev5 (18/12): trilha do Manifesto e nova abertura

Pedidos do cliente:
- "Ainda achamos a trilha sem emoção. Consegue trocar por essa?" (referência: Manifesto SIMESPI 2025).
- "Sobre a abertura, consegue pegar ... a fachada clareando e colocar a logo comemorativa?"

**Abertura (0:00–0:05):**
- Timelapse da fachada passando da noite para o dia. Vem do manifesto finalizado (`Editado manifesto - simespi v5 LIBRAS legendado.mp4`, 5,55–9,45 s, a 0,76× de velocidade).
- Por cima, o selo 35 anos em branco e "RETROSPECTIVA 2026" (gfx `open35`).
- No Drive só existe a versão com LIBRAS e legenda queimadas, então o enquadramento é um recorte limpo:
  - 16:9: área 1476×830;
  - 9:16: área 467×830 centrada na fachada (ampliação de 2,3×, um pouco mais macia).
- O intérprete e a legenda ficam fora do quadro.
- Os tempos depois da abertura não mudaram (Posse em 0:05).

**Trilha:**
- A música do manifesto foi separada da narração (Demucs) e editada para 113,8 s com `scripts/music_manif.py`. Detalhes em `04_Trilhas_sonoras/TRILHAS.md`.
- O final da música do manifesto cai na assinatura.
- Ducking de 65% sob as falas; a voz fica cerca de 10 dB acima da música.

**QC:**
- 16:9 e 9:16 com 113,8 s;
- −14,1 LUFS;
- frames da abertura conferidos, sem intérprete e sem legenda.

**Arquivos:**
- `08_Exportados/*_revisao_v5.mp4`;
- `master/*_v5.mp4`;
- XML v5, com a abertura nova e a `trilha_guia.mp3` nova;
- v4 arquivada em `_versoes_anteriores`.

**Pendente com o cliente:** confirmar que a licença da faixa do manifesto cobre este novo vídeo.
