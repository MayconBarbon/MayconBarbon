"""EDL — SIMESPI | Ação solidária às vítimas das enchentes (Reels 9:16, 75 s).
Cada plano: (início na timeline, duração, arquivo, entrada na fonte, velocidade, zoom, centro x, centro y, grade)
Velocidade < 1 = câmera lenta (com interpolação). zoom 1 = quadro inteiro da fonte vertical 2160x3840."""
SHOTS = [
    # 00:00–00:05 abertura: espaço reservado para as imagens jornalísticas das enchentes (cartela provisória)
    (0.00, 5.00, "OPEN", 0.0, 1.0, 1.0, 0.5, 0.5, "open"),
    # 00:05–00:20 Erick + Valkíria
    (5.00, 1.80, "IMG_8386", 2.60, 1.0, 1.70, 0.68, 0.45, "int"),     # Erick (on)
    (6.80, 3.50, "IMG_8370", 0.20, 1.0, 1.00, 0.50, 0.50, "std"),     # Erick e Valkíria conversando
    (10.30, 4.30, "IMG_8374", 3.00, 1.0, 1.00, 0.50, 0.50, "std"),    # caminhando até o caminhão
    (14.60, 1.20, "IMG_8371", 0.00, 1.0, 1.00, 0.50, 0.50, "std"),    # grupo de costas
    (15.80, 4.70, "IMG_8386", 55.60, 1.0, 1.08, 0.50, 0.45, "int"),   # Valkíria (on)
    (20.50, 2.00, "IMG_8377", 1.00, 1.0, 1.00, 0.50, 0.50, "std"),    # colchões passando
    (22.50, 2.50, "IMG_8378", 0.50, 1.0, 1.00, 0.50, 0.50, "std"),    # plano geral: dois caminhões
    # 00:25–00:34 a solidariedade em movimento
    (25.00, 1.80, "IMG_8376", 0.00, 1.0, 1.00, 0.50, 0.50, "std"),
    (26.80, 1.60, "IMG_8375", 0.50, 1.0, 1.00, 0.50, 0.50, "std"),
    (28.40, 1.80, "IMG_8379", 4.30, 0.6, 1.00, 0.50, 0.50, "std"),    # câmera lenta
    (30.20, 1.60, "IMG_8380", 3.00, 1.0, 1.00, 0.50, 0.50, "std"),
    (31.80, 0.70, "IMG_8380", 11.00, 1.0, 1.00, 0.50, 0.50, "std"),   # encurtado
    (32.50, 2.00, "IMG_8381", 0.70, 1.0, 1.00, 0.50, 0.50, "std"),
    # 00:34–00:40 Erick sobre a equipe do Fundo Social — plano aberto com todos
    (34.50, 5.80, "IMG_8386", 16.80, 1.0, 1.00, 0.50, 0.50, "int"),
    # 00:40–01:03 a importância da doação
    (40.30, 8.30, "IMG_8386", 64.95, 1.0, 1.08, 0.50, 0.45, "int"),   # Valkíria (on) — "irão diretamente..."
    (48.60, 2.70, "IMG_8386", 74.10, 1.0, 2.00, 0.63, 0.44, "int"),   # Erick (on)
    (51.30, 1.90, "IMG_8380", 7.00, 1.0, 1.00, 0.50, 0.50, "std"),
    (53.20, 2.20, "IMG_8377", 7.00, 1.0, 1.00, 0.50, 0.50, "std"),
    (55.40, 2.50, "IMG_8369", 0.50, 1.0, 1.00, 0.50, 0.50, "std"),
    (57.90, 2.50, "IMG_8370", 3.80, 1.0, 1.00, 0.50, 0.50, "std"),
    (60.40, 2.90, "IMG_8367", 1.50, 1.0, 1.00, 0.50, 0.50, "std"),
    # 01:03–01:12 clipe final
    (63.30, 2.00, "IMG_8380", 13.50, 1.0, 1.00, 0.50, 0.50, "std"),
    (65.30, 2.00, "IMG_8381", 4.00, 0.7, 1.00, 0.50, 0.50, "std"),
    (67.30, 1.50, "IMG_8376", 3.00, 1.0, 1.00, 0.50, 0.50, "std"),
    (68.80, 1.50, "IMG_8375", 2.80, 1.0, 1.00, 0.50, 0.50, "std"),
    (70.30, 1.70, "IMG_8377", 5.00, 1.0, 1.00, 0.50, 0.50, "std"),
    # 01:12–01:15 assinatura
    (72.00, 3.00, "CARD", 0.0, 1.0, 1.0, 0.5, 0.5, "card"),
]
END = 75.0

# falas (fonte IMG_8386): (início na timeline, entrada, saída, quem, texto da legenda)
SPEECH = [
    (5.00, 2.60, 4.40, "erick", "Estamos aqui com o pessoal do Fundo Social,"),
    (6.95, 5.75, 13.30, "erick", "em nome do presidente Paulo, do SIMESPI, fazendo uma entrega, ajudando aos mais necessitados que passaram por esse problema."),
    (14.80, 54.60, 64.80, "valk", "E essa doação vai ser muito importante, porque nós estamos fazendo porta a porta nas áreas que foram invadidas pela água, e estamos precisando realmente de colchões."),
    (30.65, 45.62, 49.40, "valk", "A gente é grato ao SIMESPI, que está sempre junto com a gente, não é só agora."),
    (34.65, 27.74, 30.72, "erick", "Vocês estão indo de porta em porta, ajudando as pessoas,"),
    (37.85, 33.78, 36.12, "erick", "e parabéns para vocês por toda a iniciativa."),
    (40.30, 64.95, 73.25, "valk", "Esses colchões irão diretamente, agora mesmo, para as moradias que já estão cadastradas, que estão necessitando."),
    (48.80, 74.30, 76.70, "erick", "Isso é importante: foi feito um pré-cadastro."),
    (51.30, 82.05, 85.95, "erick", "Isso está sendo direcionado 100% para quem precisa."),
    (55.40, 101.38, 109.25, "valk", "A cidade é uma cidade que acolhe todos, e não poderia ser diferente. Estamos aí, ajudando o nosso próximo."),
]
