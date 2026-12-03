# -*- coding: utf-8 -*-
"""EDL do aftermovie oficial PiraBeer 2026 — sequência PIRABEER_2026_AFTER_MOVIE_OFICIAL_V01.
Tempos de linha do tempo em segundos (trilha a 120 BPM, batidas em 0,05 + 0,5n).
'shot' = id do plano na fonte (para garantir que nenhum take se repita)."""

END_CONTENT = 131.05      # fim do conteúdo / entrada da cartela
TOTAL = 140.0

# (início, dict) — o fim é o início do próximo item
TL = []


def S(t, src, tin, shot, speed=1.0, track='V1', blk='', **kw):
    TL.append((t, dict(kind='shot', src=src, **{'in': tin}, shot=shot, speed=speed, track=track, blk=blk, **kw)))


def C(t, kind, blk='', **kw):
    TL.append((t, dict(kind=kind, blk=blk, track='V3', **kw)))


# ---------------- 1. ABERTURA — aéreas, público, brindes e shows; cortes rápidos
S(0.00, 'D26', 23.95, 'D26#9a', 0.68, blk='ABERTURA', fx=['fade_in'], zoom=(1.0, 1.07), note='drone 26/11 — tenda e cidade')
S(3.05, 'D27', 84.80, 'D27#32', 1.0, fx=['punch'])
S(4.05, 'D29', 35.60, 'D29#20', 1.0)
S(5.05, 'D28', 57.80, 'D28#31', 1.0)
S(5.55, 'D29', 45.80, 'D29#24', 1.0)
S(6.05, 'D28', 81.60, 'D28#36', 1.0)
S(6.30, 'D29', 47.90, 'D29#25', 1.0)
S(6.55, 'D27', 52.60, 'D27#23', 1.0, fx=['whip_out'])
# drop — texto 1 (tipografia cinética, uma frase por batida forte)
S(7.05, 'D29', 61.50, 'D29#34', 0.92, fx=['flash_in'], zoom=(1.0, 1.08))
S(9.05, 'D29', 33.50, 'D29#19', 0.95, fx=['punch'])
S(11.05, 'D28', 66.50, 'D28#33', 1.0, fx=['punch'])
S(13.05, 'D27', 15.65, 'D27#5', 1.0, fx=['punch', 'whip_out'], wdir=-1)
# ---------------- 2. CONTEXTO — drone + estrutura + movimentação (hyperlapse)
C(15.05, 'pin', blk='CONTEXTO', src='D26', tin=8.92, shot='D26#4', speed=0.27,
  note='drone 26/11 zenital — marcador de localização rastreado (tracking 2D)')
S(19.05, 'D26', 6.75, 'D26#3', 1.0, note='estrutura 26/11 (montagem)')
S(20.05, 'D29', 3.15, 'D29#6', 1.25, note='tenda — movimentação acelerada')
S(21.55, 'D27', 37.40, 'D27#16', 2.0, note='entrada de público — hyperlapse com motion blur')
S(23.05, 'D28', 31.60, 'D28#21', 3.0, note='tenda lotada — hyperlapse')
S(24.55, 'D26', 29.99, 'D26#11', 0.58, zoom=(1.0, 1.10), note='portal PiraBeer 26/11')
# depoimento Paulo 1 (A1 de 27.05 a 32.48)
S(27.05, 'P', 17.55, 'P', 1.0, blk='DEPOIMENTO PAULO', lt=('Paulo', 'dentista, Piracicaba'))
S(29.85, 'D26', 2.98, 'D26#0', 0.33, track='V2', zoom=(1.0, 1.06), note='drone 26/11 — Parque da Rua do Porto')
# ---------------- 3. CERVEJARIAS — marcas em transição rápida
# As 18 cervejarias oficiais (lista divulgada pela organização): 12 na montagem rápida + 6 na colagem.
# Cada take foi conferido quadro a quadro: a marca aparece legível no trecho usado.
brands = [('D29', 56.00, 'D29#30', 'Dama Bier'), ('D29', 69.35, 'D29#39', 'Komtainer Beer'),
          ('D29', 75.60, 'D29#43', 'Cevada Pura'), ('D29', 76.60, 'D29#44', 'Nhô Quim'),
          ('D29', 77.65, 'D29#45', 'Vitruviana'), ('D29', 78.40, 'D29#46', 'Casa da Mina'),
          ('D29', 81.20, 'D29#48', 'Cachorro Magro'), ('D29', 84.60, 'D29#50', 'Vibeer'),
          ('D29', 89.90, 'D29#53', 'HZB'), ('D29', 92.00, 'D29#54', 'A Tutta Birra'),
          ('D29', 57.70, 'D29#32', 'Seven Hands'), ('D28', 39.05, 'D28#23', 'Hop Flyers')]
