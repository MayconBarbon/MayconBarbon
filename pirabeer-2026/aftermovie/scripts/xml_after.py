# -*- coding: utf-8 -*-
"""Gera o XML (Final Cut Pro 7 XML / xmeml v4), importável no Adobe Premiere Pro.
Sequência PIRABEER_2026_AFTER_MOVIE_OFICIAL_V01 — 1080x1920, 30 fps, 48 kHz.
V1 imagens principais (fontes originais) | V2 inserts | V3 composições/VFX renderizados | V4 letterings | V5 marca-d'água
A1 depoimentos | A2 ambiente | A3 trilha | A4 efeitos sonoros.
Os caminhos usam a raiz ROOT_URL; ao importar, o Premiere pede para localizar a mídia (ver LEIA-ME)."""
import os, sys, json, shutil, subprocess
from xml.sax.saxutils import escape
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_after import WORK, ROOT, FPS, W, H, ORIG
import importlib
E = importlib.import_module(os.environ.get('AFTER_EDL', 'edl_after'))
import build_after as B

OUT = os.environ.get('AFTER_OUT', os.path.join(ROOT, 'PIRABEER_2026_FINAL'))
ROOT_URL = 'file://localhost/' + os.path.basename(OUT.rstrip('/'))
SEQ = getattr(E, 'SEQ', 'PIRABEER_2026_AFTER_MOVIE_OFICIAL_V01')

# mídia: chave -> (caminho relativo à pasta PIRABEER_2026_FINAL, fps, w, h, duração s, tem áudio)
def probe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,width,height,r_frame_rate',
                        '-of', 'json', path], capture_output=True, text=True).stdout
    j = json.loads(r); dur = float(j['format']['duration']); w = h = None; fps = 30; aud = False
    for s in j['streams']:
        if s['codec_type'] == 'video' and w is None:
            w, h = s.get('width'), s.get('height'); a, b = s['r_frame_rate'].split('/'); fps = round(int(a) / int(b))
        if s['codec_type'] == 'audio':
            aud = True
    return dict(dur=dur, w=w, h=h, fps=fps, aud=aud)


MEDIA = {}
_fid = [0]


def media(rel, local, still=False, rot=False):
    if rel not in MEDIA:
        info = probe(local) if not still else dict(dur=E.TOTAL, w=W, h=H, fps=30, aud=False)
        if rot and info['w'] and info['w'] > info['h']:
            info['w'], info['h'] = info['h'], info['w']
        _fid[0] += 1
        MEDIA[rel] = dict(id=f'file-{_fid[0]}', rel=rel, local=local, still=still, written=False, **info)
    return MEDIA[rel]


def file_xml(m):
    if m['written']:
        return f'<file id="{m["id"]}"/>'
    m['written'] = True
    name = os.path.basename(m['rel'])
    url = ROOT_URL + '/' + '/'.join(p.replace(' ', '%20') for p in m['rel'].split('/'))
    tb = m['fps']; dur = int(round(m['dur'] * tb))
    v = (f'<video><samplecharacteristics><rate><timebase>{tb}</timebase><ntsc>FALSE</ntsc></rate>'
         f'<width>{m["w"]}</width><height>{m["h"]}</height><anamorphic>FALSE</anamorphic>'
         f'<pixelaspectratio>square</pixelaspectratio><fielddominance>none</fielddominance></samplecharacteristics></video>') if m['w'] else ''
    a = ('<audio><samplecharacteristics><depth>16</depth><samplerate>48000</samplerate></samplecharacteristics>'
         '<channelcount>2</channelcount></audio>') if m['aud'] else ''
    return (f'<file id="{m["id"]}"><name>{escape(name)}</name><pathurl>{escape(url)}</pathurl>'
            f'<rate><timebase>{tb}</timebase><ntsc>FALSE</ntsc></rate><duration>{dur}</duration>'
            f'<timecode><rate><timebase>{tb}</timebase><ntsc>FALSE</ntsc></rate><string>00:00:00:00</string><frame>0</frame>'
            f'<displayformat>NDF</displayformat></timecode><media>{v}{a}</media></file>')


_cid = [0]


