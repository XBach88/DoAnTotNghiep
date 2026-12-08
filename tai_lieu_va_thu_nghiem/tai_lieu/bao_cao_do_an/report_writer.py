"""Small OOXML writer matching the supplied KHMT report formatting guide."""
import html
import zipfile
from collections import defaultdict
from pathlib import Path
from lxml import etree as E
from PIL import Image

NS = dict(w="http://schemas.openxmlformats.org/wordprocessingml/2006/main",
          r="http://schemas.openxmlformats.org/officeDocument/2006/relationships",
          a="http://schemas.openxmlformats.org/drawingml/2006/main",
          wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
          pic="http://schemas.openxmlformats.org/drawingml/2006/picture")


def node(parent, tag, attrs=None, text=None):
    prefix, name = tag.split(":")
    element = E.SubElement(parent, "{" + NS[prefix] + "}" + name)
    for key, value in (attrs or {}).items():
        if ":" in key:
            p, n = key.split(":")
            key = "{" + NS[p] + "}" + n
        element.set(key, str(value))
    element.text = text
    return element


class Report:
    def __init__(self, out):
        self.out = Path(out)
        self.root = E.Element("{" + NS["w"] + "}document", nsmap=NS)
        self.body = node(self.root, "w:body")
        self.chapter_number = "1"
        self.counts = defaultdict(int)
        self.media = []
        self.markdown = []
        self.html = []
        self.manifest = []

    def paragraph(self, text="", style=None, bold=False, italic=False, keep=False, parent=None, record=True):
        parent = self.body if parent is None else parent
        p = node(parent, "w:p")
        prop = node(p, "w:pPr")
        if style:
            node(prop, "w:pStyle", {"w:val": style})
        if keep:
            node(prop, "w:keepNext")
        if text.startswith("Chức năng ") and len(text) < 100:
            bold, keep = True, True
            node(prop, "w:keepNext")
        parts = [(text, bold)]
        label, sep, rest = text.partition(": ")
        if label in ("Mục đích", "Đầu vào", "Xử lý", "Đầu ra") and sep:
            parts = [(label + sep, True), (rest, bold)]
        for value, weight in parts:
            r = node(p, "w:r")
            rp = node(r, "w:rPr")
            if weight:
                node(rp, "w:b")
            if italic:
                node(rp, "w:i")
            for i, line in enumerate(str(value).splitlines() or [""]):
                if i:
                    node(r, "w:br")
                t = node(r, "w:t", text=line)
                t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
        if record:
            self.markdown.append(text)
            self.html.append("<p>" + html.escape(text).replace("\n", "<br>") + "</p>")
        return p

    p = paragraph

    def heading(self, level, text):
        self.paragraph(text, "Heading" + str(level), record=False)
        self.markdown.append("#" * level + " " + text)
        self.html.append(f"<h{level}>{html.escape(text)}</h{level}>")
        self.manifest.append(dict(kind="heading", level=level, text=text))

    h = heading

    def chapter(self, number, title):
        self.chapter_number = str(number)
        self.h(1, f"CHƯƠNG {number}. {title.upper()}")

    def table(self, title, headers, rows, widths=None):
        key = (self.chapter_number, "table")
        self.counts[key] += 1
        caption = f"Bảng {self.chapter_number}.{self.counts[key]}. {title}"
        self.paragraph(caption, "TableCaption", keep=True, record=False)
        self.markdown.append(caption)
        self.html.append("<p class='caption'>" + html.escape(caption) + "</p>")
        table = node(self.body, "w:tbl")
        prop = node(table, "w:tblPr")
        node(prop, "w:tblW", {"w:w": 9071, "w:type": "dxa"})
        node(prop, "w:tblLayout", {"w:type": "fixed"})
        borders = node(prop, "w:tblBorders")
        for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
            node(borders, "w:" + side, {"w:val": "single", "w:sz": 4, "w:color": "666666"})
        margins = node(prop, "w:tblCellMar")
        for side in ("top", "bottom", "left", "right"):
            node(margins, "w:" + side, {"w:w": 60, "w:type": "dxa"})
        if widths is None:
            widths = {2: [0.30, 0.70], 3: [0.22, 0.35, 0.43],
                      4: [0.20, 0.15, 0.30, 0.35], 5: [0.24, 0.19, 0.19, 0.19, 0.19]}.get(len(headers))
        widths = widths or [1 / len(headers)] * len(headers)
        widths = [int(w * 9071 / sum(widths)) for w in widths]
        grid = node(table, "w:tblGrid")
        for width in widths:
            node(grid, "w:gridCol", {"w:w": width})
        html_rows = []
        for idx, values in enumerate([headers] + list(rows)):
            tr = node(table, "w:tr")
            trp = node(tr, "w:trPr")
            node(trp, "w:cantSplit")
            if idx == 0:
                node(trp, "w:tblHeader")
            cells = []
            for column, value in enumerate(values):
                tc = node(tr, "w:tc")
                tcp = node(tc, "w:tcPr")
                node(tcp, "w:tcW", {"w:w": widths[column], "w:type": "dxa"})
                if idx == 0:
                    node(tcp, "w:shd", {"w:fill": "EEEEEE"})
                self.paragraph(str(value), "TableText", bold=idx == 0, parent=tc, record=False)
                tag = "th" if idx == 0 else "td"
                cells.append(f"<{tag}>" + html.escape(str(value)).replace("\n", "<br>") + f"</{tag}>")
            html_rows.append("<tr>" + "".join(cells) + "</tr>")
        self.html.append("<table>" + "".join(html_rows) + "</table>")
        self.markdown.extend(["| " + " | ".join(str(v).replace("\n", "<br>") for v in headers) + " |",
                              "| " + " | ".join("---" for _ in headers) + " |"] +
                             ["| " + " | ".join(str(v).replace("\n", "<br>") for v in row) + " |" for row in rows])
        self.manifest.append(dict(kind="table", text=caption, rows=len(rows)))
        self.paragraph("", "Spacer", record=False)

    def figure(self, path, title, note="", max_height=7.4):
        path = Path(path)
        key = (self.chapter_number, "figure")
        self.counts[key] += 1
        caption = f"Hình {self.chapter_number}.{self.counts[key]}. {title}"
        with Image.open(path) as im:
            width, height = im.size
        scale = min(6.299 / width, max_height / height)
        cx, cy = int(width * scale * 914400), int(height * scale * 914400)
        p = node(self.body, "w:p")
        prop = node(p, "w:pPr")
        node(prop, "w:jc", {"w:val": "center"})
        node(prop, "w:keepNext")
        node(prop, "w:spacing", {"w:line": 240, "w:lineRule": "auto", "w:after": 0})
        inline = node(node(node(p, "w:r"), "w:drawing"), "wp:inline", {"distT": 0, "distB": 0, "distL": 0, "distR": 0})
        node(inline, "wp:extent", {"cx": cx, "cy": cy})
        number = len(self.media) + 1
        node(inline, "wp:docPr", {"id": number, "name": path.stem, "descr": caption})
        gd = node(node(inline, "a:graphic"), "a:graphicData", {"uri": NS["pic"]})
        pic = node(gd, "pic:pic")
        nv = node(pic, "pic:nvPicPr")
        node(nv, "pic:cNvPr", {"id": 0, "name": path.name})
        node(nv, "pic:cNvPicPr")
        fill = node(pic, "pic:blipFill")
        rid = f"rIdImage{number}"
        node(fill, "a:blip", {"r:embed": rid})
        node(node(fill, "a:stretch"), "a:fillRect")
        sp = node(pic, "pic:spPr")
        transform = node(sp, "a:xfrm")
        node(transform, "a:off", {"x": 0, "y": 0})
        node(transform, "a:ext", {"cx": cx, "cy": cy})
        node(node(sp, "a:prstGeom", {"prst": "rect"}), "a:avLst")
        self.media.append((rid, f"image{number}{path.suffix}", path))
        self.paragraph(caption, "FigureCaption", record=False)
        if note:
            self.paragraph(note, "Note")
        relative = path.relative_to(self.out).as_posix() if path.is_relative_to(self.out) else path.as_posix()
        self.markdown.append(f"![{caption}]({relative})")
        self.html.append(f'<figure><img src="{html.escape(relative)}"><figcaption>{html.escape(caption)}</figcaption></figure>')
        self.manifest.append(dict(kind="figure", text=caption, file=str(path)))

    def code(self, text):
        for line in text.splitlines():
            self.paragraph(line, "Code", record=False)
        self.markdown.append("```sql\n" + text + "\n```")
        self.html.append("<pre>" + html.escape(text) + "</pre>")

    def save(self, name):
        section = node(self.body, "w:sectPr")
        node(section, "w:headerReference", {"w:type": "default", "r:id": "rIdHeader"})
        node(section, "w:footerReference", {"w:type": "default", "r:id": "rIdFooter"})
        node(section, "w:pgSz", {"w:w": 11906, "w:h": 16838})
        node(section, "w:pgMar", {"w:left": 1701, "w:right": 1134, "w:top": 1134, "w:bottom": 1134,
                                  "w:header": 567, "w:footer": 567})
        styles = E.Element("{" + NS["w"] + "}styles", nsmap={"w": NS["w"]})
        defaults = node(styles, "w:docDefaults")
        rp = node(node(defaults, "w:rPrDefault"), "w:rPr")
        node(rp, "w:rFonts", {"w:ascii": "Times New Roman", "w:hAnsi": "Times New Roman", "w:eastAsia": "Times New Roman"})
        node(rp, "w:sz", {"w:val": 26})
        node(rp, "w:lang", {"w:val": "vi-VN"})
        pp = node(node(defaults, "w:pPrDefault"), "w:pPr")
        node(pp, "w:spacing", {"w:line": 360, "w:lineRule": "exact", "w:after": 60})
        node(pp, "w:jc", {"w:val": "both"})
        node(pp, "w:widowControl")
        definitions = [("Normal", 26, False, False, None),
                       ("Heading1", 28, True, False, 0), ("Heading2", 26, True, False, 1),
                       ("Heading3", 26, True, True, 2), ("Heading4", 26, False, True, 3),
                       ("TableText", 26, False, False, None), ("TableCaption", 26, True, False, None),
                       ("FigureCaption", 26, False, True, None), ("Note", 26, False, True, None),
                       ("Code", 26, False, False, None), ("HeaderFooter", 22, False, False, None),
                       ("Spacer", 4, False, False, None)]
        for sid, size, bold, italic, outline in definitions:
            style = node(styles, "w:style", {"w:type": "paragraph", "w:styleId": sid})
            node(style, "w:name", {"w:val": sid.lower() if sid.startswith("Heading") else sid})
            if sid != "Normal":
                node(style, "w:basedOn", {"w:val": "Normal"})
            else:
                style.set("{" + NS["w"] + "}default", "1")
            props = node(style, "w:pPr")
            if outline is not None:
                node(props, "w:outlineLvl", {"w:val": outline})
                node(props, "w:keepNext")
                node(props, "w:keepLines")
                node(props, "w:spacing", {"w:before": 200, "w:after": 120})
                node(props, "w:jc", {"w:val": "center" if sid == "Heading1" else "left"})
            if sid == "Heading1":
                node(props, "w:pageBreakBefore")
            if sid in ("TableText", "Code", "HeaderFooter"):
                node(props, "w:jc", {"w:val": "left"})
                node(props, "w:spacing", {"w:after": 0})
            if sid in ("FigureCaption", "TableCaption"):
                node(props, "w:jc", {"w:val": "center"})
            if sid == "Spacer":
                node(props, "w:spacing", {"w:line": 60, "w:lineRule": "exact", "w:after": 0})
            run = node(style, "w:rPr")
            node(run, "w:sz", {"w:val": size})
            if bold:
                node(run, "w:b")
            if italic:
                node(run, "w:i")

        header = E.Element("{" + NS["w"] + "}hdr", nsmap={"w": NS["w"]})
        self.paragraph("Đồ án Khoa học máy tính", "HeaderFooter", parent=header, record=False)
        footer = E.Element("{" + NS["w"] + "}ftr", nsmap={"w": NS["w"]})
        fp = self.paragraph("Họ tên sinh viên: … – Lớp: …", "HeaderFooter", parent=footer, record=False)
        tabs = node(fp.find("w:pPr", NS), "w:tabs")
        node(tabs, "w:tab", {"w:val": "right", "w:pos": 9071})
        node(node(fp, "w:r"), "w:tab")
        field = node(fp, "w:fldSimple", {"w:instr": " PAGE "})
        node(node(field, "w:r"), "w:t", text="1")
        relns = "http://schemas.openxmlformats.org/package/2006/relationships"
        rels = E.Element("Relationships", nsmap={None: relns})
        for rid, typ, target in [("rIdStyles", "styles", "styles.xml"), ("rIdHeader", "header", "header1.xml"),
                                  ("rIdFooter", "footer", "footer1.xml")] + [(rid, "image", "media/" + n) for rid, n, _ in self.media]:
            E.SubElement(rels, "Relationship", Id=rid, Type=NS["r"] + "/" + typ, Target=target)
        ct_ns = "http://schemas.openxmlformats.org/package/2006/content-types"
        ct = E.Element("Types", nsmap={None: ct_ns})
        for ext, content in [("xml", "application/xml"), ("rels", "application/vnd.openxmlformats-package.relationships+xml"),
                             ("png", "image/png"), ("jpg", "image/jpeg")]:
            E.SubElement(ct, "Default", Extension=ext, ContentType=content)
        for part, suffix in [("document", "document.main"), ("styles", "styles"), ("header1", "header"), ("footer1", "footer")]:
            E.SubElement(ct, "Override", PartName="/word/" + part + ".xml",
                         ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml." + suffix + "+xml")
        xml = lambda elem: E.tostring(elem, encoding="UTF-8", xml_declaration=True, standalone=True)
        with zipfile.ZipFile(self.out / (name + ".docx"), "w", zipfile.ZIP_DEFLATED) as archive:
            archive.writestr("[Content_Types].xml", xml(ct))
            archive.writestr("_rels/.rels", f'<Relationships xmlns="{relns}"><Relationship Id="rId1" Type="{NS["r"]}/officeDocument" Target="word/document.xml"/></Relationships>')
            for part, tree in [("document", self.root), ("styles", styles), ("header1", header), ("footer1", footer)]:
                archive.writestr("word/" + part + ".xml", xml(tree))
            archive.writestr("word/_rels/document.xml.rels", xml(rels))
            for _, filename, path in self.media:
                archive.write(path, "word/media/" + filename)
        (self.out / (name + ".md")).write_text("\n\n".join(self.markdown), encoding="utf-8")
        css = '@page{size:A4;margin:2cm 2cm 2cm 3cm}body{font-family:"Times New Roman";font-size:13pt;line-height:18pt;max-width:16cm;margin:auto;color:#111}h1{font-size:14pt;text-align:center;break-before:page}h2,h3,h4{font-size:13pt}h3{font-style:italic}h4{font-weight:normal;font-style:italic}p{text-align:justify}table{border-collapse:collapse;width:100%;margin-bottom:12pt}th,td{border:1px solid #666;padding:4pt;vertical-align:top;overflow-wrap:anywhere}th{background:#eee}img{max-width:100%;max-height:20cm;object-fit:contain}figure{text-align:center;margin:12pt 0}figcaption{font-style:italic}.caption{text-align:center;font-weight:bold}pre{white-space:pre-wrap;font-family:inherit}'
        (self.out / (name + ".html")).write_text('<!doctype html><html lang="vi"><meta charset="utf-8"><title>Báo cáo đồ án ChainageTag</title><style>' + css + '</style><body>' + "\n".join(self.html) + '</body></html>', encoding="utf-8")
        import json
        (self.out / "danh_muc_noi_dung.json").write_text(json.dumps(self.manifest, ensure_ascii=False, indent=2), encoding="utf-8")
