"""Create the pandoc reference document (fonts / spacing) used to build Final_Manuscript.docx."""
import docx
from docx.shared import Pt, RGBColor
from docx.oxml import OxmlElement
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
d = docx.Document("reference_default.docx")
by = {s.name: s for s in d.styles}

def font(s, size=None, bold=None, italic=None):
    s.font.name = "Times New Roman"
    if size: s.font.size = Pt(size)
    if bold is not None: s.font.bold = bold
    if italic is not None: s.font.italic = italic
    s.font.color.rgb = RGBColor(0, 0, 0)
    rpr = s.element.get_or_add_rPr()
    rf = rpr.find(W + "rFonts")
    if rf is None:
        rf = OxmlElement("w:rFonts"); rpr.append(rf)
    for a in list(rf.attrib):
        del rf.attrib[a]
    for a in ("ascii", "hAnsi", "cs", "eastAsia"):
        rf.set(W + a, "Times New Roman")

for nm in ("Normal", "Body Text", "First Paragraph", "Compact", "Block Text", "Abstract", "Bibliography", "Footnote Text"):
    font(by[nm], 11)
for nm in ("Body Text", "First Paragraph", "Abstract"):
    by[nm].paragraph_format.line_spacing = 1.5
    by[nm].paragraph_format.space_after = Pt(6)
by["Compact"].paragraph_format.space_after = Pt(0)
by["Bibliography"].paragraph_format.left_indent = Pt(18)
by["Bibliography"].paragraph_format.first_line_indent = Pt(-18)
by["Bibliography"].paragraph_format.space_after = Pt(4)
for nm, sz in (("Title", 16), ("Heading 1", 14), ("Heading 2", 12), ("Heading 3", 11), ("Abstract Title", 12), ("Subtitle", 12), ("Author", 11), ("Date", 11)):
    font(by[nm], sz, bold=nm.startswith(("Title", "Heading", "Abstract")))
for nm in ("Table Caption", "Image Caption", "Caption"):
    font(by[nm], 10, italic=False)
font(by["Table"], 9)
font(by["Compact"], 8)
from docx.shared import Cm
for sec in d.sections:
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Cm(2.54)
d.save("reference.docx")
print("reference.docx written")
