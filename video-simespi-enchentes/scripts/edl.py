"""EDL — SIMESPI | Ação solidária às vítimas das enchentes (Reels 9:16, 75 s).
Cada plano: (início na timeline, duração, arquivo, entrada na fonte, velocidade, zoom, centro x, centro y, grade)
Velocidade < 1 = câmera lenta (com interpolação). zoom 1 = quadro inteiro da fonte vertical 2160x3840."""
SHOTS = [
    # 00:00–00:05 abertura (provisória: sem imagens jornalísticas autorizadas)
    (0.00, 5.00, "IMG_8373", 5.60, 0.72, 1.00, 0.50, 0.50, "open"),
    # 00:05–00:20 Erick + Valkíria
    (5.00, 1.80, "IMG_8386", 2.60, 1.0, 1.70, 0.68, 0.45, "int"),     # Erick (on)
    (6.80, 3.50, "IMG_8370", 0.20, 1.0, 1.00, 0.50, 0.50, "std"),     # Erick e Valkíria conversando
    (10.30, 4.30, "IMG_8374", 3.00, 1.0, 1.00, 0.50, 0.50, "std"),    # caminhando até o caminhão
    (14.60, 1.20, "IMG_8371", 0.00, 1.0, 1.00, 0.50, 0.50, "std"),    # grupo de costas
    (15.80, 4.70, "IMG_8386", 55.60, 1.0, 1.08, 0.50, 0.45, "int"),   # Valkíria (on)
    (20.50, 2.50, "IMG_8373", 0.50, 1.0, 1.00, 0.50, 0.50, "std"),    # caminhão aberto
    (23.00, 2.00, "IMG_8377", 1.00, 1.0, 1.00, 0.50, 0.50, "std"),    # colchões passando
    # 00:25–00:40 a solidariedade em movimento
    (25.00, 2.00, "IMG_8378", 0.50, 1.0, 1.00, 0.50, 0.50, "std"),    # plano geral: dois caminhões
    (27.00, 1.80, "IMG_8376", 0.00, 1.0, 1.00, 0.50, 0.50, "std"),
    (28.80, 1.60, "IMG_8375", 0.50, 1.0, 1.00, 0.50, 0.50, "std"),
    (30.40, 1.80, "IMG_8379", 4.30, 0.6, 1.00, 0.50, 0.50, "std"),    # câmera lenta
    (32.20, 1.60, "IMG_8380", 3.00, 1.0, 1.00, 0.50, 0.50, "std"),
    (33.80, 1.50, "IMG_8377", 3.50, 1.0, 1.00, 0.50, 0.50, "std"),
    (35.30, 1.40, "IMG_8375", 5.00, 1.0, 1.00, 0.50, 0.50, "std"),
    (36.70, 1.60, "IMG_8380", 11.00, 1.0, 1.00, 0.50, 0.50, "std"),
    (38.30, 1.70, "IMG_8381", 1.00, 1.0, 1.00, 0.50, 0.50, "std"),
    # 00:40–01:03 a importância da doação
    (40.00, 8.30, "IMG_8386", 64.95, 1.0, 1.08, 0.50, 0.45, "int"),   # Valkíria (on) — "irão diretamente..."
    (48.30, 2.70, "IMG_8386", 74.10, 1.0, 2.00, 0.63, 0.44, "int"),   # Erick (on)
    (51.00, 1.90, "IMG_8380", 7.00, 1.0, 1.00, 0.50, 0.50, "std"),
    (52.90, 2.20, "IMG_8377", 7.00, 1.0, 1.00, 0.50, 0.50, "std"),
    (55.10, 2.50, "IMG_8368", 0.30, 1.0, 1.00, 0.50, 0.50, "std"),
    (57.60, 2.50, "IMG_8370", 3.80, 1.0, 1.00, 0.50, 0.50, "std"),
    (60.10, 2.90, "IMG_8367", 1.50, 1.0, 1.00, 0.50, 0.50, "std"),
    # 01:03–01:12 clipe final
    (63.00, 2.00, "IMG_8380", 13.50, 1.0, 1.00, 0.50, 0.50, "std"),
    (65.00, 2.00, "IMG_8381", 4.00, 0.7, 1.00, 0.50, 0.50, "std"),
    (67.00, 1.50, "IMG_8376", 3.00, 1.0, 1.00, 0.50, 0.50, "std"),
    (68.50, 2.00, "IMG_8381", 7.20, 1.0, 1.00, 0.50, 0.50, "std"),
    (70.50, 1.50, "IMG_8385", 0.10, 1.0, 1.00, 0.50, 0.50, "std"),
    # 01:12–01:15 assinatura (cartela gráfica)
    (72.00, 3.00, "CARD", 0.0, 1.0, 1.0, 0.5, 0.5, "card"),
]
END = 75.0

# falas (fonte IMG_8386): (início na timeline, entrada, saída, quem, texto da legenda)
SPEECH = [
    (5.00, 2.60, 4.40, "erick", "Estamos aqui com o pessoal do Fundo Social,"),
    (6.95, 5.75, 13.30, "erick", "em nome do presidente Paulo, do SIMESPI, fazendo uma entrega, ajudando aos mais necessitados que passaram por esse problema."),
    (14.80, 54.60, 64.80, "valk", "E essa doação vai ser muito importante, porque nós estamos fazendo porta a porta nas áreas que foram invadidas pela água, e estamos precisando realmente de colchões."),
    (33.40, 45.62, 49.40, "valk", "A gente é grato ao SIMESPI, que está sempre junto com a gente, não é só agora."),
    (40.00, 64.95, 73.25, "valk", "Esses colchões irão diretamente, agora mesmo, para as moradias que já estão cadastradas, que estão necessitando."),
    (48.50, 74.30, 76.70, "erick", "Isso é importante: foi feito um pré-cadastro."),
    (51.00, 82.05, 85.95, "erick", "Isso está sendo direcionado 100% para quem precisa."),
    (55.10, 101.38, 109.25, "valk", "A cidade é uma cidade que acolhe todos, e não poderia ser diferente. Estamos aí, ajudando o nosso próximo."),
]
