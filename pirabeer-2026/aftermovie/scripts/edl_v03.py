# -*- coding: utf-8 -*-
"""EDL do aftermovie oficial PiraBeer 2026 — sequência PIRABEER_2026_AFTER_MOVIE_OFICIAL_V03.
V03 = V02 + revisão do cliente: Paulo reduzido, Garage Bomb sem a marca de encerramento do vídeo original,
troca de música suave na Aninha, marca da Secretaria padronizada (sem desfoque; ver norm_marca.py).
Base: Pira_final.xml (ajustes do cliente sobre a V01). Narrativa cronológica:
ABERTURA -> DIA 1 (27/11) -> transição aérea -> DIA 2 (28/11) -> transição aérea -> DIA 3 (29/11) -> ENCERRAMENTO.
Tempos em segundos; grid musical 120 BPM (batidas em 0,05 + 0,5n).
'shot' = id do plano detectado na fonte. Sufixo de letra (ex.: D26#9e) = sub-take aéreo distinto dentro do mesmo arquivo.
Planos retirados pelo cliente na Pira_final.xml NÃO são reutilizados (ver REJEITADOS)."""

SEQ = 'PIRABEER_2026_AFTER_MOVIE_OFICIAL_V03'
END_CONTENT = 143.55      # entrada da assinatura
TOTAL = 152.55

TL = []


def S(t, src, tin, shot, speed=1.0, track='V1', blk='', **kw):
    TL.append((t, dict(kind='shot', src=src, **{'in': tin}, shot=shot, speed=speed, track=track, blk=blk, **kw)))


def C(t, kind, blk='', **kw):
    TL.append((t, dict(kind=kind, blk=blk, track='V3', **kw)))


# Planos que o cliente retirou na Pira_final.xml (não podem voltar)
REJEITADOS = {'D29#48', 'D29#57', 'D29#32@57.70', 'D29#61', 'D29#60', 'D26#12e', 'D28#3', 'D28#19', 'D26#9b', 'D28#2', 'split'}

# =============== BLOCO 01 — ABERTURA (mantida como na Pira_final.xml)
S(0.00, 'D26', 23.95, 'D26#9a', 0.68, blk='ABERTURA', fx=['fade_in'], zoom=(1.0, 1.07), note='drone 26/11 — tenda e cidade')
S(3.05, 'D27', 84.80, 'D27#32', 1.0, fx=['punch'])
S(4.05, 'D29', 35.60, 'D29#20', 1.0)
S(5.05, 'D28', 57.80, 'D28#31', 1.0)
S(5.55, 'D29', 45.80, 'D29#24', 1.0)
S(6.05, 'D28', 81.60, 'D28#36', 1.0)
S(6.30, 'D29', 47.90, 'D29#25', 1.0)
S(6.55, 'D27', 52.60, 'D27#23', 1.0, fx=['whip_out'])
S(7.05, 'D29', 61.50, 'D29#34', 0.92, fx=['flash_in'], zoom=(1.0, 1.08))
S(9.05, 'D29', 33.50, 'D29#19', 0.95, fx=['punch'])
S(11.05, 'D28', 66.50, 'D28#33', 1.0, fx=['punch'])
S(13.05, 'D27', 15.65, 'D27#5', 1.0, fx=['punch', 'whip_out'], wdir=-1)
C(15.05, 'pin', blk='CONTEXTO', src='D26', tin=8.92, shot='D26#4', speed=0.27,
  note='drone 26/11 zenital — marcador de localização rastreado (tracking 2D)')
