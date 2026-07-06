"""AI in IT Services — Investment Thesis v2 (Clear Peak Capital)
Revisions vs v1:
  - Exec summary: defined POV per point + forward slide links
  - Every content slide carries an exec-summary link chip
  - Point 1: new tangible-production-examples slide
  - Point 2: primary sources replace secondhand citations
  - Citadel "+11%" replaced with the underlying primary jobs data, updated to Jul 2026
  - Offshore slide rebuilt: share of total headcount + correlation to stock return + verdict
"""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from cp_helpers import *
import data as D

HERE = Path(__file__).parent
TEMPLATE = HERE / "ClearPeak_Template.pptx"

prs = Presentation(str(TEMPLATE))
remove_all_slides(prs)

L_TITLE   = prs.slide_layouts[0]   # cover, mountain bg
L_HEADER  = prs.slide_layouts[2]   # content, mountain header strip
L_DIVIDER = prs.slide_layouts[4]   # navy band divider


def content_slide(title, tagline=None, chip=None):
    s = prs.slides.add_slide(L_HEADER)
    slide_header(prs, s, title, tagline,
                 tagline_w=Inches(8.9) if chip else None)
    remove_unused_placeholders(s, keep_idx=(0,))
    if chip:
        exec_link_chip(s, chip[0], chip[1])
    return s

def divider(text):
    s = prs.slides.add_slide(L_DIVIDER)
    ph = s.placeholders[1]
    ph.text = text
    for r in ph.text_frame.paragraphs[0].runs:
        r.font.bold = True
        r.font.color.rgb = RGBColor.from_string(WHITE)
    remove_unused_placeholders(s, keep_idx=(1,))
    return s

CHIP1 = ("1", "AI multiplies software")
CHIP2 = ("2", "Prototypes cheap; production hard")
CHIP3 = ("3", "The sell-off is discriminating")
CHIP4 = ("4", "Winners separating from losers")
CHIP5 = ("5", "Vertical expertise + AI services")

# ============================================================ 1 · COVER
s = prs.slides.add_slide(L_TITLE)
s.placeholders[0].text = "AI in IT Services: A Tailwind, Not a Headwind"
s.placeholders[1].text = "Investment Thesis  |  Custom Software Development · Software · Ecosystem Partners  |  July 2026"
remove_unused_placeholders(s, keep_idx=(0, 1))

# ============================================================ 2 · EXECUTIVE SUMMARY
s = content_slide("Executive Summary",
                  "Five claims, five defined views — each argued, evidenced, and validated in the pages referenced")
top = Inches(1.55); row_h = Inches(1.02); gap = Inches(0.06)
for i, pt in enumerate(D.EXEC_POINTS):
    y = top + i * (row_h + gap)
    num_circle(s, i + 1, 0.90, (y + row_h / 2) / 914400, d=0.34)
    # claim
    tb = s.shapes.add_textbox(Inches(1.25), y, Inches(7.55), row_h)
    tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]
    r = p.add_run(); r.text = pt["claim"] + "  "
    r.font.size = Pt(11.5); r.font.bold = True; r.font.color.rgb = RGBColor.from_string(NAVY)
    r2 = p.add_run(); r2.text = pt["evidence"]
    r2.font.size = Pt(10.5); r2.font.color.rgb = RGBColor.from_string("333333")
    # POV box
    pov = add_labeled_rect(s, Inches(8.95), y, Inches(3.05), row_h, ICE, "",
                           line_hex=LIGHT, line_pt=0.75, radius=0.10)
    tfp = pov.text_frame; tfp.word_wrap = True; tfp.vertical_anchor = MSO_ANCHOR.MIDDLE
    tfp.margin_left = Inches(0.08); tfp.margin_right = Inches(0.06)
    pp = tfp.paragraphs[0]; pp.alignment = PP_ALIGN.LEFT
    rr = pp.add_run(); rr.text = "OUR POV  "
    rr.font.size = Pt(8.5); rr.font.bold = True; rr.font.color.rgb = RGBColor.from_string(ACCENT)
    rr2 = pp.add_run(); rr2.text = pt["pov"]
    rr2.font.size = Pt(9.5); rr2.font.bold = True; rr2.font.color.rgb = RGBColor.from_string(TEAL)
    # slide link
    add_labeled_rect(s, Inches(12.12), y, Inches(0.80), row_h, NAVY, pt["link"],
                     size=10, bold=True, color=WHITE, radius=0.12)
source_note(s, D.SRC_EXEC)

# ============================================================ 3 · THESIS IN ONE PICTURE
s = content_slide("The Thesis in One Picture",
                  "One macro force reshapes three sub-sectors of IT services")
_banner = add_labeled_rect(s, CONTENT_LEFT, Inches(1.60), CONTENT_W, Inches(0.85), NAVY,
                 "THE CAMBRIAN EXPLOSION OF SOFTWARE", size=13, radius=0.10)
_p2 = _banner.text_frame.add_paragraph(); _p2.alignment = PP_ALIGN.CENTER
_r2 = _p2.add_run(); _r2.text = "Marginal cost of building software → near-zero · more software, more niche use cases, more micro-TAMs than ever before"
_r2.font.size = Pt(10.5); _r2.font.bold = False
_r2.font.color.rgb = RGBColor.from_string(LIGHT)
cols = [
    ("Custom Software Dev", [
        "Pricing shifts T&M → fixed-fee / outcome-based",
        "AI compresses hours; experts still capture value",
        "Fruition, security, maintenance, rollout endure"]),
    ("Software", [
        "Proliferation → long-tail vertical products & micro-licenses",
        "Sharp split: AI-advantaged vs. AI-substitutable",
        "Mission-critical & infra software compounds"]),
    ("Ecosystem Partners", [
        "Implementers of enterprise software (e.g. Salesforce)",
        "Optimization, training, change management persist",
        "Client's core skill ≠ this work → durable need"]),
]
cw = (CONTENT_W - Inches(0.5)) / 3
for i, (hdr, items) in enumerate(cols):
    x = CONTENT_LEFT + i * (cw + Inches(0.25))
    add_labeled_rect(s, x, Inches(2.75), cw, Inches(0.45), TEAL, hdr, size=13)
    bullet_block(s, items, x + Inches(0.08), Inches(3.30), cw - Inches(0.16), Inches(2.2), size=10.5)
