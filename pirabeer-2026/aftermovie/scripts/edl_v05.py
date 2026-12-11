# -*- coding: utf-8 -*-
"""EDL V05 = V04 + ajustes finos do cliente (Hop Flyers, aérea das nuvens, "18", transição da euforia, assinatura).
EDL V04 — revisão do cliente sobre a V03 (gerada a partir da V03 com cortes em cascata, sem mudar a ordem).
Pedidos:
  - incluir takes de Ampere, Cachorro Magro e Nhô Quim
  - bandas mais curtas: 1 ou 2 takes curtos de cada atração
  - retirar o take do portal PiraBeer 26/11 (print do cliente) com corte seco
  - retirar o logo que aparecia como sombra em ~0:20
  - retirar a fala sobre bandas sem imagem do falante (voz do Paulo na transição 2)
  - menos aéreas
  - PassaChopp: incluir take do copo
  - retirar o take de 2:00 (D29#27) e a moça loira de top branco (D28#0)
  - fechar com o logo do Governo do Estado (assinatura)
Todos os cortes têm duração múltipla de 0,5 s (1 batida a 120 BPM): a trilha continua no tempo."""
import copy
import edl_v03 as B

SEQ = 'PIRABEER_2026_AFTER_MOVIE_OFICIAL_V05'
REJEITADOS = (set(B.REJEITADOS) - {'D29#48'}) | {'D26#11', 'D29#27', 'D28#0', 'D29#47'}   # D29#47: moça é de outra cervejaria (cliente)
COLLAGE_TILES = B.COLLAGE_TILES
BREWERIES = B.BREWERIES
WATERMARK_GEO = B.WATERMARK_GEO
MARCADOS = B.MARCADOS


def _S(src, tin, shot, speed=1.0, track='V1', blk='', **kw):
    return dict(kind='shot', src=src, **{'in': tin}, shot=shot, speed=speed, track=track, blk=blk, **kw)


# ---- operações por início (t0) do plano na V03
#   ('del',)                      remove o plano
#   ('dur', nova)                 encurta/alonga pelo fim
#   ('cut_head', s)               remove s segundos do começo (ajusta o in)
#   ('repl', [(dur, dict), ...])  troca o plano por outro(s) com a mesma duração total
#   ('after', [(dur, dict), ...]) insere plano(s) depois deste
OPS = {
    20.05: ('set', dict(**{'in': 3.50}, speed=1.0)),     # tenda: começa depois da vinheta do logo (sombra em 0:20)
    24.55: ('del',),                                      # portal PiraBeer 26/11 (print do cliente) — corte seco
    30.55: ('repl', [(2.0, _S('P', 21.05, 'P', 1.0, blk=''))]),   # sai a aérea D26#0b: Paulo segue em quadro
    36.05: ('repl', [(1.0, _S('D27', 28.65, 'D27#12', 1.0))]),    # D27#17 vai para o PassaChopp
    38.05: ('repl', [(1.0, _S('D27', 50.45, 'D27#22', 1.0, note='Cachorro Magro (estande)'))]),  # D27#19 vai para o PassaChopp
    40.55: ('del',),                                      # Roda de Groove: fica 1 take de palco (+ abertura)
    52.55: ('repl', [(1.0, _S('C1', 0.0, 'C1', 0.8, track='V2', note='PassaChopp: copo-lembrança 4º PiraBeer e cartela em close')),
                     (1.35, _S('C2', 1.2, 'C2', 1.0, track='V2', note='PassaChopp: copo, sacola e cartela'))]),
    54.90: ('dur', 4.75),                                 # Ana em quadro até o fim da fala (sai a aérea de transição 1)
    57.30: ('del',),
    59.05: ('del',),                                      # moça loira de top branco
    63.05: ('del',),                                      # Maracangalha: 1 take
    64.55: ('dur', 1.0),                                  # guitarrista na chuva: 1 take curto
    66.05: ('del',),
    68.05: ('del',),                                      # rockabilly: 1 take
    70.05: ('dur', 1.0),                                  # cantora camiseta PiraBeer: 1 take curto
    73.55: ('dur', 1.0),                                  # Cólica Renal: telão + 1 take
    75.05: ('del',),
    78.55: ('del',),
    80.05: ('del',),
    81.05: ('dur', 1.5),
    110.05: ('repl', [(1.5, _S('D29', 80.80, 'D29#48', 1.0, track='V2', note='cervejaria: Cachorro Magro (porta-copo e copo da cervejaria)'))]),
    102.55: ('dur', 2.5),                                 # "18": termina antes de a cabeça do homem ao fundo entrar no 8 (máscara piscava)
    83.05: ('cut_head', 1.0),                             # aérea de transição 2 mais curta (corta o começo: o som da Aninha segue sincronizado)
    92.05: ('del',),                                      # banda de rock dia 3: 2 takes
    95.55: ('set', dict(**{'in': 76.50})),                # Nhô Quim mais longo
    98.05: ('after', [(1.0, _S('D29', 95.25, 'D29#56', 1.0, fx=['punch'], note='cervejaria: Ampere (copo Ampere entregue)'))]),
    119.55: ('del',),                                     # take de 2:00 (D29#27)
}
GROW = {95.55: 0.5}   # Nhô Quim: +0,5 s
POST = {'D28#5': dict(blk='DIA 2 — 28/11', fx=['flash_in']),
        'D26#0a': {'in': 0.55}}   # aérea das nuvens: trecho inicial do take (o final 'craquela')   # herda a abertura do Dia 2 (o D28#0 saiu)


