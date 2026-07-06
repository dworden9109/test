"""Clear Peak deck helpers — per creating-clear-peak-powerpoints/reference/design-system.md"""
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn

# Brand palette
NAVY   = "003250"   # Primary Navy — all titles, table headers
TEAL   = "004258"   # Dark Teal — subtitles, secondary headers
ACCENT = "4788A9"   # Accent Blue — numbered circles, accent labels
LIGHT  = "97D0E1"   # Light Blue — highlights
PALE   = "C3E7F7"   # Pale Blue — light card fills, alternating rows
ICE    = "E5F8FE"   # Ice Blue — panel fills
GBORDER= "D0D5DD"
GTEXT  = "475569"
WHITE  = "FFFFFF"
RED    = "B23A48"   # only for negative deltas in charts
GREEN  = "1F7A3D"   # only for positive deltas in charts

W = Inches(13.333)
H = Inches(7.5)
HEADER_BOTTOM = Emu(814452)
CONTENT_TOP   = HEADER_BOTTOM + Inches(0.1)
LEFT_MARGIN   = Inches(0.69)
CONTENT_LEFT  = LEFT_MARGIN
CONTENT_W     = W - LEFT_MARGIN * 2
SUBTITLE_LEFT = Inches(0.10)
FOOTER_TOP    = Emu(6480478)

def remove_all_slides(prs):
    xml_slides = prs.slides._sldIdLst
    for sld in list(xml_slides):
        prs.part.drop_rel(sld.rId)
        xml_slides.remove(sld)

def remove_unused_placeholders(slide, keep_idx=(0,)):
    for ph in list(slide.placeholders):
        if ph.placeholder_format.idx not in keep_idx:
            ph._element.getparent().remove(ph._element)

def _emu(v):
    return Emu(int(round(v)))

def add_rect(slide, left, top, width, height, fill_hex, line_hex=None, line_pt=0.75,
             shape=MSO_SHAPE.RECTANGLE, radius=None):
    sp = slide.shapes.add_shape(shape, _emu(left), _emu(top), _emu(width), _emu(height))
    if fill_hex is None:
        sp.fill.background()
    else:
        sp.fill.solid(); sp.fill.fore_color.rgb = RGBColor.from_string(fill_hex)
    if line_hex:
        sp.line.color.rgb = RGBColor.from_string(line_hex); sp.line.width = Pt(line_pt)
    else:
        sp.line.fill.background()
    sp.shadow.inherit = False
    if radius is not None:
        try: sp.adjustments[0] = radius
        except Exception: pass
    return sp

def _style_run(run, size, bold, italic, color, font="Aptos"):
    run.font.size = Pt(size); run.font.bold = bold; run.font.italic = italic
    run.font.color.rgb = RGBColor.from_string(color)
    run.font.name = font

def add_text(slide, text, left, top, width, height, size=10, bold=False,
             italic=False, color="333333", align=PP_ALIGN.LEFT, margin0=False,
             anchor=MSO_ANCHOR.TOP, wrap=True):
    tb = slide.shapes.add_textbox(_emu(left), _emu(top), _emu(width), _emu(height))
    tf = tb.text_frame; tf.word_wrap = wrap; tf.vertical_anchor = anchor
    if margin0:
        tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    p = tf.paragraphs[0]; p.alignment = align
    run = p.add_run(); run.text = text
    _style_run(run, size, bold, italic, color)
    return tb

def add_labeled_rect(slide, left, top, width, height, fill_hex, text,
                     size=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER,
                     anchor=MSO_ANCHOR.MIDDLE, line_hex=None, line_pt=0.75,
                     shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15):
    sp = add_rect(slide, left, top, width, height, fill_hex, line_hex, line_pt, shape, radius)
    tf = sp.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    p = tf.paragraphs[0]; p.alignment = align
    run = p.add_run(); run.text = text
    _style_run(run, size, bold, False, color)
    return sp

def make_bullet(paragraph, char="•", indent_in=0.18):
    pPr = paragraph._p.get_or_add_pPr()
    pPr.set('marL', str(int(Inches(indent_in))))
    pPr.set('indent', str(-int(Inches(indent_in))))
    for tag in ('a:buNone', 'a:buChar', 'a:buAutoNum'):
        for el in pPr.findall(qn(tag)):
            pPr.remove(el)
    pPr.append(pPr.makeelement(qn('a:buFont'), {'typeface': 'Arial'}))
    pPr.append(pPr.makeelement(qn('a:buChar'), {'char': char}))