S(19.05, 'D26', 6.75, 'D26#3', 1.0, note='estrutura 26/11 (montagem)')
S(20.05, 'D29', 3.15, 'D29#6', 1.25, note='tenda — movimentação acelerada')
S(21.55, 'D27', 37.40, 'D27#16', 2.0, note='entrada de público — hyperlapse')
S(23.05, 'D28', 31.60, 'D28#21', 3.0, note='tenda lotada — hyperlapse')
S(24.55, 'D26', 29.99, 'D26#11', 0.58, zoom=(1.0, 1.10), note='portal PiraBeer 26/11')
S(27.05, 'P', 17.55, 'P', 1.0, blk='DEPOIMENTO PAULO', lt=('Paulo', 'dentista, Piracicaba', 'paulo'), lt_dur=3.2)
S(30.55, 'D26', 2.98, 'D26#0b', 0.33, track='V2', zoom=(1.0, 1.06), note='drone 26/11 — Parque da Rua do Porto')

# =============== BLOCO 02 — DIA 1 (27/11) — público chegando, Roda de Groove, banda do palco roxo, brindes, PassaChopp
S(33.05, 'D27', 6.30, 'D27#1', 1.0, blk='DIA 1 — 27/11', fx=['punch'], note='público no estande')
S(34.05, 'D27', 12.30, 'D27#3', 1.0)
S(35.05, 'D27', 32.00, 'D27#14', 1.0, note='PALCO dia 1 — atração 1 (Roda de Groove)')
S(36.05, 'D27', 40.65, 'D27#17', 1.0)
S(37.05, 'D27', 26.50, 'D27#11', 1.0)
S(38.05, 'D27', 45.00, 'D27#19', 1.0)
S(39.05, 'D27', 82.40, 'D27#31', 1.0, fx=['punch'], note='PALCO dia 1 — atração 2 (Garage Bomb) — trecho sem a marca de encerramento do vídeo original')
S(40.55, 'D27', 62.20, 'D27#26', 1.0, note='celular filmando o palco (Roda de Groove)')
S(41.55, 'D27', 66.60, 'D27#28', 1.0)
S(42.55, 'D27', 55.20, 'D27#25', 1.0)
S(43.55, 'D27', 18.90, 'D27#7', 1.0)
S(44.55, 'D27', 80.40, 'D27#30', 1.0)
S(45.55, 'D27', 63.80, 'D27#27', 1.0, fx=['whip_out'])
S(46.55, 'D27', 9.70, 'D27#2', 1.5, blk='PASSACHOPP', fx=['whip_in'])
C(48.05, 'freeze', src='D27', tin=43.40, shot='D27#18', speed=0.4, note='freeze frame com composição gráfica (cartela)')
S(51.05, 'P', 37.40, 'P', 1.0, zoom=(1.12, 1.15), zc=(0.5, 0.33), blk='DEPOIMENTO PAULO')
S(52.55, 'D27', 28.65, 'D27#12', 0.6, track='V2')
S(54.90, 'A', 26.95, 'A', 1.0, blk='DEPOIMENTO ANA', lt=('Ana', 'analista de produto', 'ana'), lt_dur=2.2,
  note='troca Dia 1 -> Dia 2: a fala atravessa a passagem do drone e a troca de trilha')
# --------------- TRANSIÇÃO 1 — aérea inédita 26/11 + virada musical
S(57.30, 'D26', 26.25, 'D26#9e', 0.28, blk='TRANSIÇÃO', zoom=(1.0, 1.06), note='drone 26/11 — tenda e prédios (take inédito)')

