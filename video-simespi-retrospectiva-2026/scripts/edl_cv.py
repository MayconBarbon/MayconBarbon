"""EDL vertical 9:16 (1080x1920) da VERSÃO CRONOLÓGICA, derivada de edl_c: mesmos tempos, falas e grafismos.
Cada composição em painéis vira planos sequenciais em tela cheia (reenquadramento individual, qualidade nativa)."""
import copy
import edl_c as E
SPEECH, GFX, MARK, END, WM, MUSIC_SECT, HITS, WHOOSH = E.SPEECH, E.GFX, E.MARK, E.END, E.WM, E.MUSIC_SECT, E.HITS, E.WHOOSH
SEGS = []
CAPS = {E.CP, E.CC, E.IA}
def frames(x): return round(x * 30) / 30
for sg in E.SEGS:
    ps = [p for p in sg["p"] if p]
    # quem fala (painel sincronizado) primeiro? mantém a ordem original
    if sg["lay"] in ("wide_l", "wide_r") and len(ps) == 2:
        # painel vertical (o estreito) costuma ser o de quem fala: ele vai na frente se for o sincronizado
        ps = ps
    if len(ps) > 1: ps = [p for p in ps if p.get("z", 1) < 1.5] or ps   # recorte extremo (legenda antiga queimada) sai da vertical
    n = len(ps); t = sg["t"]; acc = 0.0
    for k, p in enumerate(ps):
        d = frames(sg["d"] / n) if k < n - 1 else round(sg["d"] - acc, 3)
        q = copy.deepcopy(p); q["i"] = p["i"] + acc * p.get("spd", 1.0)
        lay = "full"
        if q["f"] == E.INST:   # institucional: plano nativo do institucional vertical 4K (mesmo plano), senão centro do horizontal
            for k_ in ("cx", "cy", "z"): q.pop(k_, None)
            q.pop("vrect", None) if "vt" not in q else None
            if "vt" in q:
                if "vspd" in q: q["spd"] = q.pop("vspd")
                q["f"] = E.INSTV; q["i"] = q.pop("vt") + acc * q.get("spd", 1.0)
                q["rect"] = q.pop("vrect", (0, 614, 2160, 2366))          # sem selo 35 (topo), sem legenda queimada e sem crédito (base, y > 0,775)
            else:
                q["rect"] = (0, 0, 1920, 880)             # horizontal: corta a legenda queimada (y > 0,82)
        elif q["f"] == E.DAMA:
            q.pop("cy", None); q["z"] = 1.0; q["cx"] = 0.47; q["rect"] = (0, 0, 1920, 900)   # sem a legenda do Dama
        elif q["f"] == E.MANIF:   # fachada do manifesto: recorte vertical centrado na placa SIMESPI, longe da intérprete e da legenda
            for k_ in ("cx", "cy"): q.pop(k_, None)
            q["z"] = 1.0; q["rect"] = (877, 140, 467, 830)
        elif "rect" in q: lay = "band"
        if "rect" in q: pass
        else:
            q.pop("cx", None); q["z"] = min(q.get("z", 1.0), 1.15)
            if "cy" in q and q.get("z", 1) <= 1.0: q.pop("cy")
            if q["f"] in CAPS: q["z"], q["cy"] = 1.25, 0.40   # fontes com legenda antiga queimada na base
        SEGS.append(dict(t=round(t + acc, 3), d=d, lay=lay, p=[q], stagger=0.0)); acc += d
