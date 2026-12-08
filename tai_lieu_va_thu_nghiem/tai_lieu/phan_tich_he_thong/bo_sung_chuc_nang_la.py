"""Insert leaf descriptions into a copy, preserving the existing chapter's content."""
import ast
import html
import zipfile
from pathlib import Path

from lxml import etree as ET

from mo_ta_chuc_nang_la import LEAF_SPECS, description_blocks

OUT = Path(__file__).resolve().parent
BASE = "Chuong_Phan_tich_he_thong_ChainageTag"
RESULT = BASE + "_Bo_sung_chuc_nang_la"
ANCHOR = "1.4. Biểu đồ luồng dữ liệu các mức"
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": W}


def main():
    source = ast.parse((OUT / "tao_chuong_phan_tich.py").read_text(encoding="utf-8"))
    groups = next(ast.literal_eval(node.value) for node in source.body
                  if isinstance(node, ast.Assign)
                  and any(isinstance(t, ast.Name) and t.id == "GROUPS" for t in node.targets))
    blocks = description_blocks(groups)

    with zipfile.ZipFile(OUT / (BASE + ".docx")) as original:
        root = ET.fromstring(original.read("word/document.xml"))
        body = root.find("w:body", NS)
        existing = [ET.tostring(child) for child in body]
        matches = [p for p in body.findall("w:p", NS)
                   if "".join(p.itertext()) == ANCHOR]
        assert len(matches) == 1, "Expected one section 1.4"
        anchor = matches[0]
        insertion_index = body.index(anchor)
        for block in blocks:
            paragraph = ET.Element(f"{{{W}}}p")
            properties = ET.SubElement(paragraph, f"{{{W}}}pPr")
            text = block[-1]
            if block[0] == "heading":
                style = ET.SubElement(properties, f"{{{W}}}pStyle")
                style.set(f"{{{W}}}val", "Heading3")
            if block[0] == "heading" or text.startswith("Chức năng "):
                ET.SubElement(properties, f"{{{W}}}keepNext")
            ET.SubElement(properties, f"{{{W}}}keepLines")
            label, separator, remainder = text.partition(": ")
            parts = [(text, text.startswith("Chức năng "))]
            if label in ("Mục đích", "Đầu vào", "Xử lý", "Đầu ra") and separator:
                parts = [(label + separator, True), (remainder, False)]
            for value, bold in parts:
                run = ET.SubElement(paragraph, f"{{{W}}}r")
                if bold:
                    ET.SubElement(ET.SubElement(run, f"{{{W}}}rPr"), f"{{{W}}}b")
                element = ET.SubElement(run, f"{{{W}}}t")
                element.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
                element.text = value
            anchor.addprevious(paragraph)

        preserved = list(body)[:insertion_index] + list(body)[insertion_index + len(blocks):]
        assert [ET.tostring(child) for child in preserved] == existing
        docxml = ET.tostring(root, encoding="UTF-8", xml_declaration=True)
        with zipfile.ZipFile(OUT / (RESULT + ".docx"), "w", zipfile.ZIP_DEFLATED) as updated:
            for entry in original.infolist():
                updated.writestr(entry, docxml if entry.filename == "word/document.xml"
                                 else original.read(entry.filename))

    original_html = (OUT / (BASE + ".html")).read_text(encoding="utf-8")
    anchor_html = "<h2>" + ANCHOR + "</h2>"
    assert original_html.count(anchor_html) == 1
    fragments, markdown = [], ["# Mô tả các chức năng lá của hệ thống ChainageTag"]
    for block in blocks:
        text = block[-1]
        tag = "h3" if block[0] == "heading" else "p"
        escaped = html.escape(text)
        if text.startswith("Chức năng "):
            escaped = "<strong>" + escaped + "</strong>"
        fragments.append(f"<{tag}>{escaped}</{tag}>")
        markdown.append(("## " if block[0] == "heading" else "") + text)
    insertion = "\n".join(fragments) + "\n"
    revised_html = original_html.replace(anchor_html, insertion + anchor_html)
    assert revised_html.replace(insertion, "", 1) == original_html
    (OUT / (RESULT + ".html")).write_text(revised_html, encoding="utf-8")
    (OUT / "Mo_ta_chuc_nang_la.md").write_text("\n\n".join(markdown) + "\n", encoding="utf-8")

    with zipfile.ZipFile(OUT / (RESULT + ".docx")) as updated, zipfile.ZipFile(OUT / (BASE + ".docx")) as original:
        assert updated.testzip() is None
        assert updated.namelist() == original.namelist()
        for name in updated.namelist():
            if name != "word/document.xml":
                assert updated.read(name) == original.read(name), name
        paragraphs = ET.fromstring(updated.read("word/document.xml")).findall("w:body/w:p", NS)
        texts = ["".join(p.itertext()) for p in paragraphs]
        for _, children in groups.values():
            for code, name in children.items():
                assert texts.count(f"Chức năng {code}. {name}") == 1
        for label in ("Mục đích", "Đầu vào", "Xử lý", "Đầu ra"):
            assert sum(t.startswith(label + ": ") for t in texts) == len(LEAF_SPECS)
    print(f"Added {len(LEAF_SPECS)} leaf descriptions in 5 groups. Original content and all embedded images preserved.")
    print(OUT / (RESULT + ".docx"))


if __name__ == "__main__":
    main()
