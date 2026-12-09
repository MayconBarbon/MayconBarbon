"""Planilha "Meu valor-hora de storymaker" — material da aula bônus de financeiro.
Ensina a pensar o preço a partir da vida que a pessoa quer ter. Não traz nenhum valor de hora pronto.
Uso: python3 produtos/planilha_valor_hora.py produtos/pdf/planilha-meu-valor-hora.xlsx
"""
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

OUT = sys.argv[1]
LARANJA, CINZA = "E7570C", "5D5C63"
IN = PatternFill("solid", fgColor="FFF4EC")
CALC = PatternFill("solid", fgColor="F1F1F3")
DEST = PatternFill("solid", fgColor="FFE3D1")
HEAD = PatternFill("solid", fgColor=LARANJA)
HF = Font(bold=True, color="FFFFFF")
TF = Font(bold=True, size=16, color=LARANJA)
SF = Font(italic=True, color=CINZA)
BF = Font(bold=True, color="2B2A30")
thin = Side(style="thin", color="D9D9DE")
BD = Border(left=thin, right=thin, top=thin, bottom=thin)
BRL = 'R$ #,##0.00'
H = '0.0" h"'

wb = Workbook()

def titulo(ws, t, sub):
    ws["A1"] = t; ws["A1"].font = TF
    ws["A2"] = sub; ws["A2"].font = SF
    ws["A2"].alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[2].height = 46
    ws.merge_cells("A2:E2")

def cab(ws, row, cols):
    for i, c in enumerate(cols, 1):
        x = ws.cell(row=row, column=i, value=c)
        x.fill, x.font, x.border = HEAD, HF, BD
        x.alignment = Alignment(wrap_text=True, vertical="center")

def cel(ws, ref, valor=None, kind="in", fmt=None, bold=False):
    x = ws[ref]
    if valor is not None: x.value = valor
    x.fill = {"in": IN, "calc": CALC, "dest": DEST}[kind]; x.border = BD
    if fmt: x.number_format = fmt
    if bold: x.font = BF
    return x

def larg(ws, *w):
    for i, v in enumerate(w):
        ws.column_dimensions["ABCDEFGH"[i]].width = v

# ---------------- Leia primeiro ----------------
ws = wb.active; ws.title = "Leia primeiro"
ws["A1"] = "Meu valor-hora de storymaker"; ws["A1"].font = TF
ws["A2"] = "Storymaker Oficial · Método desenvolvido pela DocMe Comunicação."; ws["A2"].font = SF
ws["A3"] = "Ferramenta de cálculo pessoal, inclusa no curso. Para orçar pacotes e equipe, a versão avançada é a Planilha de custos e horas (Kit Operacional de Campo)."; ws["A3"].font = Font(bold=True, color=LARANJA); ws["A3"].alignment = Alignment(wrap_text=True, vertical="top"); ws.row_dimensions[3].height = 32
linhas = [
    "PARA QUE SERVE",
    "Esta planilha não diz quanto você deve cobrar e não julga nenhum valor. Ela ajuda você a descobrir de onde vem o seu preço: a vida que quer ter, as horas que quer trabalhar e o que precisa investir. Depois, você cobra o quanto quiser.",
    "O Brasil é grande: o custo de vida muda de uma cidade para outra, e em muitos lugares o storymaker ainda é novidade. Um valor simbólico para abrir mercado ou R$ 300 por hora podem estar certos, cada um no seu contexto. Por isso a conta é sua, com os seus números.",
    "",
    "COMO USAR (siga as abas na ordem)",
    "1. Vida ideal: quanto você precisa (ou quer) por mês para viver do jeito que deseja.",
    "2. Equipamento: o que você já tem, o que precisa comprar e em quantas parcelas.",
    "3. Custos do trabalho: o que você paga todo mês para trabalhar (plano de celular, aplicativos, imposto...).",
    "4. Meu valor-hora: quantas horas quer trabalhar por mês e quanto precisa receber por hora.",
    "5. Orçamento do evento: as horas reais de um evento (inclusive as que o cliente não vê) e o preço mínimo.",
    "6. Equipamento quitado: quando o investimento se paga e quanto sobra depois.",
    "",
    "CORES",
    "Laranja-claro: você preenche.   Cinza: a planilha calcula (não digite).   Laranja: resultado principal.",
    "",
    "LEMBRE",
    "• Hora vendida não é hora trabalhada: um evento de 3 horas pode exigir 8 ou 9 horas de trabalho no total.",
    "• Se você já tem salário fixo, a aba 4 mostra dois valores: o que fecha a sua conta hoje e o valor de quem viveria só do storymaker. Saber os dois ajuda a decidir onde quer chegar.",
    "• Imposto, taxas e preços de equipamento mudam: confira os valores atuais da sua cidade e do seu enquadramento (por exemplo, MEI) antes de preencher.",
    "• Os resultados são uma referência para pensar, não uma tabela de mercado nem uma promessa de renda.",
]
for i, t in enumerate(linhas, 4):
    c = ws.cell(row=i, column=1, value=t)
    c.alignment = Alignment(wrap_text=True, vertical="top")
    if t.isupper() and t: c.font = Font(bold=True, color=LARANJA)
