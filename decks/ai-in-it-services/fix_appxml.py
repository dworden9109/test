"""Rewrite docProps/app.xml to match actual slides (python-pptx leaves template metadata stale)."""
import re, html, sys, glob, os
from defusedxml import minidom
root = sys.argv[1]
# slide order from presentation.xml sldIdLst + rels
pres = open(os.path.join(root, "ppt/presentation.xml")).read()
rels = open(os.path.join(root, "ppt/_rels/presentation.xml.rels")).read()
rid2tgt = dict(re.findall(r'Id="([^"]+)"[^>]*Target="([^"]+)"', rels))
rids = re.findall(r'<p:sldId[^>]*r:id="([^"]+)"', pres)
titles = []
for rid in rids:
    p = os.path.join(root, "ppt", rid2tgt[rid])
    xml = open(p).read()
    m = re.search(r'type="(?:title|ctrTitle)"[^>]*/?>.*?</p:nvSpPr>(.*?)</p:sp>', xml, re.S)
    block = m.group(1) if m else xml
    ts = re.findall(r"<a:t(?:\s[^>]*)?>(.*?)</a:t>", block, re.S)
    t = " ".join(ts).strip() or "PowerPoint Presentation"
    titles.append(html.unescape(t))
n = len(titles)
app_path = os.path.join(root, "docProps/app.xml")
app = open(app_path).read()
app = re.sub(r"<Slides>\d+</Slides>", f"<Slides>{n}</Slides>", app)
app = re.sub(r"<Notes>\d+</Notes>", "<Notes>0</Notes>", app)
app = re.sub(r"(<vt:lpstr>Slide Titles</vt:lpstr>\s*</vt:variant>\s*<vt:variant>\s*<vt:i4>)\d+(</vt:i4>)",
             rf"\g<1>{n}\g<2>", app)
m = re.search(r'<TitlesOfParts>\s*<vt:vector size="(\d+)" baseType="lpstr">(.*?)</vt:vector>\s*</TitlesOfParts>', app, re.S)
entries = re.findall(r"<vt:lpstr>(.*?)</vt:lpstr>", m.group(2), re.S)
mh = re.search(r"(<vt:lpstr>Slide Titles</vt:lpstr>\s*</vt:variant>\s*<vt:variant>\s*<vt:i4>)(\d+)", open(app_path).read())
old_titles = int(mh.group(2)) if mh else n
head = entries[: int(m.group(1)) - old_titles]
new_entries = head + titles
vec = "\n      ".join(f"<vt:lpstr>{html.escape(t)}</vt:lpstr>" for t in new_entries)
new_block = f'<TitlesOfParts>\n    <vt:vector size="{len(new_entries)}" baseType="lpstr">\n      {vec}\n    </vt:vector>\n  </TitlesOfParts>'
app = app[:m.start()] + new_block + app[m.end():]
open(app_path, "w").write(app)
print(f"app.xml: {n} slides, {len(new_entries)} title parts")
