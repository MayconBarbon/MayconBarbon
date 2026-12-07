#!/usr/bin/env python3
"""Gera a matriz de integração do curso (XLSX) a partir de matriz.json (saída do empacotar.js).
Uso: python3 matriz.py matriz.json "<pasta de saída>/Matriz de integração do curso.xlsx"
"""
import json
import sys

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

COLS = [
    ("Nº da aula", "rotulo", 12), ("Título", "titulo", 30), ("Objetivo pedagógico", "objetivo", 42),
    ("Conteúdo abordado", "conteudo", 60), ("Vídeo real utilizado", "video", 38), ("Minutagem", "minutagem", 28),
    ("E-book relacionado", "ebook", 24), ("Página ou capítulo do e-book", "ebookOnde", 36),
    ("PDF complementar", "pdf", 34), ("Checklist relacionado", "checklist", 34), ("Artigo relacionado", "artigo", 44),
    ("Exercício prático", "exercicio", 40), ("Quantidade de slides", "slides", 11), ("Duração estimada", "duracao", 13),
    ("Status de produção", "status", 30), ("Apresentação em PDF", "pdfAula", 34), ("Pendências", "pendencias", 30),
]
GRAFITE, LARANJA_ESC, CREME, LINHA = "2B2A30", "C2410C", "FDF1EA", "E7E5E1"


def main(src, out):
    rows = json.load(open(src, encoding="utf-8"))
    rows.sort(key=lambda r: (r["tipo"] == "bonus", r["numero"]))
    wb = Workbook()
    ws = wb.active
    ws.title = "Matriz"
    ws.append(["Matriz de integração · Curso Storymaker Oficial"])
    ws.append(["Método desenvolvido pela DocMe Comunicação · gerada a partir dos arquivos das aulas (produtos/apresentacoes)"])
    ws.append([])
    ws.append([c[0] for c in COLS])
    for r in rows:
        r = dict(r)
        r["status"] = "Apresentação, PDF e roteiro prontos · gravação pendente" + (" · ver pendências" if r.get("pendencias") else "")
        ws.append([r.get(k, "") for _, k, _ in COLS])
    ws["A1"].font = Font(name="Sora", bold=True, size=16, color=GRAFITE)
    ws["A2"].font = Font(name="Inter", size=10, color="6E6D73")
    thin = Side(style="thin", color=LINHA)
    for j, (_, _, w) in enumerate(COLS, 1):
        ws.column_dimensions[get_column_letter(j)].width = w
        h = ws.cell(row=4, column=j)
        h.font = Font(name="Inter", bold=True, color="FFFFFF")
        h.fill = PatternFill("solid", fgColor=LARANJA_ESC)
        h.alignment = Alignment(wrap_text=True, vertical="center")
    for i in range(5, ws.max_row + 1):
        for j in range(1, len(COLS) + 1):
            c = ws.cell(row=i, column=j)
            c.font = Font(name="Inter", size=10, color=GRAFITE, bold=(j == 1))
            c.alignment = Alignment(wrap_text=True, vertical="top")
            c.border = Border(bottom=thin)
            if i % 2 == 0:
                c.fill = PatternFill("solid", fgColor="F4F3F1")
    ws.row_dimensions[4].height = 32
    ws.freeze_panes = "C5"
    ws.auto_filter.ref = f"A4:{get_column_letter(len(COLS))}{ws.max_row}"
    tot = ws.max_row + 2
    ws.cell(row=tot, column=1, value="Total").font = Font(name="Inter", bold=True, color=GRAFITE)
    ws.cell(row=tot, column=13, value=f"=SUM(M5:M{ws.max_row})").font = Font(name="Inter", bold=True, color=GRAFITE)
    wb.save(out)
    print("matriz:", out, len(rows), "linhas")


if __name__ == "__main__":
    main(*sys.argv[1:])