larg(ws, 110)

# ---------------- 1. Vida ideal ----------------
v = wb.create_sheet("1. Vida ideal")
titulo(v, "1. Minha vida ideal", "Quanto você precisa por mês para viver do jeito que deseja? Some o que gasta hoje e o que quer conquistar (reserva, viagem, curso). Pode ser R$ 1.500 ou R$ 10.000: o número é seu.")
cab(v, 4, ["Item do mês", "Valor (R$)", "Observação"])
itens = ["Moradia (aluguel, condomínio, prestação)", "Alimentação", "Contas da casa (luz, água, gás, internet)", "Transporte do dia a dia",
         "Saúde (plano, remédios)", "Educação e cursos", "Lazer", "Reserva de emergência / poupança", "Metas (viagem, troca de carro...)", "Outros"]
for i, t in enumerate(itens, 5):
    v.cell(row=i, column=1, value=t).border = BD
    cel(v, f"B{i}", kind="in", fmt=BRL)
    cel(v, f"C{i}", kind="in")
f = 5 + len(itens)
v[f"A{f}"] = "TOTAL da vida ideal por mês"; v[f"A{f}"].font = BF
cel(v, f"B{f}", f"=SUM(B5:B{f-1})", "dest", BRL, True)
v[f"A{f+2}"] = "Renda que você já tem (salário fixo, outro trabalho). Se não tem, deixe 0."; v[f"A{f+2}"].alignment = Alignment(wrap_text=True)
cel(v, f"B{f+2}", 0, "in", BRL)
v[f"A{f+3}"] = "Quanto o storymaker precisa trazer por mês para fechar a conta"; v[f"A{f+3}"].font = BF
cel(v, f"B{f+3}", f"=MAX(0,B{f}-B{f+2})", "dest", BRL, True)
VIDA, RENDA, META = f"'1. Vida ideal'!B{f}", f"'1. Vida ideal'!B{f+2}", f"'1. Vida ideal'!B{f+3}"
larg(v, 52, 18, 40)

