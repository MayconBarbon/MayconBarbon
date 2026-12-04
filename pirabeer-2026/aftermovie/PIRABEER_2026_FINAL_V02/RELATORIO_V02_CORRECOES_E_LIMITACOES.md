# PiraBeer 2026 — Aftermovie oficial — V02

**Relatório de correções e limitações**

| Item | Valor |
|---|---|
| Sequência | `PIRABEER_2026_AFTER_MOVIE_OFICIAL_V02` |
| Formato | 1080×1920, 30 fps, 48 kHz |
| Duração | 2:32 (152,5 s). A V01 tinha 2:20. |
| Base | `Pira_final.xml`, com os ajustes do cliente sobre a V01 |
| Projeto anterior | Preservado sem alterações na pasta `PIRABEER_2026_FINAL/` |
| Esta versão | Toda na pasta `PIRABEER_2026_FINAL_V02/` |

## 1. Base: Pira_final.xml

**O que você retirou e continua fora** (não foi reaproveitado nenhum trecho desses planos):

| Plano | Conteúdo |
|---|---|
| D29#48 | porta-copo Cachorro Magro |
| D29#57 | copo Vitz |
| D29#32 (trecho 57,70) | Seven Hands com o quadro estourado |
| D29#60 | garrafas de suco |
| D29#61 | menina com suco Sucupira |
| D26 37,05–39,07 | drone do lago |
| D26 26,7–29,0 | drone do pôr do sol |
| D28#2 | mulher fotografando a cerveja |
| D28#3 | selfie em grupo |
| D28#19 | Panela com rampa de velocidade |
| — | composição split das três atrações |

A EDL tem uma trava que interrompe a renderização se algum desses planos voltar.

**O que foi mantido da sua versão:**
- Abertura inteira (0–27 s), com o marcador rastreado no drone e os textos 1 e 2.
- Composições:
  - colagem;
  - "18" atrás da pessoa;
  - freeze do PassaChopp;
  - assinatura.
- Inserts dos depoimentos.

**Ajustes de motion que você fez e foram aplicados:**
- **Texto 2:** desce cerca de 37 px e sai em 22,9 s, antes do portal PiraBeer (no XML ele tinha centro +0,0385 e fade de opacidade).
- **Marca-d'água:** escala 107 %, centro (0,0006; −0,0221) e opacidade 40 %. Isso dá opacidade efetiva de 32 % sobre o arquivo oficial, que já tem 80 %. Já vai aplicado na imagem da trilha V5, sem efeito extra no Premiere.
- **GCs:**
  - Paulo continua mais alto, sobre a camisa;
  - Ana fica à direita e mais alta;
  - Kaique só aparece quando ele está em quadro.

**Lacunas pretas:** foram preenchidas com imagens inéditas na versão.

## 2. Repetições eliminadas

A checagem é feita no conteúdo, não no nome dos planos. Regra aplicada: um plano detectado na fonte só pode aparecer uma vez, mesmo com outro zoom, velocidade ou enquadramento. Trechos da mesma fonte também não podem se sobrepor.