# =============== BLOCO 03 — DIA 2 (28/11) — seis atrações no palco, Cólica Renal como ápice
S(59.05, 'D28', 0.10, 'D28#0', 1.0, blk='DIA 2 — 28/11', fx=['flash_in'])
S(60.05, 'D28', 5.05, 'D28#5', 1.0, note='PALCO dia 2 — atração 1 (banda com sax)')
S(61.05, 'D28', 9.60, 'D28#8', 1.0)
S(62.05, 'D28', 12.25, 'D28#9', 1.0, note='PALCO dia 2 — atração 2 (Maracangalha)')
S(63.05, 'D28', 14.00, 'D28#11', 1.0, fx=['punch'])
S(64.55, 'D28', 16.60, 'D28#12', 1.0, note='PALCO dia 2 — guitarrista sob chuva')
S(66.05, 'D28', 19.75, 'D28#14', 0.88)
S(67.05, 'D28', 20.70, 'D28#15', 1.0, fx=['punch'], note='PALCO dia 2 — atração rockabilly')
S(68.05, 'D28', 22.60, 'D28#17', 1.0)
S(69.05, 'D28', 28.60, 'D28#20', 1.0)
S(70.05, 'D28', 45.00, 'D28#26', 1.0, note='PALCO dia 2 — cantora (camiseta PiraBeer)')
S(71.55, 'D28', 40.05, 'D28#24', 1.0)
S(72.55, 'D28', 7.20, 'D28#7', 1.0)
S(73.55, 'D28', 52.00, 'D28#30', 1.0, fx=['punch'], note='PALCO dia 2 — telão de abertura (Cólica Renal)')
S(75.05, 'D28', 61.30, 'D28#32', 1.0)
S(76.05, 'D28', 43.20, 'D28#25', 1.0)
S(77.05, 'D28', 38.85, 'D28#23', 0.8, note='público dançando (substitui depoimento do Paulo)')
S(78.55, 'D28', 72.50, 'D28#34', 1.0, fx=['punch'])
S(79.55, 'D28', 46.80, 'D28#27', 0.5, note='PALCO dia 2 — cantora (vestido preto)')
S(80.05, 'D28', 77.00, 'D28#35', 1.0)
S(81.05, 'D28', 84.00, 'D28#37', 1.0, zoom=(1.0, 1.06))
# --------------- TRANSIÇÃO 2 — aérea diferente (revelação entre nuvens)
S(83.05, 'D26', 0.55, 'D26#0a', 0.38, blk='TRANSIÇÃO', zoom=(1.0, 1.05), note='drone 26/11 — revelação entre nuvens (take inédito)')

# =============== BLOCO 04 — DIA 3 (29/11) — progressão de energia
S(85.55, 'D29', 6.00, 'D29#7', 1.0, blk='DIA 3 — 29/11', note='PALCO dia 3 — atração 1 (Aninha) — trecho único, som original')
S(87.55, 'D29', 40.65, 'D29#22', 1.0, fx=['flash_in'])
S(88.55, 'D29', 63.60, 'D29#35', 1.0, note='PALCO dia 3 — atração 2 (banda de rock)')
S(89.55, 'D29', 38.80, 'D29#21', 1.0)
S(90.05, 'D29', 71.00, 'D29#41', 1.0)
S(91.05, 'D29', 42.50, 'D29#23', 1.0, fx=['punch'])
S(92.05, 'D29', 73.10, 'D29#42', 1.0)
S(93.05, 'D29', 50.80, 'D29#26', 1.0, fx=['whip_out'])
# cervejarias: 9 na montagem rápida + 6 na colagem + Ampere (rotoscopia "18") + Cachorro Magro e HZB (inserts do Kaique) = 18
brands = [('D29', 56.00, 'D29#30', 1.0, 'Dama Bier'), ('D29', 69.35, 'D29#39', 1.0, 'Komtainer Beer'),
          ('D29', 75.60, 'D29#43', 1.0, 'Cevada Pura'), ('D29', 76.60, 'D29#44', 1.0, 'Nhô Quim'),
          ('D29', 77.65, 'D29#45', 1.0, 'Vitruviana'), ('D29', 78.40, 'D29#46', 1.0, 'Casa da Mina'),
          ('D29', 84.60, 'D29#50', 1.0, 'Vibeer'), ('D29', 92.00, 'D29#54', 1.0, 'A Tutta Birra'),
          ('D29', 58.00, 'D29#32', 0.9, 'Seven Hands')]
for i, (s, tin, sh, sp, nm) in enumerate(brands):
    S(94.05 + 0.5 * i, s, tin, sh, sp, blk='CERVEJARIAS' if i == 0 else '', fx=['punch'] if i % 2 == 0 else [], note=f'cervejaria: {nm}')