add_labeled_rect(s, CONTENT_LEFT, Inches(6.05), CONTENT_W, Inches(0.6), ICE,
                 "Our stance: AI is a tailwind for firms with deep, niche expertise — and a headwind for commoditized labor.",
                 size=13, color=NAVY, line_hex=LIGHT, radius=0.12)

# ============================================================ 4 · DIVIDER
divider("The Macro Shift")

# ============================================================ 5 · CAMBRIAN EXPLOSION (updated stats)
s = content_slide("The Cambrian Explosion of Software",
                  "When the cost of building software collapses, the world builds dramatically more of it",
                  chip=CHIP1)
bullet_block(s, D.CAMBRIAN_BULLETS, CONTENT_LEFT, Inches(1.70), Inches(7.1), Inches(4.5),
             size=12, space_after=18)
# right panel: why this matters
add_labeled_rect(s, Inches(8.1), Inches(1.55), Inches(4.55), Inches(0.42), TEAL,
                 "Why this matters", size=12)
bullet_block(s, D.CAMBRIAN_WHY, Inches(8.18), Inches(2.15), Inches(4.4), Inches(3.8), size=11,
             space_after=14)
source_note(s, D.SRC_CAMBRIAN)

# ============================================================ 6 · NEW: WHAT'S ACTUALLY BEING BUILT
s = content_slide("What Is Actually Being Built — and What It Now Costs",
                  "Named, verified production examples — the collapse in build cost is an observed fact",
                  chip=CHIP1)
top = Inches(1.60); card_h = Inches(1.42); gap_y = Inches(0.16)
cw2 = (CONTENT_W - Inches(0.4)) / 3
for i, ex in enumerate(D.BUILD_EXAMPLES):
    col, row = i % 3, i // 3
    x = CONTENT_LEFT + col * (cw2 + Inches(0.2))
    y = top + row * (card_h + gap_y)
    card = add_rect(s, x, y, cw2, card_h, ICE, line_hex=LIGHT, line_pt=0.75,
                    shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    tf = card.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.10); tf.margin_right = Inches(0.08); tf.margin_top = Inches(0.06)
    p = tf.paragraphs[0]
    r = p.add_run(); r.text = ex["who"]
    r.font.size = Pt(11); r.font.bold = True; r.font.color.rgb = RGBColor.from_string(NAVY)
    p2 = tf.add_paragraph(); p2.space_before = Pt(2)
    r2 = p2.add_run(); r2.text = ex["what"]
    r2.font.size = Pt(9.5); r2.font.color.rgb = RGBColor.from_string("333333")
    p3 = tf.add_paragraph(); p3.space_before = Pt(3)
    r3 = p3.add_run(); r3.text = ex["stat"]
    r3.font.size = Pt(10); r3.font.bold = True; r3.font.color.rgb = RGBColor.from_string(ACCENT)
add_labeled_rect(s, CONTENT_LEFT, top + 3 * (card_h + gap_y) + Inches(0.02), CONTENT_W, Inches(0.52), ICE,
                 D.BUILD_TAKEAWAY, size=11.5, color=NAVY, line_hex=LIGHT, radius=0.12)
source_note(s, D.SRC_BUILD)

# ============================================================ 7 · CENTRAL QUESTION (primary-source rebuild)
s = content_slide("The Central Question: Can Enterprises Self-Serve?",
                  "If anyone can build software, why pay a specialist? Because building ≠ shipping.",
                  chip=CHIP2)
half = (CONTENT_W - Inches(0.3)) / 2
add_labeled_rect(s, CONTENT_LEFT, Inches(1.60), half, Inches(0.42), "B23A48",
                 "BEAR CASE — the disintermediation fear", size=12)
bullet_block(s, D.BEAR_BULLETS, CONTENT_LEFT + Inches(0.08), Inches(2.12), half - Inches(0.16), Inches(2.6),
             size=10.5, space_after=7)
add_labeled_rect(s, CONTENT_LEFT + half + Inches(0.3), Inches(1.60), half, Inches(0.42), NAVY,
                 "BULL CASE — our view", size=12)
bullet_block(s, D.BULL_BULLETS, CONTENT_LEFT + half + Inches(0.38), Inches(2.12), half - Inches(0.16), Inches(2.6),
             size=10.5, space_after=7)
add_labeled_rect(s, CONTENT_LEFT, Inches(5.05), CONTENT_W, Inches(0.42), TEAL,
                 "HOW THE EVIDENCE RESOLVES IT", size=12)
add_text(s, D.RESOLVE_TEXT, CONTENT_LEFT + Inches(0.08), Inches(5.55), CONTENT_W - Inches(0.16), Inches(1.3),
         size=11, color="333333")
source_note(s, D.SRC_CENTRAL)

# ============================================================ 8 · LAST MILE (primary sources)
s = content_slide("The Last Mile: Prototype ≠ Production",
                  "The gap between a demo and a deployed system is where specialists win",
                  chip=CHIP2)