def _build():
    old = [(t, t2, copy.deepcopy(d)) for (t, d), (t2, _) in zip(B.TL, B.TL[1:])]
    out = []            # (dur, dict)
    dels = []           # intervalos removidos (tempo V03)
    ins = []            # (ponto V03, duração inserida)
    for t0, t1, d in old:
        dur = t1 - t0
        op = OPS.get(round(t0, 2))
        if op is None:
            out.append((dur, d)); continue
        k = op[0]
        if k == 'del':
            dels.append((t0, t1)); continue
        if k == 'set':
            d.update(op[1]); out.append((dur, d))
        elif k == 'dur':
            nd = op[1]
            if nd < dur:
                dels.append((t0 + nd, t1))
            elif nd > dur:
                ins.append((t1, nd - dur))
            out.append((nd, d))
        elif k == 'cut_head':
            s = op[1]
            dels.append((t0, t0 + s))
            d['in'] = d['in'] + s * d['speed']
            out.append((dur - s, d))
        elif k == 'repl':
            tot = sum(x for x, _ in op[1])
            if tot < dur:
                dels.append((t0 + tot, t1))
            out.extend(op[1])
        elif k == 'after':
            out.append((dur, d)); out.extend(op[1])
            ins.append((t1, sum(x for x, _ in op[1])))
    for t0, g in GROW.items():
        ins.append((t0 + 0.5, g))
        for i, (dur, d) in enumerate(out):
            if d.get('shot') == 'D29#44':
                out[i] = (dur + g, d)
    for dur, d in out:
        if d.get('shot') in POST: d.update(POST[d['shot']])
        if d['kind'] == 'collage':   # Hop Flyers: termina (7,79 s; a deformação começa em 7,90 s) antes de o copo chegar perto da câmera, onde o logo trocado deforma
            d['tiles'] = [(x[0], 6.20, x[2], 0.42) + tuple(x[4:]) if x[0] == 'HF' else x for x in d['tiles']]
    tl, t = [], 0.0
    for dur, d in out:
        tl.append((round(t, 3), d)); t += dur
    return tl, round(t, 3), dels, ins


_TL, _END, DELS, INS = _build()
for _t, _d in _TL:
    if _d['kind'] == 'endcard':   # V04: régua do Governo do Estado (arquivo enviado pelo cliente, sem alteração)
        _d['regua'] = 'governo_sp_turismo_regua.jpg'
        _d['st_center'] = True   # V05: marca da Secretaria centrada entre o 4º PiraBeer e a faixa do Estado
        _d['st_w'] = 672   # 1414/1600 visível x 672 = 594 px = largura visível do 4º PiraBeer (1120/1206 x 640)