BRAND_TAGS = []
for i, (s, tin, sh, nm) in enumerate(brands):
    t = 32.55 + 0.5 * (i + 1)
    S(t, s, tin, sh, 1.0, blk='CERVEJARIAS' if i == 0 else '', fx=['punch'] if i % 2 == 0 else [], note=f'cervejaria {i + 1:02d}/18: {nm}')
    BRAND_TAGS.append((t, i + 1, nm))
COLLAGE_TILES = [('D28', 24.10, 'D28#18', 0.8, 'Panela Cervejeira'), ('D29', 58.55, 'D29#33', 0.22, 'Peixe Para'),
                 ('D27', 24.45, 'D27#10', 0.55, 'Ampere'), ('D27', 20.95, 'D27#8', 0.45, 'Green'),
                 ('D29', 93.75, 'D29#55', 0.33, 'Em Nome do Malte'), ('D29', 67.30, 'D29#37', 0.2, 'Sexto Sentido')]
C(39.05, 'collage', tiles=[t[:4] for t in COLLAGE_TILES], names=[(13 + i, t[4]) for i, t in enumerate(COLLAGE_TILES)],
  note='colagem animada 2x3 — cervejarias 13 a 18')
BREWERIES = [b[3] for b in brands] + [t[4] for t in COLLAGE_TILES]
assert len(set(BREWERIES)) == 18
C(43.05, 'roto18', src='D29', tin=86.28, shot='D29#51', speed=0.275, note='"18" atrás da pessoa (rotoscopia)')
# depoimento Kaique (A1 47.05–54.10, com corte de "várias," coberto por insert)
S(47.05, 'K', 13.80, 'K', 1.0, blk='DEPOIMENTO KAIQUE', lt=('Kaique', 'fornecedor automotivo'))
S(47.87, 'D29', 79.38, 'D29#47', 0.7, track='V2')
S(49.55, 'K', 17.30, 'K', 1.0, zoom=(1.18, 1.22), zc=(0.5, 0.36))
S(51.55, 'D29', 95.10, 'D29#56', 0.93, track='V2')
S(53.05, 'K', 20.80, 'K', 1.0)
# ---------------- 4. GASTRONOMIA
S(54.05, 'D29', 101.90, 'D29#61', 0.8, blk='GASTRONOMIA', fx=['whip_in'])
S(55.55, 'D29', 103.12, 'D29#62', 0.8)
S(56.55, 'D29', 103.95, 'D29#63', 0.72, zoom=(1.0, 1.08))
S(58.05, 'D29', 98.40, 'D29#58', 1.0)
S(59.05, 'D29', 100.65, 'D29#60', 0.8)
S(60.55, 'D29', 99.85, 'D29#59', 1.0)
S(61.05, 'D27', 22.60, 'D27#9', 1.0, zoom=(1.0, 1.06))
S(62.55, 'D27', 50.30, 'D27#22', 1.0)
S(64.05, 'D28', 49.40, 'D28#29', 1.0, fx=['whip_out'])
# ---------------- 5. SHOWS
S(65.05, 'D26', 37.05, 'D26#12e', 0.6, blk='SHOWS', fx=['whip_in'], note='drone 26/11 — lago e barco')
S(67.05, 'D27', 82.30, 'D27#31', 1.0, fx=['flash_in'])
C(69.05, 'split', bands=[('D27', 31.95, 'D27#14', 0.6), ('D29', 5.10, 'D29#7', 1.0), ('D28', 14.00, 'D28#11', 0.56)],
  note='split screen animado — três atrações')