quads = [
    ("Scale & reliability", "A demo that works for one user buckles at 10,000. Concurrency, error handling, and edge cases are the bulk of the engineering a prototype skips."),
    ("Security & compliance", "HIPAA, SOC 2, GxP, audit trails — AI won't self-impose them, and one breach ends the contract. Regulated verticals gate every deal on this."),
    ("Integration", "The value lives in the plumbing: wiring into the EHR, ERP, and 20-year-old systems of record that no prompt understands."),
    ("Adoption & training", "Klarna publicly reversed its AI-first support strategy on quality grounds. Software nobody trusts or is trained to use returns zero."),
]
qw = (CONTENT_W - Inches(0.2)) / 2; qh = Inches(1.18); hdr_h = Inches(0.38)
for i, (label, body) in enumerate(quads):
    col, row = i % 2, i // 2
    x = CONTENT_LEFT + col * (qw + Inches(0.2))
    y = Inches(1.60) + row * (qh + Inches(0.14))
    add_labeled_rect(s, x, y, qw, hdr_h, TEAL, label, size=11.5,
                     shape=MSO_SHAPE.ROUND_2_SAME_RECTANGLE, radius=0.25)
    body_box = add_rect(s, x, y + hdr_h, qw, qh - hdr_h, ICE, line_hex=LIGHT, line_pt=0.5)
    tf = body_box.text_frame; tf.word_wrap = True
    tf.margin_left = Inches(0.08); tf.margin_top = Inches(0.03)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.LEFT
    r = p.add_run(); r.text = body
    r.font.size = Pt(9.5); r.font.color.rgb = RGBColor.from_string("333333")
add_labeled_rect(s, CONTENT_LEFT, Inches(4.35), CONTENT_W, Inches(0.40), NAVY,
                 "THE EVIDENCE — primary sources", size=12)
bullet_block(s, D.LASTMILE_EVIDENCE, CONTENT_LEFT + Inches(0.08), Inches(4.83), CONTENT_W - Inches(0.16),
             Inches(2.0), size=10, space_after=5)
source_note(s, D.SRC_LASTMILE)

# ============================================================ 9 · MICRO-TAMS
s = content_slide("Micro-TAMs & Micro-Industries",
                  "Jevons paradox, applied: when building gets cheaper, the market gets bigger",
                  chip=CHIP1)
bullet_block(s, D.MICROTAM_BULLETS, CONTENT_LEFT, Inches(1.75), CONTENT_W, Inches(4.8),
             size=12.5, space_after=20)
source_note(s, D.SRC_MICROTAM)

# ============================================================ 10 · DIVIDER
divider("Reading the Public Markets")

# ============================================================ 11 · BEAR SIGNAL (comps table)
s = content_slide("The Bear Signal Is Real",
                  "IT-services equities repriced hard on AI-disruption fears — we take it seriously",
                  chip=CHIP3)
rows = len(D.BEAR_TABLE) + 1; cols = 5
tbl = s.shapes.add_table(rows, cols, CONTENT_LEFT, Inches(1.55), CONTENT_W, Inches(0.375) * rows).table
headers = ["Company", "Sub-category", "~1-yr stock", "Fwd P/E", "Latest rev growth"]
widths = [2.6, 3.0, 2.2, 1.8, 2.35]
for c, wdt in enumerate(widths):
    tbl.columns[c].width = Inches(wdt)
for c, h in enumerate(headers):
    cell = tbl.cell(0, c)
    cell.fill.solid(); cell.fill.fore_color.rgb = RGBColor.from_string(NAVY)
    cell.text = h
    for r_ in cell.text_frame.paragraphs[0].runs:
        r_.font.color.rgb = RGBColor.from_string(WHITE); r_.font.bold = True; r_.font.size = Pt(11)
for ri, rowdata in enumerate(D.BEAR_TABLE, start=1):
    for ci, val in enumerate(rowdata):
        cell = tbl.cell(ri, ci)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor.from_string(PALE if ri % 2 == 0 else WHITE)
        cell.text = val
        for r_ in cell.text_frame.paragraphs[0].runs:
            r_.font.size = Pt(11); r_.font.bold = (ci == 0)
            r_.font.color.rgb = RGBColor.from_string(NAVY if ci == 0 else "333333")
add_text(s, D.BEAR_THROUGHLINE, CONTENT_LEFT, Inches(6.02), CONTENT_W, Inches(0.9), size=10, color="333333")
source_note(s, D.SRC_BEAR)

# ============================================================ 12 · DE-RATING QUANTIFIED (paired bars)
s = content_slide("The De-Rating, Quantified",
                  "Forward multiples halved in ~18 months — while revenue kept growing",
                  chip=CHIP3)
# paired horizontal bars: 5-yr avg fwd P/E (light) vs today (navy)
bar_area_l = CONTENT_LEFT; bar_area_t = Inches(1.65)
row_h2 = Inches(0.62); max_pe = 34.0; bar_max_w = Inches(4.6); label_w = Inches(1.9)
for i, (name, pe5, pe_now) in enumerate(D.DERATING):
    y = bar_area_t + i * row_h2
    add_text(s, name, bar_area_l, y + Inches(0.08), label_w, Inches(0.4), size=10.5, bold=True, color=NAVY)
    w5 = Emu(int(int(bar_max_w) * pe5 / max_pe)); wn = Emu(int(int(bar_max_w) * pe_now / max_pe))
    add_rect(s, bar_area_l + label_w, y + Inches(0.04), w5, Inches(0.20), LIGHT)
    add_rect(s, bar_area_l + label_w, y + Inches(0.30), wn, Inches(0.20), NAVY)
    add_text(s, f"{pe5:.0f}x", bar_area_l + label_w + w5 + Inches(0.05), y - Inches(0.01), Inches(0.7), Inches(0.3), size=9.5, color=GTEXT)
    add_text(s, f"{pe_now:.0f}x", bar_area_l + label_w + wn + Inches(0.05), y + Inches(0.26), Inches(0.7), Inches(0.3), size=9.5, bold=True, color=NAVY)