def T(x, inside='start'):
    """Mapeia um tempo da V03 para a V04."""
    y = x
    for a, b in DELS:
        if x >= b:
            y -= (b - a)
        elif x > a:
            y -= (x - a)
    for p, g in INS:
        if x >= p:
            y += g
    return round(y, 3)


def _inside(x):
    return any(a < x < b for a, b in DELS)


END_CONTENT = T(B.END_CONTENT)
TOTAL = T(B.TOTAL)
TL = [(t, d) for t, d in _TL] + [(TOTAL, None)]
assert abs(_END - TOTAL) < 1e-6, (_END, TOTAL)

TEXTS = []
for sp in copy.deepcopy(B.TEXTS):
    sp['t0'] = T(sp['t0']); sp['t1'] = T(sp['t1'])
    if 'beats' in sp:
        sp['beats'] = [T(b) for b in sp['beats']]
    if sp['id'] == 'T3':
        sp['t0'] = round(sp['t0'] - 0.15, 3)   # o "18" ficou mais curto: o texto entra um pouco antes
    TEXTS.append(sp)

DIALOG = [(T(t), k, a, b) for (t, k, a, b) in B.DIALOG if not (t == 83.40 and k == 'P')]   # sai a voz do Paulo sem imagem
MUSIC_PLAN = [(n, T(a), T(b) + (1.5 if n == 'T5_dia3_climax' else 0.0), s) for (n, a, b, s) in B.MUSIC_PLAN]
MUSIC_FADES = dict(B.MUSIC_FADES, T5_dia3_climax=1.6)        # entrada da euforia: transição cruzada (antes era corte seco)
MUSIC_FADE_IN = dict(B.MUSIC_FADE_IN, T3_euforia=0.6)
STAGE_AUDIO = [(T(st[0]),) + tuple(st[1:]) for st in B.STAGE_AUDIO]
SFX = [(n, T(t), g) for (n, t, g) in B.SFX if not _inside(t) and not (n, t) in (('swoosh', 56.40), ('riser2', 57.05))]
_D2 = T(60.05)   # entrada do Dia 2 na V04
SFX += [('impact', T(33.05) - 0.02, 0.45),                       # entrada do Dia 1
        ('riser2', _D2 - 2.0, 0.4), ('impact', _D2 - 0.02, 0.55)]  # virada Dia 1 -> Dia 2 (sob a fala da Ana, mais baixo)
_EU = T(122.55)
SFX = [(n, t, {'impact': 0.2, 'bass': 0.45, 'clink': 0.25}.get(n, g) if abs(t - _EU) < 0.1 else g) for (n, t, g) in SFX]
SFX.sort(key=lambda x: x[1])
AMBIENT = sorted([(T(t), g) for (t, g) in B.AMBIENT if not _inside(t)] + [(T(60.05) + 0.15, 0.2)])
MARKERS = [(T(t), m.replace(' + voz do Paulo', '')) for (t, m) in B.MARKERS if t != 57.30]


def segments():
    out = []
    for (t, d), (t2, _) in zip(TL, TL[1:]):
        d = dict(d); d['t0'] = t; d['t1'] = t2
        d['f0'] = round(t * 30); d['f1'] = round(t2 * 30); d['n'] = d['f1'] - d['f0']
        out.append(d)
    return out


def used_ranges():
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
    seen = {}
    rng = []
    for src, shot, a, b, t in used_ranges():
        if src not in ('P', 'A', 'K'):
            if shot in seen:
                raise SystemExit(f'PLANO REPETIDO: {shot} em {seen[shot]} e {t}')
            seen[shot] = t
            if shot in REJEITADOS:
                raise SystemExit(f'PLANO RETIRADO PELO CLIENTE: {shot} em {t}')
        for (s2, a2, b2, t2) in rng:
            if s2 == src and a < b2 - 0.02 and a2 < b - 0.02:
                raise SystemExit(f'TRECHO SOBREPOSTO: {src} {a:.2f}-{b:.2f} (t={t}) x {a2:.2f}-{b2:.2f} (t={t2})')
        rng.append((src, a, b, t))
    return True