def clip(m, start, end, src_in_s, speed=1.0, name=None, scale=None, zoom=None, center=None, kind='video',
         comment='', enabled=True, label=None):
    _cid[0] += 1
    n = end - start
    fin = int(round(src_in_s * FPS)); fout = fin + int(round(n * speed))
    filters = ''
    if kind == 'video':
        if abs(speed - 1) > 1e-3:
            filters += ('<filter><effect><name>Time Remap</name><effectid>timeremap</effectid><effectcategory>motion</effectcategory>'
                        '<effecttype>motion</effecttype><mediatype>video</mediatype>'
                        '<parameter authoringApp="PremierePro"><parameterid>variablespeed</parameterid><name>variablespeed</name><valuemin>0</valuemin><valuemax>1</valuemax><value>0</value></parameter>'
                        f'<parameter authoringApp="PremierePro"><parameterid>speed</parameterid><name>speed</name><valuemin>-100000</valuemin><valuemax>100000</valuemax><value>{speed * 100:.2f}</value></parameter>'
                        '<parameter authoringApp="PremierePro"><parameterid>reverse</parameterid><name>reverse</name><value>FALSE</value></parameter>'
                        '<parameter authoringApp="PremierePro"><parameterid>frameblending</parameterid><name>frameblending</name><value>FALSE</value></parameter>'
                        '</effect></filter>')
        sc = scale or 100.0
        z0, z1 = zoom or (1.0, 1.0)
        if scale is not None or zoom:
            if abs(z0 - z1) > 1e-3:
                sval = (f'<keyframe><when>0</when><value>{sc * z0:.2f}</value></keyframe>'
                        f'<keyframe><when>{n}</when><value>{sc * z1:.2f}</value></keyframe>')
            else:
                sval = f'<value>{sc * z0:.2f}</value>'
            cx, cy = center or (0.0, 0.0)
            filters += ('<filter><effect><name>Basic Motion</name><effectid>basic</effectid><effectcategory>motion</effectcategory>'
                        '<effecttype>motion</effecttype><mediatype>video</mediatype>'
                        f'<parameter authoringApp="PremierePro"><parameterid>scale</parameterid><name>Scale</name><valuemin>0</valuemin><valuemax>1000</valuemax>{sval}</parameter>'
                        f'<parameter authoringApp="PremierePro"><parameterid>center</parameterid><name>Center</name><value><horiz>{cx:.4f}</horiz><vert>{cy:.4f}</vert></value></parameter>'
                        '</effect></filter>')
    lab = f'<labels><label2>{label}</label2></labels>' if label else ''
    cm = f'<comments><mastercomment1>{escape(comment)}</mastercomment1></comments>' if comment else ''
    st = (f'<sourcetrack><mediatype>audio</mediatype><trackindex>1</trackindex></sourcetrack>' if kind == 'audio' else '')
    return (f'<clipitem id="clipitem-{_cid[0]}"><name>{escape(name or os.path.basename(m["rel"]))}</name>'
            f'<enabled>{"TRUE" if enabled else "FALSE"}</enabled><duration>{int(round(m["dur"] * FPS))}</duration>'
            f'<rate><timebase>{FPS}</timebase><ntsc>FALSE</ntsc></rate><start>{start}</start><end>{end}</end>'
            f'<in>{fin}</in><out>{fout}</out>{file_xml(m)}{st}{filters}{lab}{cm}</clipitem>')


def src_media(key):
    if key in ('D26', 'D28'):
        rel = f'04_VFX/fontes_marca_padronizada/{ORIG[key].replace(".MOV", "")}_MARCA-PADRAO.mp4'
        loc = os.path.join(OUT, rel)
        if not os.path.exists(loc):
            os.makedirs(os.path.dirname(loc), exist_ok=True)
            shutil.copy(os.path.join(WORK, 'norm', f'{key}_norm.mp4'), loc)
        return media(rel, loc)
    if key == 'HF':
        rel = '04_VFX/hopflyers/IMG_9971_HopFlyers_SDR.mp4'
        return media(rel, os.path.join(OUT, rel))
    rel = f'00_MIDIA_ORIGINAL/{ORIG[key]}'
    return media(rel, os.path.join(ROOT, 'brutos', ORIG[key]), rot=key in ('P', 'A', 'K', 'C2'))


def scale_for(key):
    return 50.0 if key in ('D29', 'P', 'A', 'K', 'C1', 'C2') else 100.0