# legend
add_rect(s, bar_area_l + label_w, bar_area_t + 7 * row_h2 + Inches(0.10), Inches(0.25), Inches(0.14), LIGHT)
add_text(s, "5-yr average forward P/E", bar_area_l + label_w + Inches(0.33), bar_area_t + 7 * row_h2 + Inches(0.05), Inches(2.2), Inches(0.28), size=9.5, color=GTEXT)
add_rect(s, bar_area_l + label_w + Inches(2.6), bar_area_t + 7 * row_h2 + Inches(0.10), Inches(0.25), Inches(0.14), NAVY)
add_text(s, "Today (Jul 2026)", bar_area_l + label_w + Inches(2.93), bar_area_t + 7 * row_h2 + Inches(0.05), Inches(2.0), Inches(0.28), size=9.5, color=GTEXT)
# right panel
add_labeled_rect(s, Inches(8.35), Inches(1.65), Inches(4.3), Inches(0.42), TEAL,
                 "What the compression means", size=12)
bullet_block(s, D.DERATING_MEANING, Inches(8.43), Inches(2.17), Inches(4.15), Inches(4.4), size=10, space_after=7)
source_note(s, D.SRC_DERATING)

# ============================================================ 13 · OFFSHORE HYPOTHESIS — REBUILT (part 1: exposure in context)
s = content_slide("Testing the Offshore Hypothesis — Exposure in Context",
                  "Offshore share of TOTAL headcount, measured from filings — estimates flagged",
                  chip=CHIP3)
# grouped bars: offshore % of total (sorted desc) with total HC labels
top3 = Inches(1.72); rh = Inches(0.485); name_w = Inches(2.15); bmax = Inches(4.15)
for i, row in enumerate(D.OFFSHORE_TABLE):
    y = top3 + i * rh
    add_text(s, row["name"], CONTENT_LEFT, y + Inches(0.05), name_w, Inches(0.4), size=10.5, bold=True, color=NAVY)
    wpct = Emu(int(int(bmax) * row["pct"] / 100.0))
    add_rect(s, CONTENT_LEFT + name_w, y + Inches(0.05), wpct, Inches(0.30), ACCENT if row["pct"] >= 60 else LIGHT)
    add_text(s, f'{row["pct"]:.0f}%  ·  {row["off_hc"]} / {row["tot_hc"]}',
             CONTENT_LEFT + name_w + wpct + Inches(0.08), y + Inches(0.05), Inches(2.35), Inches(0.32),
             size=9, bold=True, color=NAVY, wrap=False, margin0=True)
add_text(s, "Offshore / low-cost-location delivery headcount as % of total employees (offshore / total, 000s; † primary, ~ estimate)",
         CONTENT_LEFT + name_w, top3 + len(D.OFFSHORE_TABLE) * rh + Inches(0.03), Inches(7.5), Inches(0.3),
         size=9, italic=True, color=GTEXT)
