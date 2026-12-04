# Pedido para colar no Claude Code do PC-JOAO

Abra o Claude Desktop → Claude Code → escolha a pasta `F:\#2026\#Cris - Médicos` → cole o texto abaixo.

---

Execute a finalização e exportação dos cortes do projeto Cris Médicos. Não quero instruções: quero os MP4 prontos para a cliente.

**Material já preparado (GitHub `mayconbarbon/MayconBarbon`, branch `claude/cris-medicos-video-completion-1vy1fn`):**
- Clone a branch numa pasta temporária fora de `F:\#2026\#Cris - Médicos`.
- `CRIS MÉDICOS — CORTES FINALIZADOS/XML PREMIERE/`: 9 timelines (FCP7 XML), nomeadas `NomeDoMedico_0N_Assunto.xml`. Elas definem os trechos, a alternância de câmeras, o GC, a vinheta final (PRODUÇÃO/2–5.jpg) e a trilha (`Trilhas/`).
- `CRIS MÉDICOS — CORTES FINALIZADOS/<MÉDICO>/Legendas/*.srt`: legendas já revisadas, sem vícios de linguagem, com termos médicos conferidos. Use o texto exatamente como está.
- `CORTES PENDENTES — FINALIZADOS/RELATÓRIO.md`: contém os timecodes de origem, a lista de pendências e os itens a conferir no áudio.

**Cortes a entregar (4 por médico; o 01 é o vídeo já aprovado, copie-o de `Export`):**
- Dr. Humberto Passos (Cardiologista e intervencionista): **já há DOIS aprovados**, `#Outubro/V1 - HUMBERTO.mp4` e `#Outubro/V4 - HUMBERTO.mp4`.
  - Assista ao V4 para identificar o assunto. Provavelmente é a biografia "perdão e gratidão", Sequência 05, 18:00–18:54.
  - 01: Coração partido (V1)
  - 02: assunto do V4
  - 03: Sinais de alerta do coração
  - 04: Atividade física – como começar
  - Se o V4 tratar de um desses dois assuntos, troque-o por "Burnout, ansiedade e coração" (XML e SRT já estão na pasta).
  - Não repita assunto.
- Dra. Lenira Cristina Stella (Endocrinologia e Metabologia)
  - 01: Canetas (já aprovado)
  - 02: Obesidade é doença crônica
  - 03: Efeitos colaterais das canetas
  - 04: Canetas e perda de massa muscular
- Dra. Raquel Keller (Dermatologista)
  - 01: Automedicação (já aprovado)
  - 02: Queda de cabelo
  - 03: Melanoma na unha
  - 04: Skincare infantil – os riscos
- Dra. Samantha e Dra. Clarisse
  - Transcreva o material bruto delas (`Médica/`, `Papo com Cris (camera abertaa)/`).
  - Monte 3 cortes novos para cada uma, sem repetir o já aprovado nem os 2 cortes finalizados na timeline `medicas.xml`.
  - Confira nome e especialidade nos vídeos já exportados em `Export`.

**Padrão obrigatório:** reproduza exatamente a identidade dos vídeos de `Export`.
- Formato: 1080×1920, 29,97 fps, H.264, cerca de 15 Mbps.
- GC: mesma fonte, cor, tamanho, posição, animação e margens. Use como referência o MOGRT "Creative Lower Third 12" em `Projeto/`.
- Legenda: mesmo estilo e posição, sem sobrepor o GC.
- Vinheta final: com a trilha.

**Cor:**
- Equalize a câmera do convidado (C000x) com a câmera geral (MVI) por ajustes individuais, não com o mesmo preset nas duas.
- Escolha como referência a câmera de melhor imagem.
- A troca de câmera não pode mudar a cor nem a pele.

**Áudio:**
- Aplique redução de ruído e equalize a voz.
- Normalize todos os vídeos para o mesmo loudness (cerca de −14 LUFS).
- A trilha deve ficar bem abaixo da voz.
- Onde a remoção for natural, corte do áudio os vícios ("né", "tá", "tipo").

**Controle de qualidade:**
- Assista a cada MP4 exportado.
- Confira: frames pretos, sincronia da legenda, grafia, GC e volume.

**Entrega:**
- Salve em `F:\#2026\#Cris - Médicos\CRIS MÉDICOS — CORTES FINALIZADOS\<MÉDICO>\NomeDoMedico_0N_Assunto.mp4`.
- Se houver Google Drive para desktop, copie também para o Drive, na pasta `CRIS MÉDICOS — CORTES FINALIZADOS` do projeto.
- Não altere os arquivos originais.
