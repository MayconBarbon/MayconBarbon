# PIRABEER 2026 — AFTER MOVIE OFICIAL (V02)

Sequência: **PIRABEER_2026_AFTER_MOVIE_OFICIAL_V02**. Formato 1080×1920 (9:16), 30 fps, áudio estéreo 48 kHz, duração 2:32 (152,5 s).

## Como abrir no Premiere Pro

1. Extraia todos os zips no mesmo lugar, de modo que fique uma única pasta `PIRABEER_2026_FINAL_V02`.
2. Dentro dela, dê dois cliques em **`AJUSTAR_CAMINHOS_XML.bat`** (Windows). Ele cria o arquivo `01_XML/PIRABEER_2026_AFTER_MOVIE_OFICIAL_V02_CAMINHO_LOCAL.xml` com os caminhos apontando para a pasta onde você extraiu. Em seguida, confere se todos os arquivos existem e mostra "OK" ou a lista do que faltar.
3. No Premiere, use **Arquivo > Importar** e escolha o XML **`_CAMINHO_LOCAL`**. A mídia entra online, sem precisar reconectar.

**Mídia usada no XML:**

- Dos 7 originais do Drive, só **5** estão no XML, todos em `00_MIDIA_ORIGINAL`: `27.11 - Dia 1.MOV`, `29.11 - Dia 3.MOV`, `IMG_6096.MOV`, `IMG_6097.MOV` e `IMG_6098.MOV`.
- Os dias 26 e 28 **não** usam o `.MOV` original. Usam as cópias sem a marca-d'água gravada, para a marca não ficar duplicada:
  - `04_VFX/fontes_sem_marca_gravada/26.11 - Chamada_SEM-MARCA.mp4`
  - `04_VFX/fontes_sem_marca_gravada/28.11 - Dia 2_SEM-MARCA.mp4`
- Os clipes na timeline têm o nome do arquivo real, seguido do código do take, por exemplo `26.11 - Chamada_SEM-MARCA.mp4 [D26#9a]`.

**Se preferir reconectar manualmente,** importe o XML original, use **Link Media**, aponte o primeiro arquivo dentro de `PIRABEER_2026_FINAL_V02` e mantenha **"Relink others automatically"** ligado. A lista completa de arquivos está em `01_XML/RELACAO_DE_ARQUIVOS_RECONEXAO.csv`. A referência visual e sonora é `02_PREVIEW_MP4/PIRABEER_2026_AFTER_MOVIE_OFICIAL_V02_REFERENCIA.mp4`.

## Organização da timeline

| Faixa | Conteúdo | Editável no Premiere? |
|---|---|---|
| V1 | Imagens principais, ligadas às fontes originais, com entrada/saída, velocidade constante (Time Remap) e escala/zoom (Basic Motion). Sob cada insert, a entrevista continua no V1. | Sim (cortes, in/out, velocidade, escala) |
| V2 | Inserts que cobrem os depoimentos | Sim |
| V3 | Composições e VFX **renderizados**: marcador rastreado no drone, colagem das cervejarias, "18" atrás da pessoa (rotoscopia), split screen das atrações, freeze do PassaChopp e assinatura final. A fonte de cada um está no V1, logo abaixo. | **Não**: são vídeos renderizados. Para refazer, use os scripts (07) |
| V4 | Letterings e lower thirds, ProRes 4444 **com canal alfa** | Posição, escala e tempo, sim. O texto em si está renderizado |
| V5 | Marca-d'água da Secretaria de Turismo (PNG 1080×1920 com alfa, 80%) | Sim |
| A1 | Depoimentos tratados, um clipe por fala, com 0,5 s de sobra em cada ponta | Sim |
| A2 | Ambiente (stem) | Sim (volume) |
| A3 | Trilha (3 faixas: expectativa, rock, euforia) com ducking (stem). As faixas soltas ficam em 06_SOUND_DESIGN/trilhas. A versão sem ducking também está em 06 | Sim (volume) |
| A4 | Efeitos sonoros (stem). Os arquivos individuais estão em `06_SOUND_DESIGN/sfx` | Sim (volume) |

Os marcadores da sequência identificam os blocos do roteiro e as entradas de cada depoimento.

## Pastas

| Pasta | Conteúdo |
|---|---|
| 01_XML | XML e relação de arquivos para reconexão |
| 02_PREVIEW_MP4 | Vídeo de referência em H.264 |
| 03_MOTION_GRAPHICS | Letterings T1–T7 e lower thirds (`.mov` ProRes 4444 com alfa e still `.png` de cada um) |
| 04_VFX | Marcador rastreado, máscaras de rotoscopia do "18" (sequência PNG) e fontes dos dias 26 e 28 **sem a marca gravada** |
| 05_COMPOSICOES | Colagem, split screen e freeze |
| 06_SOUND_DESIGN | Stems A1–A4, mix final, falas tratadas individuais, efeitos individuais e trilha sem ducking |
| 07_PROJETOS_EDITAVEIS | Scripts que geram todo o filme (Python + FFmpeg + OpenCV), LUT de cor `.cube` e fontes tipográficas (licença OFL) |
| 08_IDENTIDADE_VISUAL | Marca-d'água posicionada, assinatura final renderizada e logos oficiais |