def main():
    os.makedirs(os.path.join(OUT, '04_VFX', 'fontes_sem_marca_gravada'), exist_ok=True)
    segs = E.segments()
    tracks = {k: [] for k in ('V1', 'V2', 'V3', 'V4', 'V5', 'A1', 'A2', 'A3', 'A4')}
    dmap = []   # para underlay de entrevista sob inserts
    for t, key, a, b in E.DIALOG:
        dmap.append((t, t + (b - a), key, a))
    comp_dirs = {'pin': '04_VFX', 'roto18': '04_VFX', 'collage': '05_COMPOSICOES', 'split': '05_COMPOSICOES',
                 'freeze': '05_COMPOSICOES', 'endcard': '08_IDENTIDADE_VISUAL'}
    comp_names = {'pin': 'VFX_drone_marcador_rastreado', 'roto18': 'VFX_18_atras_da_pessoa_rotoscopia',
                  'collage': 'COMP_colagem_cervejarias_2x3', 'split': 'COMP_split_tres_atracoes',
                  'freeze': 'COMP_freeze_passachopp', 'endcard': 'ASSINATURA_final_logos'}
    for s in segs:
        f0, f1 = s['f0'], s['f1']
        if s['kind'] == 'shot':
            m = src_media(s['src'])
            sp = s['speed']
            spd = sp if isinstance(sp, (int, float)) else None
            if spd is None:   # rampa: XML leva a velocidade média; a curva está na versão renderizada (V3)
                import lib_after as L
                u = L.speed_curve(sp, s['n']); spd = u[-1] / (s['n'] / FPS)
            cx, cy = 0.0, 0.0
            if s.get('zc'):
                zz = s.get('zoom', (1, 1))[0]; cx, cy = 0.0, (0.5 - s['zc'][1]) * (zz - 1)
            fxn = ','.join(s.get('fx', []))
            com = (s.get('note', '') + (f' | efeitos na versão renderizada: {fxn}' if fxn else '')).strip(' |')
            tracks[s['track']].append(clip(m, f0, f1, s['in'], spd, name=f"{os.path.basename(m['rel'])} [{s['shot']}]",
                                           scale=scale_for(s['src']), zoom=s.get('zoom'), center=(cx, cy) if s.get('zc') else None,
                                           comment=com))
            if s['track'] == 'V2':   # entrevista continua no V1 por baixo do insert
                for (d0, d1, key, a) in dmap:
                    if d0 - 1e-3 <= s['t0'] < d1:
                        mm = src_media(key)
                        tracks['V1'].append(clip(mm, f0, f1, a + (s['t0'] - d0), 1.0, name=f"{os.path.basename(mm['rel'])} (sob insert)",
                                                 scale=50.0, comment='entrevista sob o insert do V2'))
                        break
        else:
            # composição renderizada no V3 + fonte principal no V1 (referência editável)
            rel = f"{comp_dirs[s['kind']]}/{comp_names[s['kind']]}.mp4"
            loc = os.path.join(OUT, rel)
            shutil.copy(B.seg_path(s), loc)
            m = media(rel, loc)
            tracks['V3'].append(clip(m, f0, f1, 0.0, 1.0, name=comp_names[s['kind']], comment=s.get('note', 'renderizado'), label='Mango'))
            if s['kind'] in ('pin', 'roto18', 'freeze'):
                mm = src_media(s['src'])
                n_src = s['n'] if s['kind'] != 'freeze' else 45
                tracks['V1'].append(clip(mm, f0, f0 + n_src, s['tin'], s['speed'], name=f"{os.path.basename(mm['rel'])} [{s['shot']}] (fonte da composição)",
                                         scale=scale_for(s['src'])))
            elif s['kind'] in ('collage', 'split'):
                items = s['tiles'] if s['kind'] == 'collage' else s['bands']
                src, tin, shot, spd = items[1] if s['kind'] == 'split' else items[0]
                tracks['V1'].append(clip(src_media(src), f0, f1, tin, spd, name=f"{os.path.basename(src_media(src)['rel'])} [{shot}] (fonte da composição)",
                                         scale=scale_for(src)))
    # V4 / V5 camadas com alfa
    layers = json.load(open(os.path.join(WORK, 'layers.json')))
    for L in layers:
        f0 = int(round(L['t0'] * FPS)); f1 = f0 + int(round(L['dur'] * FPS))
        if L['track'] == 'V5':
            rel = '08_IDENTIDADE_VISUAL/' + os.path.basename(L['file'])
            m = media(rel, L['file'], still=True)
            tracks['V5'].append(clip(m, f0, f1, 0.0, 1.0, name=f"Marca-d'água Secretaria de Turismo (opacidade efetiva {round(L.get('geo', {}).get('opacity', 0.8) * 100)}%)"))
        else:
            rel = '03_MOTION_GRAPHICS/' + os.path.basename(L['file'])
            m = media(rel, L['file'])
            tracks['V4'].append(clip(m, f0, f1, 0.0, 1.0, name=L['name'], comment=L.get('text', '')))
    # Áudio
    au = json.load(open(os.path.join(WORK, 'audio.json')))
    for k, bt in enumerate(au['bites']):
        rel = '06_SOUND_DESIGN/depoimentos_tratados/' + os.path.basename(bt['file'])
        m = media(rel, bt['file'])
        f0 = int(round(bt['t'] * FPS)); f1 = f0 + int(round((bt['b'] - bt['a']) * FPS))
        tracks['A1'].append(clip(m, f0, f1, 0.5, 1.0, kind='audio', name=f"Depoimento {bt['key']} {bt['a']:.2f}-{bt['b']:.2f}"))
    n_tot = int(round(E.TOTAL * FPS))
    for tr, fn in (('A2', 'A2_AMBIENTE_stem.wav'), ('A3', 'A3_TRILHA_com_ducking_stem.wav'), ('A4', 'A4_SFX_stem.wav')):
        rel = '06_SOUND_DESIGN/' + fn
        m = media(rel, os.path.join(OUT, rel))
        tracks[tr].append(clip(m, 0, n_tot, 0.0, 1.0, kind='audio', name=fn))

    def vtrack(items):
        return '<track>' + ''.join(sorted(items, key=lambda x: int(x.split('<start>')[1].split('<')[0]))) + \
               '<enabled>TRUE</enabled><locked>FALSE</locked></track>'

    def atrack(items):
        return '<track>' + ''.join(sorted(items, key=lambda x: int(x.split('<start>')[1].split('<')[0]))) + \
               '<enabled>TRUE</enabled><locked>FALSE</locked><outputchannelindex>1</outputchannelindex></track>'
    markers = ''.join(f'<marker><name>{escape(nm)}</name><comment></comment><in>{int(round(t * FPS))}</in><out>-1</out></marker>'
                      for t, nm in E.MARKERS)
    rate = f'<rate><timebase>{FPS}</timebase><ntsc>FALSE</ntsc></rate>'
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE xmeml>\n<xmeml version="4">'
           f'<sequence id="sequence-1"><uuid>6c1f6f7e-2026-4b1e-9a0f-pirabeer26</uuid><name>{SEQ}</name><duration>{n_tot}</duration>{rate}'
           f'<timecode>{rate}<string>00:00:00:00</string><frame>0</frame><displayformat>NDF</displayformat></timecode>'
           '<media><video><format><samplecharacteristics>' + rate +
           f'<width>{W}</width><height>{H}</height><anamorphic>FALSE</anamorphic><pixelaspectratio>square</pixelaspectratio>'
           '<fielddominance>none</fielddominance><colordepth>24</colordepth></samplecharacteristics></format>' +
           ''.join(vtrack(tracks[k]) for k in ('V1', 'V2', 'V3', 'V4', 'V5')) +
           '</video><audio><numOutputChannels>2</numOutputChannels><format><samplecharacteristics><depth>16</depth>'
           '<samplerate>48000</samplerate></samplecharacteristics></format>' +
           ''.join(atrack(tracks[k]) for k in ('A1', 'A2', 'A3', 'A4')) +
           f'</audio></media>{markers}</sequence></xmeml>\n')
    p = os.path.join(OUT, '01_XML', SEQ + '.xml')
    open(p, 'w', encoding='utf-8').write(xml)
    # relação para reconexão
    rows = sorted(MEDIA.values(), key=lambda m: m['rel'])
    with open(os.path.join(OUT, '01_XML', 'RELACAO_DE_ARQUIVOS_RECONEXAO.csv'), 'w', encoding='utf-8') as f:
        f.write('caminho_relativo_na_pasta_PIRABEER_2026_FINAL;origem;duracao_s;resolucao;fps\n')
        for m in rows:
            orig = 'ORIGINAL do Drive (copiar para 00_MIDIA_ORIGINAL)' if m['rel'].startswith('00_') else 'entregue nesta pasta'
            f.write(f"{m['rel']};{orig};{m['dur']:.2f};{m['w']}x{m['h']};{m['fps']}\n")
    print('xml ok', p, {k: len(v) for k, v in tracks.items()}, len(MEDIA), 'arquivos')


if __name__ == '__main__':
    main()
