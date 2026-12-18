# SIMESPI — Cursos de janeiro 2027 · Folha Corporativa

Este é o anúncio da programação de cursos de janeiro de 2027 para a Folha Corporativa. Formato: 24,5 cm de largura × 20 cm de altura, em 300 dpi (2894 × 2362 px).

## Arquivos
- `..._24,5x20cm.pdf`: arquivo para enviar ao jornal, no tamanho exato.
- `..._CMYK.jpg`: versão em CMYK, caso o jornal peça imagem.
- `..._RGB.png`: versão em RGB, para aprovação e visualização.

## Conteúdo
O conteúdo foi transcrito do carrossel "Cursos Janeiro" publicado em 14/12; a peça não traz nenhuma informação nova. Os eventos estão em ordem cronológica, pela data do primeiro encontro:

1. **19/01:** Gestão da Jornada (online, de manhã).
2. **19/01:** Ergonomia Cognitiva (online).
3. **19/01:** Laboratório e Práticas Lean.
4. **21/01:** Líder de Produção.
5. **25/01:** MOD I – Gestão de Processos.
6. **25/01:** Da Meta à Rotina.
7. **26/01:** Palestra O Fator Humano na Indústria do Futuro (data alterada de 27/01 para 26/01 a pedido do cliente em 18/12).
8. **28/01:** Competências Coletivas.

Quando dois eventos começam no mesmo dia, vem primeiro o de horário mais cedo e, depois, o que termina antes.

A frase "*Programação sujeita a alterações." foi incluída, como o cliente pediu.

## Versão atual: V5 (18/12): palestra em 26/01
É a V4 com uma única mudança: a palestra "O Fator Humano na Indústria do Futuro" passou de 27/01 para 26/01, no mini-calendário e na linha de datas. A ordem cronológica continua a mesma. O script é `scripts/gera_folha_v5.py`, e a V4, com a data 27/01, está em `_versoes_anteriores/` (`_v4_palestra_27`).

## V4 (18/12): layout da arte de Recesso Coletivo
O conteúdo é o mesmo da V3: os 8 eventos em ordem cronológica, horários, site e "*Programação sujeita a alterações". O que muda é a linguagem visual, que agora é a da arte de recesso aprovada:
- **Fundo:** gradiente azul-marinho → azul-petróleo, com luzes desfocadas.
- **Topo:** selo de 35 anos em branco.
- **Título:** "CURSOS" em branco forte, "JANEIRO" em ciano leve e o traço ciano acima do título.
- **Agenda:** cada evento tem um mini-calendário "JAN" com o dia do primeiro encontro, no estilo dos calendários do recesso. Ao lado ficam o nome do curso em branco e, embaixo, as datas em ciano, o horário e a marcação ONLINE.
- **Rodapé:** faixa clara com o "telhado" do logo SIMESPI em ciano, ícone com "Faça sua inscrição: www.simespi.com.br", o aviso de alterações e o logo SIMESPI.

O script é `scripts/gera_folha_v4.py`.

## V3 (18/12)
A coluna da esquerda agora traz a capa do carrossel completa no topo, com a foto inteira e todas as pessoas, sem corte. Embaixo dela fica o painel de inscrição no layout do card 3: caixa laranja com "Faça sua inscrição pelo site", ícones da arte original e www.simespi.com.br. A agenda não mudou.

Ajuste de cores pedido pelo cliente:
- O "JANEIRO" grande do fundo fica em branco.
- O texto das faixas (datas, horários e cursos) fica no azul-marinho escuro da arte, (18, 48, 78), com peso mais forte para ganhar leitura sobre o azul.
- O aviso "*Programação sujeita a alterações." vai numa caixa escura, para não sumir sobre o "JANEIRO" branco.

O script é `scripts/gera_folha_v3.py`.

## V2 (18/12)
Atende ao pedido "siga o layout, as cores e o logo". A peça segue o carrossel original:
- **Agenda:** faixas alternando azul e laranja, com as cores amostradas da arte, separadores brancos e datas em negrito. Ao fundo, a foto da fábrica em tom azul, com "JANEIRO" grande e vazado no rodapé.
- **Coluna da esquerda:** foto da capa e o título "CURSOS / JANEIRO" no estilo da capa.
- **Botão:** laranja, com "FAÇA SUA INSCRIÇÃO".
- **Site:** www.simespi.com.br, com "SIMESPI" em azul-claro, como no card de inscrição.
- **Selo:** selo oficial SIMESPI 35 anos em branco.

O script da V2 é `scripts/gera_folha_v2.py`.

## Versões anteriores
- **V3 no layout do carrossel:** está em `_versoes_anteriores/` (`_v3_layout_carrossel`).
- **V3 com o "JANEIRO" escuro:** está em `_versoes_anteriores/` (`_v3_janeiro_escuro`).
- **V3 com o "JANEIRO" claro:** está em `_versoes_anteriores/` (`_v3_janeiro_claro`).
- **V2 (foto recortada):** está em `_versoes_anteriores/`.
- **V1 (paleta azul-marinho):** está em `_versoes_anteriores/`. O script é `scripts/gera_folha_v1.py`.

## PDF de impressão (jornal)
O arquivo `..._24,5x20cm_IMPRESSAO_CMYK_600dpi.pdf` é o que vai para a gráfica do jornal:
- tamanho exato de 245 × 200 mm, sem sangria;
- 600 dpi;
- CMYK convertido por perfil ICC (sRGB → ISO Coated v2);
- tinta total limitada a 240%, adequado a papel jornal;
- JPEG em qualidade máxima.

O PDF é gerado a partir da arte V5 renderizada em 600 dpi, com `scripts/gera_folha_v5.py` (DPI = 600) seguido de `scripts/gera_pdf_impressao.py`.