COLLAGE_TILES = [('D28', 24.10, 'D28#18', 0.8, 'Panela Cervejeira'),
                 ('HF', 6.60, 'HF#1', 0.55, 'Hop Flyers', (0.12, 0.33, 0.70, 0.4025)),
                 ('D29', 68.15, 'D29#38', 0.3, 'Peixe Para', (0.26, 0.349, 0.42, 0.2415)),
                 ('D27', 20.95, 'D27#8', 0.4, 'Green'),
                 ('D29', 93.75, 'D29#55', 0.33, 'Em Nome do Malte'), ('D29', 67.30, 'D29#37', 0.2, 'Sexto Sentido')]
C(98.55, 'collage', tiles=[t[:4] + t[5:] for t in COLLAGE_TILES], note='colagem animada 2x3 — 6 cervejarias (Hop Flyers no quadro 2)')
C(102.55, 'roto18', src='D29', tin=86.28, shot='D29#51', speed=0.275, note='"18" atrás da pessoa (rotoscopia) — Ampere')
BREWERIES = [b[4] for b in brands] + [t[4] for t in COLLAGE_TILES] + ['Ampere', 'Cachorro Magro', 'HZB']
assert len(set(BREWERIES)) == 18, BREWERIES
S(106.55, 'K', 13.80, 'K', 1.0, blk='DEPOIMENTO KAIQUE', lt=('Kaique', 'fornecedor automotivo', 'kaique'), lt_dur=3.3)
S(107.37, 'K', 15.62, 'K', 1.0, zoom=(1.10, 1.12), zc=(0.5, 0.36))
S(110.05, 'D29', 79.38, 'D29#47', 0.7, track='V2', note='cervejaria: Cachorro Magro (única aparição)')
S(111.55, 'K', 19.80, 'K', 1.0)
S(112.55, 'D29', 89.90, 'D29#53', 0.93, track='V2', note='cervejaria: HZB')
# gastronomia
S(113.55, 'D29', 98.40, 'D29#58', 1.0, blk='GASTRONOMIA', fx=['whip_in'], note='sorvete de casquinha — única comida no material bruto')
S(114.55, 'D29', 103.95, 'D29#63', 0.72, zoom=(1.0, 1.08))
S(116.05, 'D29', 103.12, 'D29#62', 0.8)
S(117.05, 'D28', 49.40, 'D28#29', 1.0)
S(118.55, 'D29', 99.85, 'D29#59', 1.0)
S(119.05, 'D28', 48.80, 'D28#28', 0.9)
S(119.55, 'D29', 52.90, 'D29#27', 0.47, zoom=(1.0, 1.06))
S(121.55, 'D29', 9.40, 'D29#8', 1.0)
# euforia — amigos e família
S(122.55, 'D29', 32.00, 'D29#18', 1.0, blk='EUFORIA', fx=['punch'])
S(123.55, 'A', 8.55, 'A', 1.0, blk='DEPOIMENTO ANA')
S(126.05, 'D29', 66.00, 'D29#36', 0.83, track='V2')
S(127.55, 'A', 12.55, 'A', 1.0, zoom=(1.15, 1.18), zc=(0.5, 0.35))
S(128.55, 'D29', 82.40, 'D29#49', 1.0)
S(129.55, 'P', 46.50, 'P', 1.0, zoom=(1.08, 1.12), zc=(0.5, 0.33), blk='DEPOIMENTO PAULO')

# =============== BLOCO 05 — ENCERRAMENTO (texto 7 sobre aérea + assinatura sobre aérea)
S(131.55, 'D26', 39.10, 'D26#12h', 0.35, blk='ENCERRAMENTO', fx=['flash_in'], zoom=(1.0, 1.06), note='drone 26/11 — tenda e lago ao pôr do sol')
S(134.55, 'D29', 105.15, 'D29#64', 0.42)
S(136.55, 'D28', 37.70, 'D28#22', 0.55)
S(138.55, 'D28', 4.00, 'D28#4', 0.48)
S(140.55, 'D27', 30.10, 'D27#13', 0.5)
C(END_CONTENT, 'endcard', blk='ASSINATURA', bg=('D26', 40.25, 'D26#12i', 0.11), note='logos sobre aérea 26/11 (parque e cidade)')
TL.append((TOTAL, None))