def set_auto_number(paragraph, fmt="arabicPeriod", start_at=1,
                    marL=Inches(0.30), indent=Inches(0.30)):
    pPr = paragraph._p.get_or_add_pPr()
    for tag in ("a:buNone", "a:buChar", "a:buAutoNum", "a:buFont"):
        for el in pPr.findall(qn(tag)):
            pPr.remove(el)
    pPr.set("marL", str(int(marL)))
    pPr.set("indent", str(-int(indent)))
    buFont = pPr.makeelement(qn("a:buFont"), {"typeface": "+mj-lt"})
    buAuto = pPr.makeelement(qn("a:buAutoNum"), {"type": fmt})
    if start_at and start_at != 1:
        buAuto.set("startAt", str(start_at))
    pPr.insert_element_before(buAuto, "a:tabLst", "a:defRPr", "a:extLst")
    buAuto.addprevious(buFont)
    return paragraph

def bullet_block(slide, items, left, top, width, height, size=11, color="333333",
                 space_after=6, lead_bold=True):
    """items: list of str or (lead, rest) tuples; lead is bolded."""
    tb = slide.shapes.add_textbox(_emu(left), _emu(top), _emu(width), _emu(height))
    tf = tb.text_frame; tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        if isinstance(item, tuple):
            lead, rest = item
            r1 = p.add_run(); r1.text = lead
            _style_run(r1, size, lead_bold, False, NAVY)
            r2 = p.add_run(); r2.text = rest
            _style_run(r2, size, False, False, "333333")
        else:
            r = p.add_run(); r.text = item
            _style_run(r, size, False, False, color)
        make_bullet(p)
    return tb

def slide_header(prs, slide, title, tagline=None, tagline_w=None):
    """Set title + flush-left tagline per design system. Cap tagline_w on chip slides."""
    slide.placeholders[0].text = title
    for r in slide.placeholders[0].text_frame.paragraphs[0].runs:
        r.font.color.rgb = RGBColor.from_string(NAVY)
        r.font.bold = True
        r.font.size = Pt(26)
    if tagline:
        wbox = tagline_w if tagline_w is not None else (W - SUBTITLE_LEFT - Inches(0.3))
        tb = slide.shapes.add_textbox(SUBTITLE_LEFT, Inches(0.96), wbox, Inches(0.50))
        tf = tb.text_frame; tf.word_wrap = True; tf.margin_left = 0
        p = tf.paragraphs[0]
        run = p.add_run(); run.text = tagline
        _style_run(run, 14, True, True, TEAL)

def exec_link_chip(slide, num, label):
    """Small chip (top-right under header strip) linking a slide back to its exec-summary point."""
    cw = Inches(3.6); ch = Inches(0.30)
    left = W - Inches(0.35) - cw; top = Inches(0.98)
    chip = add_labeled_rect(slide, left, top, cw, ch, ICE,
                            f"Exec Summary {num}  ·  {label}",
                            size=9, bold=True, color=TEAL, radius=0.5,
                            line_hex=LIGHT, line_pt=0.75)
    return chip

def source_note(slide, text, top=None):
    # start right of the footer logo (logo occupies ~0-1.6" at bottom-left)
    if top is None: top = Inches(7.02)
    add_text(slide, text, Inches(1.80), top, W - Inches(1.80) - Inches(0.75), Inches(0.42),
             size=7.5, color=GTEXT)

def add_connector(slide, x1, y1, x2, y2, color=ACCENT, width_pt=2.5, dash=None):
    # PowerPoint requires integer EMU coordinates; float arithmetic upstream
    # (e.g. width/3) must never leak into the XML or the file needs "repair".
    x1, y1, x2, y2 = (Emu(int(round(v))) for v in (x1, y1, x2, y2))
    cn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x1, y1, x2, y2)
    cn.line.color.rgb = RGBColor.from_string(color)
    cn.line.width = Pt(width_pt)
    cn.shadow.inherit = False
    if dash:
        ln = cn.line._get_or_add_ln()
        d = ln.makeelement(qn('a:prstDash'), {'val': dash}); ln.append(d)
    return cn

def num_circle(slide, number, cx_in, cy_in, d=0.35, fill=ACCENT, size=14):
    dd = Inches(d)
    oval = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx_in)-dd//2, Inches(cy_in)-dd//2, dd, dd)
    oval.fill.solid(); oval.fill.fore_color.rgb = RGBColor.from_string(fill)
    oval.line.fill.background(); oval.shadow.inherit = False
    tf = oval.text_frame; tf.margin_left=0; tf.margin_right=0; tf.margin_top=0; tf.margin_bottom=0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    run = p.add_run(); run.text = str(number)
    _style_run(run, size, True, False, WHITE)
    return oval
