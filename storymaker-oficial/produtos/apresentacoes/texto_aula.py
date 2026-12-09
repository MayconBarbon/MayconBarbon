"""Separa o texto falado de uma aula (docs/mini-curso/roteiro-das-6-aulas.md) e devolve MD + HTML em JSON.
Uso: python3 texto_aula.py <numero: 1..6 | bonus>
Aplica os nomes genéricos (produtos/nomes_genericos.py): nenhum material cita o evento pelo nome.
"""
import json, os, re, sys
import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True  # não deixa cache .pyc no repositório
sys.path.insert(0, os.path.join(HERE, ".."))
from nomes_genericos import PARES, PROIBIDOS  # noqa: E402

DOC = os.path.join(HERE, "..", "..", "docs", "mini-curso", "roteiro-das-6-aulas.md")


def secoes(texto):
    partes = re.split(r"(?m)^(?=## )", texto)
    return [p.rstrip().rstrip("-").rstrip() for p in partes if p.startswith("## ")]


def texto_da_aula(qual):
    s = secoes(open(DOC, encoding="utf-8").read())
    alvo = "## AULA BÔNUS" if qual == "bonus" else f"## AULA {qual} "
    corpo = next(p for p in s if p.startswith(alvo))
    if qual == "6":  # o modelo de proposta é o material do exercício da aula 6
        corpo += "\n\n" + next(p for p in s if p.startswith("## Anexo"))
    corpo = corpo.replace(" (CIDE 2026)", "")
    for a, b in PARES:
        corpo = re.sub(a, b, corpo)
    restos = sorted(set(re.findall(f"(?:{PROIBIDOS})(?![a-zà-ú])", corpo)))
    if restos:
        raise SystemExit(f"nomes reais no texto da aula {qual}: {restos}")
    titulo = corpo.splitlines()[0][3:].strip()
    corpo = "\n".join(corpo.splitlines()[1:]).strip()
    md = (f"# Texto da aula para gravação — {titulo}\n\n"
          "O texto em parágrafos é para falar (teleprompter ou guia). Os quadros **TELA** indicam o que aparece na edição. "
          "Os blocos marcados com \"(extra)\" podem ser cortados se a aula ficar longa.\n\n"
          f"{corpo}\n\n---\n\nMétodo desenvolvido pela DocMe Comunicação.\n")
    corpo_html = markdown.markdown(md, extensions=["tables", "sane_lists"])
    corpo_html = re.sub(r"\[TELA:([^\]]*)\]", r'<span class="tela">TELA:\1</span>', corpo_html)
    html = f"""<!doctype html><html lang="pt-BR"><meta charset="utf-8"><style>
    body{{font-family:"Public Sans",sans-serif;color:#2b2a30;font-size:12pt;line-height:1.6}}
    h1{{font-family:Poppins,sans-serif;font-size:19pt;line-height:1.25;margin:0 0 10pt}}
    h2{{font-family:Poppins,sans-serif;font-size:15pt;margin:18pt 0 6pt}}
    h3{{font-family:Poppins,sans-serif;font-size:13pt;color:#c2410c;margin:18pt 0 6pt;break-after:avoid}}
    p{{margin:0 0 8pt}} strong{{color:#2b2a30}}
    .tela{{display:block;background:#fdf1ea;border-left:3pt solid #e7570c;padding:5pt 9pt;font-size:10pt;color:#6e3a1c;border-radius:3pt}}
    table{{border-collapse:collapse;font-size:10.5pt;margin:6pt 0 10pt}} td,th{{border:1px solid #e7e5e1;padding:4pt 6pt;text-align:left}}
    hr{{border:0;border-top:1px solid #e7e5e1;margin:16pt 0}} blockquote{{margin:6pt 0;padding:4pt 10pt;background:#f6f5f3;border-radius:3pt}}
    </style>{corpo_html}</html>"""
    return {"titulo": titulo, "md": md, "html": html, "tp": teleprompter(titulo, corpo)}


def teleprompter(titulo, corpo):
    """Só a fala, para o teleprompter: sem TELA, palavras-chave, tabelas nem anexos. Cada bloco vira um marcador curto."""
    corpo = corpo.split("\n## Anexo")[0]
    out = [titulo.replace("AULA", "Aula", 1), ""]
    for linha in corpo.splitlines():
        l = linha.strip()
        if not l or l.startswith(("[TELA", "|", ">", "---")) or re.match(r"\*\*(Palavras-chave|Duração|Material|Na tela)", l):
            continue
        if l.startswith("#"):
            nome = re.sub(r"\s*\([^)]*\d:\d\d[^)]*\)\s*$", "", l.lstrip("#").strip())
            nome = re.sub(r"\s*\(~?\d:\d\d\)\s*$", "", nome)
            out += ["", f"[ {nome.upper()} ]", ""]
            continue
        l = re.sub(r"^[-*]\s+|^\d+\.\s+", "", l)
        l = re.sub(r"\[TELA:[^\]]*\]", "", l).replace("**", "").replace("*", "").strip()
        if l:
            out += [l, ""]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip() + "\n"


if __name__ == "__main__":
    print(json.dumps(texto_da_aula(sys.argv[1]), ensure_ascii=False))