# =============== LETTERINGS (texto exato do roteiro da contratante)
TEXTS = [
    dict(id='T1', t0=7.05, t1=15.05, kind='stack',
         phrases=['Três dias,', 'muitos brindes,', 'música boa e', 'grandes encontros.'], beats=[7.05, 9.05, 11.05, 13.05]),
    # ajuste do cliente na Pira_final.xml: posição +0,0385 (desce ~37 px) e saída em ~22,9 s
    dict(id='T2', t0=15.55, t1=22.95, text='De 27 a 29 de novembro, o Parque da Rua do Porto foi palco da quarta edição do Pira Beer – Festival de Cerveja Artesanal.',
         hl=('27 a 29 de novembro', 'Parque da Rua do Porto', 'Pira Beer'), manual=['De 27 a 29 de novembro,', 'o Parque da Rua do Porto', 'foi palco da quarta edição', 'do Pira Beer – Festival de', 'Cerveja Artesanal.'], size=76, yc=1457, stagger=0.09),
    dict(id='T6', t0=46.8, t1=50.95, text='E com o PassaChopp, o público foi convidado a explorar novos sabores e levar para casa uma lembrança exclusiva',
         hl=('PassaChopp',), size=70, yc=1480, stagger=0.06),
    dict(id='T5', t0=67.3, t1=76.8, text='Nove atrações musicais deram o ritmo dessa festa, com muita música boa e energia contagiante.',
         hl=('Nove atrações musicais',), size=78, yc=1420, stagger=0.1),
    dict(id='T3', t0=102.95, t1=106.5, text='cervejarias artesanais reunidas, com diferentes estilos, sabores e experiências',
         hl=('cervejarias artesanais',), size=76, yc=1450, stagger=0.06, note='o número "18" está na composição V3 (atrás da pessoa)'),
    dict(id='T4', t0=113.8, t1=122.35, text='A gastronomia também marcou presença, tornando o festival um espaço de convivência e harmonização de sabores',
         hl=('gastronomia',), size=76, yc=1420, stagger=0.1),
    dict(id='T7', t0=131.8, t1=143.35, text='Mais do que um festival, o PiraBeer fortalece o turismo, movimenta a economia e consolida Piracicaba como destino de grandes experiências.',
         hl=('PiraBeer', 'turismo', 'economia', 'Piracicaba'), manual=['Mais do que um festival, o', 'PiraBeer fortalece o turismo,', 'movimenta a economia e', 'consolida Piracicaba como', 'destino de grandes experiências.'], size=72, yc=1380, stagger=0.12),
]

# =============== DEPOIMENTOS (A1): (início na timeline, arquivo, in, out)
DIALOG = [
    (27.05, 'P', 17.55, 22.98),
    (51.05, 'P', 37.40, 41.25),
    (54.95, 'A', 27.00, 31.70),      # V03: Ana na troca Dia 1 -> Dia 2
    (83.40, 'P', 28.15, 29.62),      # V03: Paulo só voz ("As bandas tão incríveis") na troca Dia 2 -> Dia 3
    (106.55, 'K', 13.80, 14.62), (107.37, 'K', 15.62, 21.85),
    (123.55, 'A', 8.55, 13.45),
    (129.55, 'P', 46.50, 48.35),
]

