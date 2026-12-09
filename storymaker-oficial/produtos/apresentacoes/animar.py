#!/usr/bin/env python3
"""Pós-processamento das apresentações do curso.

- Transição suave (fade) em todos os slides.
- Revelação progressiva: elementos cujo nome começa com rvNN_ entram com fade,
  um grupo NN por clique. Slides que já têm <p:timing> (vídeo embutido) ficam
  só com a transição, para não mexer no controle do vídeo.

Uso: python3 animar.py entrada.pptx [saida.pptx]   (sem saída: grava por cima)
"""
import re
import shutil
import sys
import tempfile
import zipfile

TRANS = '<p:transition spd="med"><p:fade/></p:transition>'


def effect(ids, spid, first):
    a, b, c = next(ids), next(ids), next(ids)
    node = "clickEffect" if first else "withEffect"
    return (
        f'<p:par><p:cTn id="{a}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" grpId="0" nodeType="{node}">'
        '<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
        f'<p:set><p:cBhvr><p:cTn id="{b}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
        f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>'
        '<p:to><p:strVal val="visible"/></p:to></p:set>'
        f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{c}" dur="450"/>'
        f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:animEffect>'
        '</p:childTnLst></p:cTn></p:par>'
    )


def timing(groups, sp_ids):
    counter = iter(range(3, 100000))
    body = []
    for _, spids in sorted(groups.items()):
        outer, inner = next(counter), next(counter)
        effs = "".join(effect(counter, s, i == 0) for i, s in enumerate(spids))
        body.append(
            f'<p:par><p:cTn id="{outer}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>'
            f'<p:par><p:cTn id="{inner}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
            f'{effs}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
        )
    bld = "".join(f'<p:bldP spid="{s}" grpId="0" animBg="1"/>' for s in sp_ids)
    return (
        '<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
        '<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
        + "".join(body)
        + '</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
        '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>'
        '</p:childTnLst></p:cTn></p:par></p:tnLst>'
        + (f"<p:bldLst>{bld}</p:bldLst>" if bld else "")
        + "</p:timing>"
    )


def process(xml):
    # pptxgenjs grava um <a:pPr> no meio do parágrafo quando um item com marcador mistura
    # negrito e texto normal; esse pPr extra apaga o marcador. Remove só os que vêm depois de um run.
    xml = re.sub(r'(</a:r>)<a:pPr\b[^>]*?(?:/>|>.*?</a:pPr>)', r'\1', xml)
    if "<p:transition" not in xml:
        xml = xml.replace("</p:clrMapOvr>", "</p:clrMapOvr>" + TRANS, 1)
    if "<p:timing" in xml:
        return xml, 0
    groups, sp_ids = {}, []
    # cada forma: <p:sp>…<p:cNvPr id="N" name="rvGG_k"…  ou <p:pic>…
    for m in re.finditer(r'<p:(sp|pic)>\s*<p:nv(?:Sp|Pic)Pr>\s*<p:cNvPr id="(\d+)" name="rv(\d+)_\d+"', xml):
        kind, spid, g = m.group(1), m.group(2), int(m.group(3))
        groups.setdefault(g, []).append(spid)
        if kind == "sp":
            sp_ids.append(spid)
    if not groups:
        return xml, 0
    t = timing(groups, sp_ids)
    xml = xml.replace(TRANS, TRANS + t, 1)
    return xml, len(groups)


def main(src, dst=None):
    dst = dst or src
    tmp = tempfile.mktemp(suffix=".pptx")
    total = 0
    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if item.filename.endswith("/"):
                continue  # pastas vazias no ZIP atrapalham abrir pelo OneDrive/Drive
            data = zin.read(item.filename)
            if re.match(r"ppt/slides/slide\d+\.xml$", item.filename):
                xml, n = process(data.decode("utf-8"))
                total += n
                data = xml.encode("utf-8")
            elif re.match(r"ppt/theme/theme\d+\.xml$", item.filename):  # links em laranja, não no azul padrão
                xml = data.decode("utf-8")
                xml = re.sub(r"(<a:hlink>\s*<a:srgbClr val=\")[0-9A-Fa-f]{6}", r"\g<1>E7570C", xml)
                xml = re.sub(r"(<a:folHlink>\s*<a:srgbClr val=\")[0-9A-Fa-f]{6}", r"\g<1>F0915C", xml)
                data = xml.encode("utf-8")
            zout.writestr(item, data)
    shutil.move(tmp, dst)
    print(f"animar: {dst} · {total} grupos de revelação")


if __name__ == "__main__":
    main(*sys.argv[1:])