# right panel: the tell (opaque card so it never floats over the chart)
add_rect(s, Inches(9.30), Inches(1.72), Inches(3.35), Inches(4.95), ICE, line_hex=LIGHT, line_pt=0.75,
         shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
add_labeled_rect(s, Inches(9.30), Inches(1.72), Inches(3.35), Inches(0.42), TEAL,
                 "The tell: they're already cutting", size=11,
                 shape=MSO_SHAPE.ROUND_2_SAME_RECTANGLE, radius=0.25)
bullet_block(s, D.OFFSHORE_CUTS, Inches(9.42), Inches(2.24), Inches(3.13), Inches(4.3), size=9, space_after=6)
source_note(s, D.SRC_OFFSHORE1)

# ============================================================ 14 · OFFSHORE HYPOTHESIS — part 2: correlation & verdict
s = content_slide("Testing the Offshore Hypothesis — Does It Explain the Sell-Off?",
                  "Offshore share vs. 1-year stock return — the popular story does not survive the data",
                  chip=CHIP3)
# scatter: x = offshore %, y = 1-yr return
px, py = CONTENT_LEFT + Inches(0.55), Inches(1.90)
pw, ph = Inches(6.4), Inches(4.0)
add_rect(s, px, py, pw, ph, None, line_hex=GBORDER, line_pt=1.0)
xmin, xmax = 0.0, 100.0
ymin, ymax = -90.0, 10.0
# gridlines + labels
for gv in [-80, -60, -40, -20, 0]:
    gy = py + Emu(int(int(ph) * (1 - (gv - ymin) / (ymax - ymin))))
    add_connector(s, px, gy, px + pw, gy, color=GBORDER, width_pt=0.5)
    add_text(s, f"{gv}%", px - Inches(0.55), gy - Inches(0.10), Inches(0.5), Inches(0.25),
             size=8.5, color=GTEXT, align=PP_ALIGN.RIGHT, margin0=True)
for gx in [0, 25, 50, 75, 100]:
    gxx = px + Emu(int(int(pw) * (gx - xmin) / (xmax - xmin)))
    add_text(s, f"{gx}%", gxx - Inches(0.2), py + ph + Inches(0.05), Inches(0.4), Inches(0.25),
             size=8.5, color=GTEXT, align=PP_ALIGN.CENTER, margin0=True)
add_text(s, "Offshore / low-cost delivery share of total headcount →", px + Inches(1.2), py + ph + Inches(0.30),
         Inches(4.5), Inches(0.28), size=9.5, italic=True, color=GTEXT)
add_text(s, "1-yr stock return →", px - Inches(0.62), py - Inches(0.35), Inches(2.2), Inches(0.28),
         size=9.5, italic=True, color=GTEXT, margin0=True)
for pt_ in D.SCATTER:
    sx = px + Emu(int(int(pw) * (pt_["x"] - xmin) / (xmax - xmin)))
    sy = py + Emu(int(int(ph) * (1 - (pt_["y"] - ymin) / (ymax - ymin))))
    dot = Inches(0.16)
    o = s.shapes.add_shape(MSO_SHAPE.OVAL, sx - dot // 2, sy - dot // 2, dot, dot)
    o.fill.solid(); o.fill.fore_color.rgb = RGBColor.from_string(pt_.get("c", ACCENT))
    o.line.fill.background(); o.shadow.inherit = False
    lx = sx + Inches(0.10) if pt_.get("side", "r") == "r" else sx - Inches(1.35)
    align = PP_ALIGN.LEFT if pt_.get("side", "r") == "r" else PP_ALIGN.RIGHT
    add_text(s, pt_["name"], lx, sy - Inches(0.11) + Inches(pt_.get("dy", 0)), Inches(1.30), Inches(0.24),
             size=8.5, bold=True, color=NAVY, align=align, margin0=True, wrap=False)
# verdict panel
add_labeled_rect(s, Inches(8.1), Inches(1.90), Inches(4.55), Inches(0.42), NAVY,
                 "VERDICT — the geography story fails", size=11.5)
bullet_block(s, D.OFFSHORE_VERDICT, Inches(8.18), Inches(2.42), Inches(4.4), Inches(4.0), size=9.5, space_after=7)
source_note(s, D.SRC_OFFSHORE2)

# ============================================================ 15 · SOFTWARE NOT MONOLITHIC
s = content_slide("Software Is Not Monolithic",
                  "The bear case hits parts of software too — but the market is discriminating sharply",
                  chip=CHIP4)
half = (CONTENT_W - Inches(0.3)) / 2
add_labeled_rect(s, CONTENT_LEFT, Inches(1.60), half, Inches(0.42), "B23A48",
                 "AI-SUBSTITUTABLE — repriced or shrinking", size=11.5)
bullet_block(s, D.SUBSTITUTABLE, CONTENT_LEFT + Inches(0.08), Inches(2.12), half - Inches(0.16), Inches(2.7),
             size=10, space_after=7)
add_labeled_rect(s, CONTENT_LEFT + half + Inches(0.3), Inches(1.60), half, Inches(0.42), NAVY,
                 "AI-ADVANTAGED — compounding", size=11.5)
bullet_block(s, D.ADVANTAGED, CONTENT_LEFT + half + Inches(0.38), Inches(2.12), half - Inches(0.16), Inches(2.7),
             size=10, space_after=7)
add_labeled_rect(s, CONTENT_LEFT, Inches(5.10), CONTENT_W, Inches(0.42), TEAL,
                 "What separates the two sides", size=12)
add_text(s, D.SPLIT_TEXT, CONTENT_LEFT + Inches(0.08), Inches(5.60), CONTENT_W - Inches(0.16), Inches(1.3),
         size=11, color="333333")
source_note(s, D.SRC_MONOLITHIC)

# ============================================================ 16 · DEV JOB MARKET (updated primary data)
s = content_slide("The Developer Job Market: Read the Path, Not the Point",
                  D.JOBS_TAGLINE,
                  chip=CHIP2)
# line chart: dev postings vs all postings (Indeed index)
px, py = CONTENT_LEFT + Inches(0.55), Inches(1.95)
pw, ph = Inches(6.6), Inches(3.7)
add_rect(s, px, py, pw, ph, None, line_hex=GBORDER, line_pt=1.0)
ymin2, ymax2 = 0.0, 220.0
for gv in [50, 100, 150, 200]:
    gy = py + Emu(int(int(ph) * (1 - (gv - ymin2) / (ymax2 - ymin2))))
    add_connector(s, px, gy, px + pw, gy, color=GBORDER, width_pt=0.5)
    add_text(s, str(gv), px - Inches(0.45), gy - Inches(0.10), Inches(0.4), Inches(0.24),
             size=8.5, color=GTEXT, align=PP_ALIGN.RIGHT, margin0=True)
years = D.JOBS_YEARS
n = len(years)
for i, yr in enumerate(years):
    gxx = px + Emu(int(int(pw) * i / (n - 1)))
    add_text(s, yr, gxx - Inches(0.25), py + ph + Inches(0.05), Inches(0.5), Inches(0.24),
             size=8.5, color=GTEXT, align=PP_ALIGN.CENTER, margin0=True)
def plot_series(vals, color, wpt=2.5, dash=None):
    pts = []
    for i, v in enumerate(vals):
        x = px + Emu(int(int(pw) * i / (n - 1)))
        y = py + Emu(int(int(ph) * (1 - (v - ymin2) / (ymax2 - ymin2))))
        pts.append((x, y))
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        add_connector(s, x1, y1, x2, y2, color=color, width_pt=wpt, dash=dash)
    for (x, y) in pts:
        d = Inches(0.09)
        o = s.shapes.add_shape(MSO_SHAPE.OVAL, x - d // 2, y - d // 2, d, d)
        o.fill.solid(); o.fill.fore_color.rgb = RGBColor.from_string(color)
        o.line.fill.background(); o.shadow.inherit = False
    return pts
pts_dev = plot_series(D.JOBS_DEV, ACCENT)
pts_all = plot_series(D.JOBS_ALL, GTEXT, wpt=1.75, dash="dash")
# endpoint labels
add_text(s, f"{D.JOBS_DEV[-1]:.0f}", pts_dev[-1][0] + Inches(0.08), pts_dev[-1][1] - Inches(0.05),
         Inches(0.6), Inches(0.26), size=10, bold=True, color=ACCENT, margin0=True, wrap=False)
add_text(s, f"{D.JOBS_ALL[-1]:.0f}", pts_all[-1][0] + Inches(0.08), pts_all[-1][1] - Inches(0.28),
         Inches(0.6), Inches(0.26), size=10, bold=True, color=GTEXT, margin0=True, wrap=False)
# boom annotation
add_text(s, "2021–22 hiring boom (~2x baseline)", px + Inches(1.05), py + Inches(0.18), Inches(2.6), Inches(0.5),
         size=9, italic=True, color=GTEXT)
# legend
lg_y = py + ph + Inches(0.35)
add_connector(s, px, lg_y + Inches(0.09), px + Inches(0.35), lg_y + Inches(0.09), color=ACCENT, width_pt=2.5)
add_text(s, "Software developer postings", px + Inches(0.43), lg_y - Inches(0.02), Inches(2.4), Inches(0.26), size=9, color=GTEXT)
add_connector(s, px + Inches(2.9), lg_y + Inches(0.09), px + Inches(3.25), lg_y + Inches(0.09), color=GTEXT, width_pt=1.75, dash="dash")
add_text(s, "All US job postings", px + Inches(3.33), lg_y - Inches(0.02), Inches(2.0), Inches(0.26), size=9, color=GTEXT)
# right panel
add_labeled_rect(s, Inches(8.35), Inches(1.95), Inches(4.3), Inches(0.42), TEAL,
                 "What the curve actually says", size=12)
bullet_block(s, D.JOBS_READING, Inches(8.43), Inches(2.47), Inches(4.15), Inches(4.1), size=9.5, space_after=7)
source_note(s, D.SRC_JOBS)

# ============================================================ 17 · PROFESSION RESHAPED
s = content_slide("How the Profession Is Being Reshaped",
                  "The bottom of the profession is hollowing out while the top compounds",
                  chip=CHIP4)
half = (CONTENT_W - Inches(0.3)) / 2
add_labeled_rect(s, CONTENT_LEFT, Inches(1.60), half, Inches(0.42), "B23A48",
                 "THE FLOOR IS FALLING OUT (juniors)", size=11.5)
bullet_block(s, D.FLOOR_BULLETS, CONTENT_LEFT + Inches(0.08), Inches(2.12), half - Inches(0.16), Inches(3.4),
             size=10, space_after=7)
add_labeled_rect(s, CONTENT_LEFT + half + Inches(0.3), Inches(1.60), half, Inches(0.42), NAVY,
                 "THE CEILING KEEPS RISING (experts)", size=11.5)
bullet_block(s, D.CEILING_BULLETS, CONTENT_LEFT + half + Inches(0.38), Inches(2.12), half - Inches(0.16), Inches(3.4),
             size=10, space_after=7)
add_labeled_rect(s, CONTENT_LEFT, Inches(5.85), CONTENT_W, Inches(0.55), ICE,
                 "Think of the offshore pyramid as a factory floor: automation erases the line workers first, but you need more, not fewer, engineers who can design the line.",
                 size=11.5, color=NAVY, line_hex=LIGHT, radius=0.12)
source_note(s, D.SRC_RESHAPED)

# ============================================================ 18 · DIVIDER
divider("The Three Pillars")

# ============================================================ 19 · PILLAR 1 (T&M → outcomes)
s = content_slide("Pillar 1 · Custom Software Development",
                  "The business model migrates from selling time to selling outcomes",
                  chip=CHIP5)
half = (CONTENT_W - Inches(0.3)) / 2
add_labeled_rect(s, CONTENT_LEFT, Inches(1.65), half, Inches(0.42), GTEXT,
                 "YESTERDAY — time & materials", size=12)
bullet_block(s, [
    "Revenue = people × hours × rate",
    "Growth requires linear headcount growth",
    "AI compresses hours → directly threatens revenue",
    "Rewards staffing scale, not expertise"],
    CONTENT_LEFT + Inches(0.08), Inches(2.17), half - Inches(0.16), Inches(2.2), size=11, space_after=8)
add_labeled_rect(s, CONTENT_LEFT + half + Inches(0.3), Inches(1.65), half, Inches(0.42), NAVY,
                 "TOMORROW — outcomes & fixed fee", size=12)
bullet_block(s, [
    "Revenue = value of the delivered outcome",
    "AI compresses cost → margin expands as effort falls",
    "Experts price the result and use AI as leverage",
    "Rewards domain expertise and delivery certainty"],
    CONTENT_LEFT + half + Inches(0.38), Inches(2.17), half - Inches(0.16), Inches(2.2), size=11, space_after=8)
add_labeled_rect(s, CONTENT_LEFT, Inches(4.70), CONTENT_W, Inches(1.15), ICE,
                 "Worked example: a $2M/yr, 20-developer T&M engagement is re-priced as a $2M fixed-fee outcome delivered by ~6 experts using AI. "
                 "The client pays the same for the result; the firm captures the efficiency as margin and sells outcomes it can defend. "
                 "Effort compression flows to the provider's P&L.",
                 size=12, color=NAVY, line_hex=LIGHT, radius=0.08, align=PP_ALIGN.LEFT)

# ============================================================ 20 · PILLAR 1 WHY EXPERTS WIN
s = content_slide("Pillar 1 · Why Experts Still Win",
                  "AI raises the floor on what's possible — experts still own the ceiling",
                  chip=CHIP5)
bullet_block(s, D.EXPERTS_BULLETS, CONTENT_LEFT, Inches(1.75), CONTENT_W, Inches(3.6),
             size=12, space_after=18)
add_labeled_rect(s, CONTENT_LEFT, Inches(5.55), CONTENT_W, Inches(0.55), ICE,
                 "AI is a bicycle for the expert mind — it makes a specialist dramatically more productive, and a novice dangerously overconfident.",
                 size=12, color=NAVY, line_hex=LIGHT, radius=0.12)
source_note(s, D.SRC_EXPERTS)

# ============================================================ 21 · PILLAR 2 SOFTWARE
s = content_slide("Pillar 2 · Software",
                  "Proliferation favors the specialized — and punishes the commoditized",
                  chip=CHIP5)
bullet_block(s, D.PILLAR2_BULLETS, CONTENT_LEFT, Inches(1.75), CONTENT_W, Inches(3.9),
             size=12, space_after=18)
add_labeled_rect(s, CONTENT_LEFT, Inches(5.80), CONTENT_W, Inches(0.55), ICE,
                 "Rule of thumb: we want a data/workflow moat and >110% net revenue retention — and we pass on a replicable seat no matter how cheap the multiple looks.",
                 size=12, color=NAVY, line_hex=LIGHT, radius=0.12)
source_note(s, D.SRC_PILLAR2)

# ============================================================ 22 · PILLAR 3 ECOSYSTEM
s = content_slide("Pillar 3 · Ecosystem Partners",
                  "Someone still has to make enterprise software actually work inside an organization",
                  chip=CHIP5)
bullet_block(s, D.PILLAR3_BULLETS, CONTENT_LEFT, Inches(1.80), CONTENT_W, Inches(4.8),
             size=12, space_after=22)
source_note(s, D.SRC_PILLAR3)

# ============================================================ 23 · THE DEBATE, RE-EVIDENCED
s = content_slide("The Bear Memo vs. the Data",
                  "The bear scenario, the sell-side rebuttal — and what the primary data says",
                  chip=CHIP2)
third = (CONTENT_W - Inches(0.4)) / 3
x1, x2, x3 = CONTENT_LEFT, CONTENT_LEFT + third + Inches(0.2), CONTENT_LEFT + 2 * (third + Inches(0.2))
add_labeled_rect(s, x1, Inches(1.60), third, Inches(0.42), "B23A48",
                 "CITRINI — the bear", size=11.5)
bullet_block(s, D.CITRINI_BULLETS, x1 + Inches(0.06), Inches(2.12), third - Inches(0.12), Inches(3.1),
             size=9.5, space_after=6)
add_labeled_rect(s, x2, Inches(1.60), third, Inches(0.42), GTEXT,
                 "THE REBUTTAL — as reported", size=11.5)
bullet_block(s, D.REBUTTAL_BULLETS, x2 + Inches(0.06), Inches(2.12), third - Inches(0.12), Inches(3.1),
             size=9.5, space_after=6)
add_labeled_rect(s, x3, Inches(1.60), third, Inches(0.42), NAVY,
                 "PRIMARY DATA — what we verified", size=11.5)
bullet_block(s, D.PRIMARY_BULLETS, x3 + Inches(0.06), Inches(2.12), third - Inches(0.12), Inches(3.1),
             size=9.5, space_after=6)
add_labeled_rect(s, CONTENT_LEFT, Inches(5.55), CONTENT_W, Inches(0.95), ICE, D.DEBATE_VIEW,
                 size=11, color=NAVY, line_hex=LIGHT, radius=0.08)
source_note(s, D.SRC_DEBATE)

# ============================================================ 24 · DIVIDER
divider("Investment Implications")

# ============================================================ 25 · WHAT MAKES A WINNER
s = content_slide("What Makes a Winner",
                  "Our screen for attractive private IT-services & software businesses in the AI era",
                  chip=CHIP5)
cards = D.WINNER_CARDS
cw3 = (CONTENT_W - Inches(0.4)) / 3; chh = Inches(2.30)
for i, (hdr, items) in enumerate(cards):
    col, row = i % 3, i // 3
    x = CONTENT_LEFT + col * (cw3 + Inches(0.2))
    y = Inches(1.60) + row * (chh + Inches(0.18))
    num_circle(s, i + 1, (x + Inches(0.25)) / 914400, (y + Inches(0.25)) / 914400, d=0.34)
    add_text(s, hdr, x + Inches(0.50), y + Inches(0.08), cw3 - Inches(0.55), Inches(0.4),
             size=12, bold=True, color=NAVY)
    bullet_block(s, items, x + Inches(0.12), y + Inches(0.55), cw3 - Inches(0.24), chh - Inches(0.6),
                 size=9.5, space_after=5)

# ============================================================ 26 · EVOLUTION
s = content_slide("The Evolution, 2026 → 2030",
                  "How we expect the landscape to develop over the next 2–5 years",
                  chip=CHIP5)
phases = D.EVOLUTION
pw3 = (CONTENT_W - Inches(0.4)) / 3
for i, (period, hdr, items) in enumerate(phases):
    x = CONTENT_LEFT + i * (pw3 + Inches(0.2))
    add_labeled_rect(s, x, Inches(1.65), pw3, Inches(0.42), NAVY, period, size=12)
    add_text(s, hdr, x + Inches(0.06), Inches(2.18), pw3 - Inches(0.12), Inches(0.35),
             size=12, bold=True, color=TEAL)
    bullet_block(s, items, x + Inches(0.06), Inches(2.60), pw3 - Inches(0.12), Inches(3.2),
                 size=10, space_after=7)
    if i < 2:
        add_connector(s, x + pw3 + Inches(0.02), Inches(1.86), x + pw3 + Inches(0.18), Inches(1.86),
                      color=ACCENT, width_pt=2.5)
add_labeled_rect(s, CONTENT_LEFT, Inches(6.10), CONTENT_W, Inches(0.5), ICE,
                 "Direction of travel: from labor arbitrage to expertise arbitrage.",
                 size=12, color=NAVY, line_hex=LIGHT, radius=0.12)

# ============================================================ 27 · RISKS
s = content_slide("Risks & What Would Break the Thesis",
                  "We hold this view pragmatically — here is what we watch")
qw = (CONTENT_W - Inches(0.2)) / 2; qh = Inches(2.15); hdr_h = Inches(0.40)
for i, (label, risk, read) in enumerate(D.RISKS):
    col, row = i % 2, i // 2
    x = CONTENT_LEFT + col * (qw + Inches(0.2))
    y = Inches(1.60) + row * (qh + Inches(0.16))
    add_labeled_rect(s, x, y, qw, hdr_h, TEAL, label, size=11.5,
                     shape=MSO_SHAPE.ROUND_2_SAME_RECTANGLE, radius=0.25)
    body_box = add_rect(s, x, y + hdr_h, qw, qh - hdr_h, ICE, line_hex=LIGHT, line_pt=0.5)
    tf = body_box.text_frame; tf.word_wrap = True
    tf.margin_left = Inches(0.10); tf.margin_top = Inches(0.05); tf.margin_right = Inches(0.08)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.LEFT
    r = p.add_run(); r.text = "Risk: "
    r.font.size = Pt(9.5); r.font.bold = True; r.font.color.rgb = RGBColor.from_string("B23A48")
    r2 = p.add_run(); r2.text = risk
    r2.font.size = Pt(9.5); r2.font.color.rgb = RGBColor.from_string("333333")
    p2 = tf.add_paragraph(); p2.space_before = Pt(5); p2.alignment = PP_ALIGN.LEFT
    r3 = p2.add_run(); r3.text = "Our read: "
    r3.font.size = Pt(9.5); r3.font.bold = True; r3.font.color.rgb = RGBColor.from_string(NAVY)
    r4 = p2.add_run(); r4.text = read
    r4.font.size = Pt(9.5); r4.font.color.rgb = RGBColor.from_string("333333")
add_text(s, "We size positions and structure for downside; the thesis is a base case, not a certainty.",
         CONTENT_LEFT, Inches(6.35), CONTENT_W, Inches(0.3), size=10.5, italic=True, color=GTEXT)

# ============================================================ 28 · CONCLUSION
s = content_slide("Conclusion — Clear Peak's View",
                  "AI is a tailwind for the specialized, a headwind for the commoditized")
bullet_block(s, D.CONCLUSION_BULLETS, CONTENT_LEFT, Inches(1.85), CONTENT_W, Inches(3.6),
             size=12.5, space_after=22)
add_labeled_rect(s, CONTENT_LEFT, Inches(5.75), CONTENT_W, Inches(0.60), NAVY,
                 "AI raises the return on genuine, hard-won expertise.",
                 size=14, radius=0.12)

# ============================================================ 29 · APPENDIX: IT SERVICES COMPS
s = content_slide("Appendix · Public Comps: IT Services",
                  "The de-rating across labor-based services (as of early July 2026)")
rows = len(D.APPX_SERVICES) + 1; cols = 6
tbl = s.shapes.add_table(rows, cols, CONTENT_LEFT, Inches(1.60), CONTENT_W, Inches(0.40) * rows).table
headers = ["Company", "Ticker", "Sub-category", "~1-yr", "Fwd P/E", "Rev growth"]
widths = [2.6, 1.2, 3.2, 1.6, 1.5, 1.85]
for c, wdt in enumerate(widths): tbl.columns[c].width = Inches(wdt)
for c, h in enumerate(headers):
    cell = tbl.cell(0, c)
    cell.fill.solid(); cell.fill.fore_color.rgb = RGBColor.from_string(NAVY)
    cell.text = h
    for r_ in cell.text_frame.paragraphs[0].runs:
        r_.font.color.rgb = RGBColor.from_string(WHITE); r_.font.bold = True; r_.font.size = Pt(10.5)
for ri, rowdata in enumerate(D.APPX_SERVICES, start=1):
    for ci, val in enumerate(rowdata):
        cell = tbl.cell(ri, ci)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor.from_string(PALE if ri % 2 == 0 else WHITE)
        cell.text = val
        for r_ in cell.text_frame.paragraphs[0].runs:
            r_.font.size = Pt(10.5); r_.font.bold = (ci == 0)
            r_.font.color.rgb = RGBColor.from_string(NAVY if ci == 0 else "333333")
source_note(s, D.SRC_APPX1)

# ============================================================ 30 · APPENDIX: SOFTWARE COMPS
s = content_slide("Appendix · Public Comps: Software",
                  "The spectrum within software — AI-advantaged vs. AI-substitutable (as of early July 2026)")
rows = len(D.APPX_SOFTWARE) + 1; cols = 6
tbl = s.shapes.add_table(rows, cols, CONTENT_LEFT, Inches(1.55), CONTENT_W, Inches(0.335) * rows).table
for c, wdt in enumerate(widths): tbl.columns[c].width = Inches(wdt)
for c, h in enumerate(headers):
    cell = tbl.cell(0, c)
    cell.fill.solid(); cell.fill.fore_color.rgb = RGBColor.from_string(NAVY)
    cell.text = h
    for r_ in cell.text_frame.paragraphs[0].runs:
        r_.font.color.rgb = RGBColor.from_string(WHITE); r_.font.bold = True; r_.font.size = Pt(10)
for ri, rowdata in enumerate(D.APPX_SOFTWARE, start=1):
    for ci, val in enumerate(rowdata):
        cell = tbl.cell(ri, ci)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor.from_string(PALE if ri % 2 == 0 else WHITE)
        cell.text = val
        for r_ in cell.text_frame.paragraphs[0].runs:
            r_.font.size = Pt(9.5); r_.font.bold = (ci == 0)
            r_.font.color.rgb = RGBColor.from_string(NAVY if ci == 0 else "333333")
source_note(s, D.SRC_APPX2)

# ============================================================ 31 · APPENDIX: SOURCES
s = content_slide("Appendix · Primary Sources & Glossary",
                  "Every load-bearing figure in this deck traces to the primary source below — secondary press summaries are flagged")
add_labeled_rect(s, CONTENT_LEFT, Inches(1.60), Inches(7.4), Inches(0.40), NAVY, "PRIMARY SOURCES", size=11.5)
bullet_block(s, D.KEY_SOURCES, CONTENT_LEFT + Inches(0.06), Inches(2.10), Inches(7.35), Inches(4.6),
             size=8.5, space_after=4)
add_labeled_rect(s, Inches(8.35), Inches(1.60), Inches(4.3), Inches(0.40), TEAL, "GLOSSARY", size=11.5)
bullet_block(s, D.GLOSSARY, Inches(8.43), Inches(2.10), Inches(4.2), Inches(4.6), size=8.5, space_after=4)
add_text(s, "Prepared by Clear Peak Capital, July 2026. For internal discussion. All third-party figures as-dated; verify before external use.",
         CONTENT_LEFT, Inches(7.05), CONTENT_W, Inches(0.3), size=8, color=GTEXT)

prs.save(str(HERE / "AI in IT Services_Investment Thesis_claude_v2.pptx"))
print("Saved", len(prs.slides.__iter__.__self__._sldIdLst), "slides")