# =============== TRILHA — 5 faixas em 4 momentos (faixa, início vídeo, fim vídeo, início na fonte)
MUSIC_PLAN = [
    ('T1_expectativa', 0.0, 27.05, 1.48),      # abertura: expectativa -> impacto em 7,05
    ('T4_dia1_festivo', 27.05, 57.80, 10.03),  # dia 1: groove festivo (entrada da banda completa em 33,05)
    ('T2_rock', 59.05, 85.55, 0.03),           # dia 2: rock
    ('T5_dia3_climax', 86.55, 122.60, 0.03),   # dia 3: clímax (após som original da Aninha)
    ('T3_euforia', 122.55, TOTAL, 21.53),      # euforia final — golpe final em 147,05 ("Ah, já acabou")
]
MUSIC_FADES = {'T4_dia1_festivo': 1.2, 'T2_rock': 1.5, 'T5_dia3_climax': 0.08}
MUSIC_FADE_IN = {'T5_dia3_climax': 1.0}   # V03: T5 sobe em 1 s (86,55–87,55) enquanto o som da Aninha desce
# som original do palco (A2): (início vídeo, fonte, in, duração, ganho)
STAGE_AUDIO = [(85.05, 'D29', 5.50, 2.80, 0.9, 0.5, 1.0)]   # (t, fonte, in, dur, ganho, fade-in, fade-out) — sincronizado com a imagem
SFX = [('riser4', 3.05, 0.55), ('bass', 7.05, 0.9), ('impact', 7.02, 0.55),
       ('tick', 9.05, 0.35), ('tick', 11.05, 0.35), ('tick', 13.05, 0.35),
       ('riser2', 13.05, 0.4), ('bass', 15.05, 0.55), ('tick2', 15.40, 0.35),
       ('impact', 33.03, 0.45), ('clink', 33.10, 0.35),
       ('shutter', 49.55, 0.7), ('bass', 49.55, 0.45),
       ('swoosh', 56.40, 0.5), ('riser2', 57.05, 0.6), ('bass', 59.05, 0.9), ('impact', 59.03, 0.55),
       ('swoosh', 82.90, 0.5), ('riser4', 83.55, 0.22), ('bass', 87.55, 0.45),
       ('riser2', 96.55, 0.35), ('bass', 98.55, 0.5),
       ('tick', 98.65, 0.22), ('tick', 98.87, 0.22), ('tick', 99.09, 0.22), ('tick', 99.31, 0.22), ('tick', 99.53, 0.22), ('tick', 99.75, 0.22),
       ('swoosh', 102.15, 0.6), ('riser2', 100.55, 0.4), ('bass', 102.55, 0.95), ('impact', 102.53, 0.5),
       ('pour', 113.55, 0.32), ('bass', 122.55, 0.7), ('impact', 122.53, 0.4), ('clink', 122.6, 0.3),
       ('riser2', 129.55, 0.3), ('bass', 131.55, 0.6),
       ('impact', 143.53, 0.5), ('bass', 143.55, 0.6)]
AMBIENT = [(3.05, 0.22), (59.2, 0.2), (87.6, 0.22), (102.6, 0.2), (128.6, 0.2), (143.6, 0.2)]

MARKERS = [(0.0, '01 ABERTURA'), (7.05, 'TEXTO 1'), (15.05, 'CONTEXTO / TEXTO 2'), (27.05, 'DEPOIMENTO — Paulo'),
           (33.05, '02 DIA 1 — 27/11'), (46.55, 'PASSACHOPP / TEXTO 6'), (51.05, 'DEPOIMENTO — Paulo (PassaChopp)'),
           (54.90, 'DEPOIMENTO — Ana (troca Dia 1 → Dia 2)'), (57.30, 'TRANSIÇÃO aérea 1'), (59.05, '03 DIA 2 — 28/11'), (67.3, 'TEXTO 5'), 
           (83.05, 'TRANSIÇÃO aérea 2 + voz do Paulo'), (85.55, '04 DIA 3 — 29/11'), (94.05, 'CERVEJARIAS'), (102.55, 'TEXTO 3 — 18'),
           (106.55, 'DEPOIMENTO — Kaique'), (113.55, 'GASTRONOMIA / TEXTO 4'), (122.55, 'EUFORIA'), (123.55, 'DEPOIMENTO — Ana'),
           (129.55, 'DEPOIMENTO — Paulo (encerramento)'), (131.55, '05 ENCERRAMENTO / TEXTO 7'), (143.55, 'ASSINATURA')]


