# PIRABEER 2026 — AFTER MOVIE OFICIAL (V01)

Sequência: **PIRABEER_2026_AFTER_MOVIE_OFICIAL_V01**. Formato 1080×1920 (9:16), 30 fps, áudio estéreo 48 kHz, duração 2:20 (140 s).

## Como abrir no Premiere Pro

1. Copie os **7 arquivos originais do Drive** para `00_MIDIA_ORIGINAL/` dentro desta pasta. São eles: `26.11 - Chamada.MOV`, `27.11 - Dia 1.MOV`, `28.11 - Dia 2.MOV`, `29.11 - Dia 3.MOV`, `IMG_6096.MOV`, `IMG_6097.MOV` e `IMG_6098.MOV`. Os originais não foram alterados.
2. No Premiere, use **Arquivo > Importar** e escolha `01_XML/PIRABEER_2026_AFTER_MOVIE_OFICIAL_V01.xml`.
3. O XML aponta para `file://localhost/PIRABEER_2026_FINAL/...`, então o Premiere vai pedir para localizar a mídia. Indique o primeiro arquivo e mantenha **"Relink others automatically"** ligado. Todos os caminhos são relativos a esta pasta. A lista completa está em `01_XML/RELACAO_DE_ARQUIVOS_RECONEXAO.csv`.
4. A referência visual e sonora é `02_PREVIEW_MP4/PIRABEER_2026_AFTER_MOVIE_OFICIAL_V01_REFERENCIA.mp4`.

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
| A3 | Trilha estendida com ducking (stem). A versão sem ducking também está em 06 | Sim (volume) |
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