| Item | Antes | Agora |
|---|---|---|
| Cachorro Magro | 5 aparições (D27#7, D27#22, D29#47, D29#48 e copos) | 1 aparição: D29#47, insert do Kaique, 01:50 |
| Panela Cervejeira | 2 aparições (D28#18 e D28#19) | 1 aparição: D28#18, quadro 1 da colagem |
| Aninha | 6 planos (D29#7, #8, #11, #12, #13, #15) | 1 trecho de 2 s (D29#7, 01:25), com o som original do palco |

**Duplicatas encontradas que vinham da edição anterior, todas removidas:**
- D27#8 e D27#9 (Green): mesmo plano.
- D28#13 e D28#14: mesmo plano.
- D29#51 e D29#52 (Ampere): mesmo plano.
- D27#25 e D27#33: a moça de cabelo cacheado aparece duas vezes no próprio material bruto.
- D27#31 e D27#32: banda do palco roxo, mesmo take.
- D27#29 e D27#30: mesmas duas moças com camiseta 4º PiraBeer.
- D28#23 e D28#24: mesmo casal dançando.

**Verificação final:**
- automática, por intervalos de fonte e hash perceptual (ver QC no fim);
- visual, por folha de contato do MP4 inteiro.

## 3. Hop Flyers e cervejarias

**Hop Flyers:**
- Entrou no quadro 2 da colagem, o mesmo quadro da print 1, no lugar da moça com o copo Peixe Para.
- O enquadramento foi recortado no copo, entre 6,6 e 8,6 s do `IMG_9971_HopFlyers.mp4`, quando o logo fica frontal.
- Peixe Para continua representada uma única vez, pelo banner do estande (D29#38), no quadro 3 da colagem.

**As 18 cervejarias aparecem uma vez cada:**

| Onde | Cervejarias |
|---|---|
| Montagem rápida | Dama Bier, Komtainer, Cevada Pura, Nhô Quim, Vitruviana, Casa da Mina, Vibeer, A Tutta Birra, Seven Hands |
| Colagem | Panela Cervejeira, Hop Flyers, Peixe Para, Green, Em Nome do Malte, Sexto Sentido |
| Rotoscopia "18" | Ampere |
| Inserts do Kaique | Cachorro Magro, HZB |

O Seven Hands usa só o trecho limpo, a partir de 58,0 s, sem o quadro estourado de 57,5–57,9 s.

## 4. Atrações no palco

Assisti na íntegra às três peças diárias. Todas as apresentações de palco visíveis no material entram na V02: 10 no total, sem nome na tela, conforme a orientação.

| Dia | Atrações |
|---|---|
| Dia 1 | 2 |
| Dia 2 | 6 |
| Dia 3 | 2 |

Os timecodes estão em `LISTA_ATRACOES_POR_DIA_V02.md`.

## 5. Estrutura cronológica

| Tempo | Bloco | Conteúdo |
|---|---|---|
| 00:00 | ABERTURA | Mantida. Textos 1 e 2, drone com marcador rastreado, depoimento do Paulo com o GC. |
| 00:33 | DIA 1 — 27/11 | Público, as 2 atrações e brindes. PassaChopp com o texto 6, o freeze e o Paulo falando do copo carimbado. |
| 00:56 | TRANSIÇÃO | Aérea inédita de 26/11 (tenda e prédios) e virada de trilha com riser. |
| 00:59 | DIA 2 — 28/11 | As 6 atrações, com o texto 5 e "As bandas tão incríveis". Cólica Renal fecha o dia. |
| 01:23 | TRANSIÇÃO | Aérea diferente (revelação entre nuvens) e pausa. Entra o som original do palco da Aninha. |
| 01:25 | DIA 3 — 29/11 | Aninha e a banda de rock. Depois as 18 cervejarias com o texto 3 e o "18", o Kaique, a gastronomia com o texto 4, a euforia e a Ana. |
| 02:09 | ENCERRAMENTO | Paulo ("Parabéns a Piracicaba pelo evento") e o texto 7 sobre a aérea do pôr do sol. Assinatura com os logos sobre outra aérea, o parque e a cidade, em câmera lenta. |

**Aéreas de 26/11:** são 6 takes diferentes, nenhum repetido.

| Uso | Take |
|---|---|
| Abertura | 9a |
| Marcador rastreado | 4 |
| Insert do Paulo | 0b |
| Transição 1 | 9e |
| Transição 2 | 0a |
| Encerramento | 12h |
| Fundo da assinatura | 12i |

**Ordem dos textos do roteiro:** passa a ser 1, 2, 6, 5, 3, 4, 7, para acompanhar a cronologia:
- o PassaChopp está nas imagens do Dia 1;
- a música está no Dia 2;
- as cervejarias e a gastronomia estão no Dia 3.

Os textos estão literais, sem nenhuma alteração.

## 6. Trilha e som

São 5 faixas instrumentais em 4 momentos:

| Tempo | Faixa | Momento |
|---|---|---|
| 0–27 s | Expectativa | Impacto em 7 s |
| 27–57 s | Groove festivo do Dia 1 | Faixa nova; a banda entra em 33 s |
| 59–84 s | Rock do Dia 2 | — |
| 87–122 s | Clímax do Dia 3 | Faixa nova |
| 122 s até o fim | Euforia | Golpe final em 2:27, sobre a assinatura, como um "ah, já acabou" |

**Recursos usados nas viradas:**
- risers, impactos e graves no tempo da batida (120 BPM);
- pausas curtas nas aéreas;
- 2 s de som original do palco (Aninha);
- reações de público.

**Mixagem:**
- a trilha baixa −12 dB sob todas as falas, com rampas suaves;
- falas tratadas (redução de ruído, equalização e compressão);
- master em −14 LUFS e true peak −1,5 dBTP.

## 7. GCs de nome

**Novo desenho:**
- nome em 104 px, caixa alta, ExtraBold;
- função em 58 px, SemiBold âmbar;
- painel escuro a 80 % com a barra âmbar da identidade.

**Tempo e posição:**
- cerca de 3,2 s em tela;
- margem lateral de 64 px;
- fora da área da interface do Instagram e do TikTok (topo e rodapé).

**Legibilidade:** foi simulada em largura de celular (390 pt), em `QC/GC_simulacao_celular.png`.

**Grafia:** foi mantida a dos GCs aprovados (Paulo, Kaique, Ana). Ver pendências.

## 8. XML e vínculos

**Problema encontrado na sua importação, conferido pelo conteúdo:**
- os 17 clipes do 28/11 estavam ligados ao arquivo `29.11 - Dia 3.MOV`;
- os clipes do 26/11 estavam ligados a `Exportados/Dia 26/IMG_7801.MOV`.

**Na V02:**
- os nomes de arquivo de cada fonte são únicos;
- o 28/11 e o 26/11 apontam para `04_VFX/fontes_sem_marca_gravada/…_SEM-MARCA.mp4`, que segue junto desta pasta;
- o `29.11 - Dia 3.MOV` só é usado pelos clipes do Dia 3.

Há duas versões do XML:

| Arquivo | Caminhos |
|---|---|
| `…V02.xml` | Relativos à pasta |
| `…V02_F_PIRABEER.xml` | Já no seu drive F: |

## 9. Pendências e limitações (não consideradas concluídas sem sua confirmação)

1. **Nome e quantidade das atrações.**
   - O roteiro fala em nove atrações. No material aparecem 10 apresentações visualmente distintas.
   - No Dia 2, a cantora de vestido preto diante do telão "Cat…" (01:19) pode fazer parte da banda rockabilly.
   - O guitarrista no palco com chuva (01:04) pode ser de outra banda do mesmo dia.
   - Sem a grade oficial não dá para confirmar.
   - Todas entraram, para garantir que ninguém que subiu ao palco ficasse de fora.
2. **Grafia dos nomes nos GCs.**
   - Pelo áudio, os nomes completos parecem ser "Paulo Rafael …", "Ana Elise" e "Kaique Cavagioni".
   - Como não há confirmação escrita, mantive apenas o primeiro nome, como na V01, aprovada.
   - Confirme se quer o nome completo e a grafia correta ("Kaique" ou "Caique").
3. **Arquivo de 26/11 no seu computador.**
   - O `IMG_7801.MOV` (pasta Exportados) não estava acessível aqui, então não consegui comparar o conteúdo.
   - A V02 usa a cópia `26.11 - Chamada_SEM-MARCA.mp4`, que segue na pasta.
4. **Efeitos renderizados.** Estes efeitos entram já renderizados na trilha V3 do XML e não são editáveis como efeito nativo do Premiere:
   - marcador rastreado;
   - colagem;
   - "18" atrás da pessoa;
   - freeze do PassaChopp;
   - fundo da assinatura.

   Os planos de origem estão no V1, logo abaixo, para referência.
5. **Transições internas.**
   - Os whips, flashes e punch-ins estão na prévia MP4.
   - No XML, os cortes são secos com o efeito anotado em cada clipe.
6. **Ritmo da Aninha.** O trecho único dela usa o som original do palco. A música do clímax entra no corte seguinte.

## 10. Checklist / QC executado antes da exportação

| Verificação | Resultado |
|---|---|
| Repetição de imagem (mesmo plano ou trecho sobreposto da mesma fonte, inclusive dentro das composições) | 0 — trava automática na EDL |
| Duplicata visual por hash perceptual entre todos os planos | nenhum par suspeito (menor distância 85/256; limite de alerta 40) |
| Planos retirados pelo cliente reaproveitados | 0 |
| Cervejarias | 18/18, uma vez cada |
| Atrações de palco visíveis no material | 10/10 incluídas |
| Quadros pretos involuntários | 0 (só o fade-in inicial de 4 quadros e o fade-out final) |
| Quadros estourados/brancos | 0 |
| Arquivos offline | 0 — todos os 34 arquivos citados no XML existem na pasta (ver `RELACAO_DE_ARQUIVOS_RECONEXAO.csv`) |
| Clipes do Dia 2 ligados ao Dia 3 | 0 — conferido no XML gerado |
| Loudness | −14 LUFS integrado, TP −1,5 dBTP |
| Textos do roteiro | 7/7, literais |
| Marca-d'água da Secretaria | presente do início até a assinatura (ajuste do cliente: 107 %, opacidade 40 %) |
| Folha de contato do vídeo inteiro | revisada quadro a quadro (0,5 s) |

Correções feitas na revisão final, depois da folha de contato:
- **01:59:** um copo com a marca **Komtainer**, que já aparecia na montagem, foi trocado pela continuação em câmera lenta do plano anterior.
- **Entrada da assinatura:** foi retirado um mergulho de 4 quadros em preto.

## Entregáveis

| # | Arquivo |
|---|---|
| 1 | `02_PREVIEW_MP4/PIRABEER_2026_AFTER_MOVIE_OFICIAL_V02_REFERENCIA.mp4` (1080×1920) e a versão leve 720p |
| 2 | `01_XML/PIRABEER_2026_AFTER_MOVIE_OFICIAL_V02.xml`, a versão `_F_PIRABEER.xml` e a relação de arquivos |
| 3 | Motion e VFX: `03_MOTION_GRAPHICS` (ProRes 4444 com alfa), `04_VFX`, `05_COMPOSICOES`, `06_SOUND_DESIGN` (stems e faixas), `07_PROJETOS_EDITAVEIS` e `08_IDENTIDADE_VISUAL` |
| 4 | `LISTA_ATRACOES_POR_DIA_V02.md` |
| 5 | Este relatório |

O XML `_F_PIRABEER` espera os arquivos assim:
- **Dia 3:** `F:\#2026\#Pirabeer 2026\Vídeos -20261203T171315Z-1-001\Vídeos_\29.11 - Dia 3.MOV`.
- **Dia 1 e depoimentos:** em `F:\#2026\#Pirabeer 2026\claude\PIRABEER_2026_FINAL\00_MIDIA_ORIGINAL\`, a mesma pasta da V01.
- **Demais arquivos:** em `F:\#2026\#Pirabeer 2026\claude\PIRABEER_2026_FINAL_V02\`.

Se você extrair a pasta em outro lugar, rode `AJUSTAR_CAMINHOS_XML.bat`.