def segments():
    out = []
    for (t, d), (t2, _) in zip(TL, TL[1:]):
        d = dict(d); d['t0'] = t; d['t1'] = t2
        d['f0'] = round(t * 30); d['f1'] = round(t2 * 30); d['n'] = d['f1'] - d['f0']
        out.append(d)
    return out


def used_ranges():
    """(fonte, plano, in, out na fonte, início na timeline) de toda imagem usada, inclusive dentro das composições."""
    import lib_after as L
    out = []
    for s in segments():
        dur = s['t1'] - s['t0']
        if s['kind'] == 'shot':
            sp = s['speed']
            span = (L.speed_curve(sp, s['n'])[-1] if not isinstance(sp, (int, float)) else dur * sp)
            out.append((s['src'], s['shot'], s['in'], s['in'] + span, s['t0']))
        elif s['kind'] in ('pin', 'roto18', 'freeze'):
            out.append((s['src'], s['shot'], s['tin'], s['tin'] + dur * s['speed'], s['t0']))
        elif s['kind'] == 'collage':
            for x in s['tiles']:
                out.append((x[0], x[2], x[1], x[1] + dur * x[3], s['t0']))
        elif s['kind'] == 'endcard' and s.get('bg'):
            b = s['bg']; out.append((b[0], b[2], b[1], b[1] + dur * b[3], s['t0']))
    return out


def check_unique():
    """Nenhuma imagem repetida: (1) o mesmo plano detectado não pode aparecer duas vezes (mesmo com outro zoom/velocidade/efeito);
    (2) intervalos da mesma fonte não podem se sobrepor. Depoimentos (P/A/K) são uma câmera contínua: valem só a regra (2)."""
    seen = {}
    rng = []
    for src, shot, a, b, t in used_ranges():
        if src not in ('P', 'A', 'K'):
            if shot in seen:
                raise SystemExit(f'PLANO REPETIDO: {shot} em {seen[shot]} e {t}')
            seen[shot] = t
            base = shot.rstrip('abcdefghijklmnopqrstuvwxyz')
            if base in REJEITADOS and not shot[-1].isalpha():
                raise SystemExit(f'PLANO RETIRADO PELO CLIENTE: {shot} em {t}')
        for (s2, a2, b2, t2) in rng:
            if s2 == src and a < b2 - 0.02 and a2 < b - 0.02:
                raise SystemExit(f'TRECHO REPETIDO: {src} {a:.2f}-{b:.2f} (t={t}) x {a2:.2f}-{b2:.2f} (t={t2})')
        rng.append((src, a, b, t))
    if 'D29#32' in seen:   # Seven Hands: só o trecho limpo, sem o quadro estourado (57,5–57,9)
        r = [x for x in used_ranges() if x[1] == 'D29#32'][0]
        assert r[2] >= 57.95, r
    return seen

# Marca-d'água: ajuste do cliente na Pira_final.xml (Basic Motion escala 107, centro (0,00057; -0,0221), Opacidade 40)
WATERMARK = (1.07, 0.000569701, -0.0220813, 0.40)


# =============== V03: marca da Secretaria padronizada (medida na marca gravada — ver norm_marca.py)
# (largura px, x, y, opacidade) — igual à marca gravada nos vídeos 26.11/28.11 normalizados
WATERMARK_GEO = (439.0, 588.5, 99.0, 0.70)
MARCADOS = ('D26', 'D28')   # já trazem a marca gravada no padrão -> a marca-d'água V5 não entra por cima


def _sem_zoom_nos_marcados():
    """Escala animada mudaria o tamanho da marca gravada: planos de D26/D28 ficam sem zoom/punch."""
    for t, d in TL:
        if d and d.get('src') in MARCADOS:
            d.pop('zoom', None)
            if d.get('fx'):
                d['fx'] = [f for f in d['fx'] if f != 'punch']


_sem_zoom_nos_marcados()