S(73.05, 'D28', 61.30, 'D28#32', 1.0, fx=['punch'])
S(74.05, 'D28', 20.70, 'D28#15', 1.0)
S(74.55, 'D28', 22.60, 'D28#17', 1.0)
S(75.05, 'D29', 9.40, 'D29#8', 1.0, fx=['punch'])
S(76.05, 'D28', 19.75, 'D28#14', 1.0)
S(76.55, 'D29', 71.00, 'D29#41', 1.0)
S(77.05, 'D29', 19.50, 'D29#13', 1.0, fx=['punch'])
S(78.05, 'D29', 14.40, 'D29#11', 1.0)
S(78.55, 'D28', 5.05, 'D28#5', 1.0)
S(79.05, 'D29', 40.65, 'D29#22', 1.0, fx=['punch'])
S(80.05, 'D28', 72.50, 'D28#34', 1.0)
S(80.55, 'D28', 77.00, 'D28#35', 1.0, fx=['whip_out'])
S(81.05, 'P', 28.15, 'P', 1.0, zoom=(1.22, 1.26), zc=(0.5, 0.30), blk='DEPOIMENTO PAULO')
S(82.55, 'D28', 84.00, 'D28#37', 1.0)
S(84.05, 'D29', 42.50, 'D29#23', 1.0, fx=['whip_out'])
# ---------------- 6. PASSACHOPP
S(85.05, 'D27', 9.70, 'D27#2', 1.5, blk='PASSACHOPP', fx=['whip_in'])
C(86.55, 'freeze', src='D27', tin=43.40, shot='D27#18', speed=0.4, note='freeze frame com composição gráfica (cartela)')
S(89.55, 'P', 37.40, 'P', 1.0, zoom=(1.12, 1.15), zc=(0.5, 0.33), blk='DEPOIMENTO PAULO')
S(91.05, 'D27', 28.65, 'D27#12', 0.93, track='V2')
S(92.55, 'D28', 1.85, 'D28#2', 0.6, track='V2')
S(94.05, 'P', 43.70, 'P', 1.0, zoom=(1.0, 1.03))
# ---------------- 7. BRINDES, SORRISOS, MELHORES MOMENTOS
S(95.05, 'D27', 12.30, 'D27#3', 1.0, blk='MELHORES MOMENTOS', fx=['punch'])
S(97.05, 'A', 8.55, 'A', 1.0, blk='DEPOIMENTO ANA', lt=('Ana', 'analista de produto'))
S(99.05, 'D29', 66.00, 'D29#36', 0.83, track='V2')
S(100.55, 'A', 12.05, 'A', 1.0, zoom=(1.15, 1.18), zc=(0.5, 0.35))
best = [(102.05, 'D29', 50.80, 'D29#26', 1.0), (103.05, 'D28', 28.60, 'D28#20', 1.0), (104.05, 'D27', 66.60, 'D27#28', 1.0),
        (105.05, 'D29', 82.40, 'D29#49', 1.0), (105.55, 'D28', 2.80, 'D28#3', 1.0), (106.05, 'D27', 18.90, 'D27#7', 1.0),
        (107.05, 'D27', 55.20, 'D27#25', 1.0), (108.05, 'D29', 52.90, 'D29#27', 1.0), (108.55, 'D29', 68.20, 'D29#38', 1.0),
        (109.05, 'D27', 80.40, 'D27#30', 1.0), (110.05, 'D28', 40.05, 'D28#24', 1.0), (111.05, 'D29', 26.20, 'D29#15', 1.0),
        (112.05, 'D27', 63.80, 'D27#27', 1.0)]
for i, (t, s, tin, sh, sp) in enumerate(best):
    S(t, s, tin, sh, sp, fx=['punch'] if i % 3 == 0 else [])
S(113.05, 'D28', 27.62, 'D28#19', [(0, 1.4), (0.35, 0.35), (0.8, 0.35), (1.0, 1.0)], note='speed ramp com curva suave no brinde')
S(114.55, 'D29', 87.45, 'D29#52', 1.0)
S(115.55, 'D27', 40.65, 'D27#17', 1.0)
S(116.55, 'D29', 38.80, 'D29#21', 1.0, fx=['whip_out'])
S(117.05, 'P', 46.50, 'P', 1.0, zoom=(1.08, 1.12), zc=(0.5, 0.33), blk='DEPOIMENTO PAULO')
# ---------------- 8. FECHAMENTO INSTITUCIONAL (texto 7)
S(119.05, 'D26', 26.70, 'D26#9b', 0.575, blk='FECHAMENTO', fx=['flash_in'], zoom=(1.0, 1.06), note='drone 26/11 — pôr do sol')
S(123.05, 'D29', 16.10, 'D29#12', 0.75, zoom=(1.0, 1.05))
S(125.05, 'D27', 26.50, 'D27#11', 1.0)
S(127.05, 'D27', 62.20, 'D27#26', 0.7)
S(129.05, 'D28', 18.60, 'D28#13', 0.55)
C(END_CONTENT, 'endcard', blk='ASSINATURA')
TL.append((TOTAL, None))

