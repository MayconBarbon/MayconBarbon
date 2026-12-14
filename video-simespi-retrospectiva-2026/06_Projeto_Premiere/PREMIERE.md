# 06 — Projeto Premiere

O arquivo `.prproj` é binário e só o próprio Premiere o gera. O projeto editável está em **07 — XML** (Final Cut Pro XML / xmeml v5), que o Premiere importa direto.

## Como abrir
1. Copie a pasta `07_XML/` inteira (3 XMLs + `midia_16x9/`, `midia_9x16/`, `midia_teaser/`) e coloque os vídeos finalizados na mesma pasta (lista em `01_Mapeamento_dos_materiais/MAPEAMENTO.md`).
2. No Premiere: **Arquivo → Importar →** `Retrospectiva_SIMESPI_2026_16x9.xml` (repita para o 9:16 e o teaser).
3. Se o Premiere pedir para localizar mídias, aponte para a pasta dos finalizados. Os vídeos são chamados pelo nome do arquivo de origem, com o prefixo do acontecimento usado aqui (ex.: `12_APEX V2.mp4` = `APEX V2.mp4` do Drive). Renomeie os arquivos ou use *Localizar* com “Corresponder nome de arquivo” desmarcado.
4. Depois do relink, salve como `.prproj` em `06_Projeto_Premiere/`.

## Faixas da sequência
| Faixa | Conteúdo |
|---|---|
| V1 | Fundo marinho (#061E26) |
| V2–V4 | Imagens principais: até 3 painéis por plano, com Movimento (escala/posição) e Corte (Crop) já calculados |
| V5 | Títulos, capítulos, GCs, números e frases (PNG com transparência, no estado final da animação) |
| V6 | Selo SIMESPI 35 anos (canto superior direito) |
| V7 | Assinatura final |
| A1 | Falas (voz isolada da trilha original de cada vídeo) |
| A2 | Ambiência (vazia: os finalizados não têm som direto limpo) |
| A3 | Trilha guia `trilha_guia.mp3` (trocar pela licenciada) |
| A4 | SFX `sfx.mp3` (whooshes de transição e impactos) |

Marcadores: um por acontecimento e por bloco.

## Limitações do XML (o que refazer no Premiere)
- As animações dos grafismos (fade e deslize com easing) e a deriva lenta das imagens (Ken Burns) estão no vídeo exportado, mas no XML os grafismos entram como imagens estáticas. Adicione transições *Cross Dissolve* ou keyframes de posição se precisar.
- Os planos sincronizados com a fala usam o mesmo ponto de entrada do vídeo exportado.
- O ducking da trilha está pronto no MP4. No XML, A3 está em nível cheio: aplique *Ducking* no Essential Sound.
- Cor: não há LUT. Só um ajuste leve (contraste +2%, saturação +3%) no render, que pode ser ignorado.