# ---------------- 2. Equipamento ----------------
e = wb.create_sheet("2. Equipamento")
titulo(e, "2. Equipamento", "Liste o que precisa para trabalhar. Se já tem, marque \"sim\": não entra parcela, mas entra a reserva para trocar quando ficar velho. Se vai comprar, informe o preço e em quantas vezes.")
cab(e, 4, ["Item", "Já tenho? (sim/não)", "Preço (R$)", "Parcelas (nº)", "Parcela por mês", "Vida útil (meses)", "Reserva para trocar / mês", "Meses até quitar"])
eq = ["Celular", "Estabilizador (gimbal)", "Microfone de lapela", "Iluminação portátil", "Power bank", "Cartão de memória / armazenamento", "Tripé ou suporte", "Outros"]
dv = DataValidation(type="list", formula1='"sim,não"', allow_blank=True); e.add_data_validation(dv)
for i, t in enumerate(eq, 5):
    e.cell(row=i, column=1, value=t).border = BD
    cel(e, f"B{i}", "não", "in"); dv.add(f"B{i}")
    cel(e, f"C{i}", kind="in", fmt=BRL)
    cel(e, f"D{i}", 1, "in", "0")
    cel(e, f"E{i}", f'=IF(OR(B{i}="sim",C{i}=""),0,C{i}/MAX(1,D{i}))', "calc", BRL)
    cel(e, f"F{i}", 24, "in", "0")
    cel(e, f"G{i}", f'=IF(C{i}="",0,C{i}/MAX(1,F{i}))', "calc", BRL)
    cel(e, f"H{i}", f'=IF(AND(B{i}="não",C{i}<>""),D{i},0)', "calc", "0")
g = 5 + len(eq)
e[f"A{g}"] = "TOTAIS"; e[f"A{g}"].font = BF
cel(e, f"C{g}", f'=SUMIF(B5:B{g-1},"não",C5:C{g-1})', "dest", BRL, True)
cel(e, f"E{g}", f"=SUM(E5:E{g-1})", "dest", BRL, True)
cel(e, f"G{g}", f"=SUM(G5:G{g-1})", "dest", BRL, True)
e[f"A{g+1}"] = "Investimento a comprar · parcelas por mês enquanto não quita · reserva mensal para trocar o equipamento no futuro"; e[f"A{g+1}"].font = SF
e[f"A{g+3}"] = "Maior número de parcelas (meses até quitar tudo)"
cel(e, f"C{g+3}", f'=MAX(H5:H{g-1})', "calc", "0")
INVEST, PARC, RESERVA, MESES = f"'2. Equipamento'!C{g}", f"'2. Equipamento'!E{g}", f"'2. Equipamento'!G{g}", f"'2. Equipamento'!C{g+3}"
larg(e, 34, 14, 15, 12, 16, 14, 20)
e.column_dimensions['H'].width = 14

# ---------------- 3. Custos do trabalho ----------------
c = wb.create_sheet("3. Custos do trabalho")
titulo(c, "3. Custos do trabalho (por mês)", "O que você paga todo mês para poder trabalhar, com ou sem evento. Imposto e taxas variam: confira o valor atual do seu enquadramento (por exemplo, MEI).")
cab(c, 4, ["Custo mensal", "Valor (R$)", "Observação"])
cs = ["Plano de celular e internet (parte do trabalho)", "Aplicativos de edição (assinatura)", "Armazenamento em nuvem", "Imposto / MEI", "Contador (se tiver)",
      "Divulgação (impulsionar posts, site)", "Manutenção e acessórios", "Outros"]
for i, t in enumerate(cs, 5):
    c.cell(row=i, column=1, value=t).border = BD
    cel(c, f"B{i}", kind="in", fmt=BRL); cel(c, f"C{i}", kind="in")
h = 5 + len(cs)
c[f"A{h}"] = "TOTAL de custos do trabalho por mês"; c[f"A{h}"].font = BF
cel(c, f"B{h}", f"=SUM(B5:B{h-1})", "dest", BRL, True)
CUSTOS = f"'3. Custos do trabalho'!B{h}"
larg(c, 50, 18, 40)

