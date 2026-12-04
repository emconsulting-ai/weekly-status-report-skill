#!/usr/bin/env python3
"""Gera um status report semanal em .pptx no formato de 3 colunas:
Realizado | Previsto próxima semana | Bloqueios e pontos de atenção.

Uso:
  python3 status_report.py --dados status.json --saida Status_Report.pptx

status.json:
{
  "projeto": "Projeto Exemplo", "cliente": "Cliente Exemplo", "semana": "01/12 a 05/12/2026",
  "empresa": "Sua Empresa", "cor_destaque": "1F9D55",
  "frentes": [
    {"nome": "RH / DP",
     "realizado": ["..."], "previsto": ["..."], "bloqueios": ["..."],
     "status": "verde"}          # verde | amarelo | vermelho
  ]
}
Uma frente por slide, mais uma capa com o semáforo de todas as frentes.
"""
import argparse, json
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN

PRETO = RGBColor(0x11, 0x11, 0x11)
CINZA = RGBColor(0x5B, 0x5B, 0x5B)
CLARO = RGBColor(0xF2, 0xF2, 0xF0)
BRANCO = RGBColor(0xFF, 0xFF, 0xFF)
SEMAFORO = {"verde": RGBColor(0x1F, 0x9D, 0x55), "amarelo": RGBColor(0xF5, 0xA6, 0x23),
            "vermelho": RGBColor(0xD6, 0x45, 0x45)}


def hexcolor(h):
    return RGBColor.from_string(h.strip("#"))


def texto(slide, x, y, w, h, txt, size=14, bold=False, color=PRETO):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = txt
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    return tf


def barra_topo(slide, prs, d, titulo, destaque):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.9))
    bar.fill.solid(); bar.fill.fore_color.rgb = PRETO; bar.line.fill.background()
    texto(slide, Inches(0.4), Inches(0.18), Inches(9), Inches(0.6), titulo, 24, True, BRANCO)
    texto(slide, Inches(9.2), Inches(0.28), Inches(3.8), Inches(0.5),
          f'{d.get("empresa", "")} · Semana {d.get("semana", "")}', 12, False, destaque)


def coluna(slide, x, w, titulo, itens, destaque):
    top = Inches(1.3)
    head = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, top, w, Inches(0.5))
    head.fill.solid(); head.fill.fore_color.rgb = destaque; head.line.fill.background()
    head.text_frame.text = titulo
    p = head.text_frame.paragraphs[0]
    p.runs[0].font.size = Pt(14); p.runs[0].font.bold = True; p.runs[0].font.color.rgb = BRANCO
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, top + Inches(0.5), w, Inches(5.2))
    box.fill.solid(); box.fill.fore_color.rgb = CLARO; box.line.fill.background()
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = tf.margin_right = Inches(0.2)
    tf.margin_top = Inches(0.2)
    itens = itens or ["Nada a reportar"]
    for i, it in enumerate(itens):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        r = p.add_run()
        r.text = f"• {it}"
        r.font.size = Pt(13); r.font.color.rgb = PRETO
        p.alignment = PP_ALIGN.LEFT
        p.space_after = Pt(6)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dados", required=True)
    ap.add_argument("--saida", default="Status_Report.pptx")
    a = ap.parse_args()
    d = json.load(open(a.dados, encoding="utf-8"))
    destaque = hexcolor(d.get("cor_destaque", "1F9D55"))
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    blank = prs.slide_layouts[6]

    s = prs.slides.add_slide(blank)
    barra_topo(s, prs, d, f'Status report · {d.get("projeto", "")}', destaque)
    texto(s, Inches(0.6), Inches(1.4), Inches(12), Inches(0.6), d.get("cliente", ""), 20, True)
    y = Inches(2.3)
    for f in d["frentes"]:
        dot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.6), y, Inches(0.35), Inches(0.35))
        dot.fill.solid(); dot.fill.fore_color.rgb = SEMAFORO.get(f.get("status", "verde"), CINZA)
        dot.line.fill.background()
        resumo = f'{f["nome"]}: {len(f.get("realizado", []))} entregas · {len(f.get("bloqueios", []))} pontos de atenção'
        texto(s, Inches(1.1), y - Inches(0.05), Inches(11), Inches(0.5), resumo, 16)
        y += Inches(0.6)

    w = Inches(4.0)
    for f in d["frentes"]:
        s = prs.slides.add_slide(blank)
        barra_topo(s, prs, d, f'{f["nome"]}', destaque)
        coluna(s, Inches(0.4), w, "Realizado nas últimas semanas", f.get("realizado"), destaque)
        coluna(s, Inches(4.65), w, "Previsto para a próxima semana", f.get("previsto"), destaque)
        coluna(s, Inches(8.9), w, "Bloqueios e pontos de atenção", f.get("bloqueios"), SEMAFORO["vermelho"] if f.get("bloqueios") else CINZA)
    prs.save(a.saida)
    print("OK:", a.saida)


if __name__ == "__main__":
    main()