# ---------------- LETTERINGS (texto exato do roteiro da contratante)
TEXTS = [
    dict(id='T1', t0=7.05, t1=15.05, kind='stack',
         phrases=['Três dias,', 'muitos brindes,', 'música boa e', 'grandes encontros.'], beats=[7.05, 9.05, 11.05, 13.05]),
    dict(id='T2', t0=15.55, t1=26.85, text='De 27 a 29 de novembro, o Parque da Rua do Porto foi palco da quarta edição do Pira Beer – Festival de Cerveja Artesanal.',
         hl=('27 a 29 de novembro', 'Parque da Rua do Porto', 'Pira Beer'), manual=['De 27 a 29 de novembro,', 'o Parque da Rua do Porto', 'foi palco da quarta edição', 'do Pira Beer – Festival de', 'Cerveja Artesanal.'], size=76, yc=1420, stagger=0.11),
    dict(id='T3', t0=43.45, t1=47.0, text='cervejarias artesanais reunidas, com diferentes estilos, sabores e experiências',
         hl=('cervejarias artesanais',), size=76, yc=1450, stagger=0.06, note='o número "18" está na composição V3 (atrás da pessoa)'),
    dict(id='T4', t0=54.35, t1=63.9, text='A gastronomia também marcou presença, tornando o festival um espaço de convivência e harmonização de sabores',
         hl=('gastronomia',), size=76, yc=1420, stagger=0.1),
    dict(id='T5', t0=67.3, t1=76.9, text='Nove atrações musicais deram o ritmo dessa festa, com muita música boa e energia contagiante.',
         hl=('Nove atrações musicais',), size=78, yc=1420, stagger=0.1),
    dict(id='T6', t0=85.3, t1=89.45, text='E com o PassaChopp, o público foi convidado a explorar novos sabores e levar para casa uma lembrança exclusiva',
         hl=('PassaChopp',), size=70, yc=1480, stagger=0.06),
    dict(id='T7', t0=119.3, t1=130.85, text='Mais do que um festival, o PiraBeer fortalece o turismo, movimenta a economia e consolida Piracicaba como destino de grandes experiências.',
         hl=('PiraBeer', 'turismo', 'economia', 'Piracicaba'), manual=['Mais do que um festival, o', 'PiraBeer fortalece o turismo,', 'movimenta a economia e', 'consolida Piracicaba como', 'destino de grandes experiências.'], size=72, yc=1380, stagger=0.12),
]

# ---------------- DEPOIMENTOS (A1): (início na timeline, arquivo, in, out)
DIALOG = [
    (27.05, 'P', 17.55, 22.98),
    (47.05, 'K', 13.80, 14.62), (47.87, 'K', 15.62, 21.85),
    (81.05, 'P', 28.15, 29.62),
    (89.55, 'P', 37.40, 41.25), (93.40, 'P', 43.05, 44.50),
    (97.05, 'A', 8.55, 13.45),
    (117.05, 'P', 46.50, 48.35),
]

# Marcadores de bloco
MARKERS = [(0.0, '01 ABERTURA'), (7.05, 'TEXTO 1'), (15.05, '02 CONTEXTO / TEXTO 2'), (27.05, 'DEPOIMENTO 1 — Paulo'),
           (33.05, '03 CERVEJARIAS'), (43.05, 'TEXTO 3 — 18'), (47.05, 'DEPOIMENTO 2 — Kaique'), (54.05, '04 GASTRONOMIA / TEXTO 4'),
           (65.05, '05 SHOWS'), (67.3, 'TEXTO 5'), (81.05, 'DEPOIMENTO 1 — Paulo (bandas)'), (85.05, '06 PASSACHOPP / TEXTO 6'),
           (89.55, 'DEPOIMENTO 1 — Paulo (PassaChopp)'), (95.05, '07 MELHORES MOMENTOS'), (97.05, 'DEPOIMENTO 3 — Ana'),
           (117.05, 'DEPOIMENTO 1 — Paulo (encerramento)'), (119.05, '08 FECHAMENTO / TEXTO 7'), (131.05, '09 ASSINATURA')]


def segments():
    out = []
    for (t, d), (t2, _) in zip(TL, TL[1:]):
        d = dict(d); d['t0'] = t; d['t1'] = t2
        d['f0'] = round(t * 30); d['f1'] = round(t2 * 30); d['n'] = d['f1'] - d['f0']
        out.append(d)
    return out


def check_unique():
    seen = {}
    for s in segments():
        ids = []
        if s['kind'] in ('shot', 'pin', 'roto18', 'freeze'):
            ids = [s['shot']]
        if s['kind'] == 'collage':
            ids = [x[2] for x in s['tiles']]
        if s['kind'] == 'split':
            ids = [x[2] for x in s['bands']]
        for i in ids:
            if i in ('P', 'A', 'K'):
                continue
            if i in seen:
                raise SystemExit(f'TAKE REPETIDO: {i} em {seen[i]} e {s["t0"]}')
            seen[i] = s['t0']
    return seen