# ---------------- 4. Meu valor-hora ----------------
m = wb.create_sheet("4. Meu valor-hora")
titulo(m, "4. Meu valor-hora", "Quantas horas por mês você quer trabalhar no storymaker? Conte TODAS as horas: reunião, pesquisa, deslocamento, evento, edição e entrega. A planilha divide o que você precisa pelas horas que você quer trabalhar.")
cab(m, 4, ["Pergunta", "Resposta", "Como pensar"])
rows = [
    ("Horas que quero trabalhar por mês (total)", None, "in", H, "Ex.: 1 evento por semana com ~9 h de trabalho cada = ~36 h por mês."),
    ("Eventos que espero fazer por mês", None, "in", "0", "Seja realista para a sua cidade e a sua agenda."),
    ("Quanto o storymaker precisa trazer (aba 1)", f"={META}", "calc", BRL, "Vida ideal menos a renda que você já tem."),
    ("Parcelas do equipamento por mês (aba 2)", f"={PARC}", "calc", BRL, "Entra até você quitar."),
    ("Reserva para trocar o equipamento (aba 2)", f"={RESERVA}", "calc", BRL, "O celular envelhece: guarde para o próximo."),
    ("Custos do trabalho por mês (aba 3)", f"={CUSTOS}", "calc", BRL, ""),
    ("Total que precisa entrar por mês", "=SUM(B7:B10)", "dest", BRL, "É isso que as suas horas precisam pagar."),
    ("MEU VALOR-HORA MÍNIMO (hoje)", '=IFERROR(B11/B5,"preencha as horas")', "dest", BRL, "É o valor que fecha a sua conta. Cobrar abaixo dele pode ser uma escolha (portfólio, abrir mercado), desde que você saiba."),
    ("Valor-hora de quem vive só do storymaker", f'=IFERROR(({VIDA}+B8+B9+B10)/B5,"preencha as horas")', "dest", BRL, "Referência de quem viveria só do storymaker. Útil para saber onde você quer chegar."),
    ("Quanto cada evento precisa render, em média", '=IFERROR(B11/B6,"preencha os eventos")', "calc", BRL, "Total do mês dividido pelos eventos."),
]
for i, (t, val, k, fmt, dica) in enumerate(rows, 5):
    m.cell(row=i, column=1, value=t).border = BD
    if k in ("dest",): m.cell(row=i, column=1).font = BF
    cel(m, f"B{i}", val, k, fmt, k == "dest")
    m.cell(row=i, column=3, value=dica).alignment = Alignment(wrap_text=True, vertical="top")
m["A17"] = "Simulação: o mesmo total do mês, com mais ou menos horas"; m["A17"].font = Font(bold=True, color=LARANJA)
cab(m, 18, ["Horas trabalhadas no mês", "Valor-hora necessário", "Leitura"])
for i, hh in enumerate([10, 20, 30, 40, 60, 80, 120], 19):
    cel(m, f"A{i}", hh, "in", H)
    cel(m, f"B{i}", f'=IFERROR($B$11/A{i},0)', "calc", BRL)
    m.cell(row=i, column=3, value="Menos horas = valor-hora maior. Mais horas = valor-hora menor, mas mais eventos e mais cansaço.").alignment = Alignment(wrap_text=True)
HORA = "'4. Meu valor-hora'!B12"
larg(m, 46, 20, 70)

# ---------------- 5. Orçamento do evento ----------------
o = wb.create_sheet("5. Orçamento do evento")
titulo(o, "5. Orçamento do evento", "Hora vendida não é hora trabalhada. Coloque as horas de cada etapa, inclusive as que o cliente não vê, e os custos diretos daquele evento.")
o["A3"] = "Evento / cliente"; cel(o, "B3", kind="in")
cab(o, 5, ["Etapa (suas horas)", "Horas", "Observação"])
et = ["Reunião de briefing", "Pesquisa das redes do cliente e referências", "Seleção de trilhas e efeitos", "Deslocamento (ida e volta)", "Horas no evento",
      "Edição (stories, Reels final)", "Organização e envio dos arquivos", "Revisões"]
for i, t in enumerate(et, 6):
    o.cell(row=i, column=1, value=t).border = BD
    cel(o, f"B{i}", kind="in", fmt=H); cel(o, f"C{i}", kind="in")
k = 6 + len(et)
o[f"A{k}"] = "TOTAL de horas do evento"; o[f"A{k}"].font = BF
cel(o, f"B{k}", f"=SUM(B6:B{k-1})", "dest", H, True)
cab(o, k + 2, ["Custo direto deste evento", "Valor (R$)", "Observação"])
cd = ["Transporte / combustível / aplicativo", "Estacionamento / pedágio", "Alimentação", "Equipe extra (assistente)", "Outros"]
for i, t in enumerate(cd, k + 3):
    o.cell(row=i, column=1, value=t).border = BD
    cel(o, f"B{i}", kind="in", fmt=BRL); cel(o, f"C{i}", kind="in")
n = k + 3 + len(cd)
o[f"A{n}"] = "TOTAL de custos diretos"; o[f"A{n}"].font = BF
cel(o, f"B{n}", f"=SUM(B{k+3}:B{n-1})", "calc", BRL, True)
o[f"A{n+2}"] = "Meu valor-hora mínimo (aba 4)"; cel(o, f"B{n+2}", f'=IFERROR({HORA}*1,0)', "calc", BRL)
o[f"A{n+3}"] = "PREÇO MÍNIMO DESTE EVENTO"; o[f"A{n+3}"].font = BF
cel(o, f"B{n+3}", f"=B{k}*B{n+2}+B{n}", "dest", BRL, True)
o[f"C{n+3}"] = "Horas totais × valor-hora + custos diretos. Daqui para cima entram margem, urgência e o valor da sua experiência."
o[f"C{n+3}"].alignment = Alignment(wrap_text=True)
o[f"A{n+5}"] = "Se o cliente ofereceu um valor, coloque aqui"; cel(o, f"B{n+5}", kind="in", fmt=BRL)
o[f"A{n+6}"] = "Quanto você ganharia por hora de verdade com essa oferta"; cel(o, f"B{n+6}", f'=IF(OR(B{n+5}="",B{k}=0),"",(B{n+5}-B{n})/B{k})', "calc", BRL)
o[f"A{n+7}"] = "Leitura"
cel(o, f"B{n+7}", f'=IF(B{n+6}="","",IF(B{n+6}>=B{n+2},"Cobre o seu valor-hora","Abaixo do seu valor-hora: aceitar é uma escolha sua, saiba a diferença"))', "calc")
o.merge_cells(f"B{n+7}:C{n+7}")
PRECO = f"'5. Orçamento do evento'!B{n+3}"
CUSTEV = f"'5. Orçamento do evento'!B{n}"
larg(o, 50, 18, 60)

# ---------------- 6. Equipamento quitado ----------------
q = wb.create_sheet("6. Equipamento quitado")
titulo(q, "6. Quando o equipamento se paga", "As parcelas do equipamento já estão dentro do seu valor-hora. Quando elas acabam, o seu custo do mês cai e sobra mais.")
cab(q, 4, ["Pergunta", "Resposta", "Como pensar"])
qr = [
    ("Investimento total em equipamento a comprar", f"={INVEST}", BRL, ""),
    ("Meses até quitar (maior número de parcelas)", f"={MESES}", "0", "Depois disso, a parcela sai da conta."),
    ("Total que precisa entrar por mês hoje (aba 4)", "='4. Meu valor-hora'!B11", BRL, ""),
    ("Total por mês depois de quitar", f"=MAX(0,B7-{PARC})", BRL, "Mesmo trabalho, custo menor."),
    ("Quanto sobra a mais por mês depois de quitar", "=B7-B8", BRL, "Mantendo o mesmo valor-hora."),
    ("Eventos (no preço mínimo da aba 5) para pagar o investimento", f'=IFERROR(ROUNDUP(B5/({PRECO}-{CUSTEV}),0),"preencha a aba 5")', "0", "Conta simples, para você enxergar o tamanho do investimento."),
]
for i, (t, val, fmt, dica) in enumerate(qr, 5):
    q.cell(row=i, column=1, value=t).border = BD
    cel(q, f"B{i}", val, "calc", fmt)
    q.cell(row=i, column=3, value=dica).alignment = Alignment(wrap_text=True)
larg(q, 58, 18, 50)

for s in wb.worksheets:
    s.sheet_view.showGridLines = False
wb.save(OUT)
print("ok", OUT)
