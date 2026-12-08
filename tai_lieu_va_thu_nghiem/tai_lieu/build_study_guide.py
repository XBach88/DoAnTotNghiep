"""Build the offline study guide: python -B build_study_guide.py.

Requires Python-Markdown, already available in the project's Anaconda environment.
The Markdown document is the source of truth; this script writes only its HTML copy.
"""

from html import escape
from pathlib import Path

import markdown


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "GIAO_TRINH_LAM_CHU_CHAINAGETAG.md"
DESTINATION = SOURCE.with_suffix(".html")

STYLE = """
:root { --ink:#183047; --muted:#536778; --accent:#116c7c; --line:#dce5eb; }
* { box-sizing:border-box; }
html { scroll-behavior:smooth; scroll-padding-top:28px; }
body { margin:0; color:var(--ink); background:#edf2f6; font:17px/1.8 "Segoe UI",Arial,sans-serif; }
a { color:#076c88; text-underline-offset:3px; }
.shell { max-width:1500px; margin:0 auto; display:grid; grid-template-columns:310px minmax(0,1fr); }
.sidebar { position:sticky; top:0; height:100vh; overflow:auto; padding:28px 20px; border-right:1px solid var(--line); background:#f8fafc; }
.brand { color:var(--accent); font-size:14px; font-weight:800; letter-spacing:1.8px; }
.sidebar p { font-size:14px; color:var(--muted); }
.sidebar details { border-bottom:1px solid var(--line); padding:7px 0; }
.sidebar summary { cursor:pointer; font-size:14px; line-height:1.6; font-weight:600; }
.sidebar ul { list-style:none; padding:0 0 0 12px; margin:8px 0; }
.sidebar li { margin:2px 0; }
.sidebar a { display:block; padding:5px 8px; border-radius:7px; text-decoration:none; font-size:13px; line-height:1.55; color:#355269; }
.sidebar a:hover,.sidebar a.active { background:#dceef1; color:#075565; }
button { border:1px solid #b5ccd3; background:#fff; color:var(--accent); padding:9px 13px; border-radius:7px; cursor:pointer; font:600 14px "Segoe UI",sans-serif; }
button:hover { background:#e5f2f4; }
a:focus-visible,button:focus-visible,summary:focus-visible { outline:3px solid var(--accent); outline-offset:3px; }
main { min-width:0; background:#fff; padding:46px clamp(24px,4vw,70px) 80px; }
h1,h2,h3 { line-height:1.35; color:#11334b; }
h1 { font-size:clamp(30px,3.3vw,46px); letter-spacing:-1px; margin:0 0 22px; }
h2 { font-size:29px; border-top:2px solid var(--line); padding-top:34px; margin-top:65px; }
h3 { font-size:21px; margin-top:38px; }
p { margin:16px 0; }
li { margin:7px 0; }
strong { color:#123c53; }
pre { background:#102737; color:#e9f5fa; padding:20px; border-radius:10px; overflow:auto; font:14px/1.7 Consolas,"Courier New",monospace; }
code { font-family:Consolas,"Courier New",monospace; font-size:.88em; background:#edf3f7; color:#185568; padding:2px 5px; border-radius:4px; overflow-wrap:anywhere; }
pre code { color:inherit; background:none; padding:0; overflow-wrap:normal; }
.table-wrap { overflow-x:auto; margin:22px 0; border:1px solid var(--line); border-radius:8px; }
table { width:100%; border-collapse:collapse; font-size:15px; line-height:1.65; }
th,td { text-align:left; vertical-align:top; padding:12px 14px; border-bottom:1px solid var(--line); }
th { background:#e7f1f4; color:#16475a; }
tr:last-child td { border-bottom:0; }
tr:nth-child(even) td { background:#f7fafc; }
footer { border-top:1px solid var(--line); margin-top:50px; padding-top:18px; color:var(--muted); font-size:13px; }
#top-link { position:fixed; bottom:18px; right:20px; background:#116c7c; color:white; padding:9px 15px; border-radius:24px; text-decoration:none; font-size:14px; box-shadow:0 3px 16px #0002; }
@media(max-width:1050px) { .shell { grid-template-columns:250px minmax(0,1fr); } .sidebar { padding:24px 12px; } main { padding:35px 25px; } }
@media(max-width:760px) { .shell { display:block; } .sidebar { position:relative; height:auto; max-height:420px; border-bottom:1px solid var(--line); } main { padding:28px 20px 60px; } body { font-size:16px; } h2 { font-size:25px; } }
@media(prefers-reduced-motion:reduce) { html { scroll-behavior:auto; } }
@media print { @page { size:A4; margin:17mm; } body { background:white; font-size:10.5pt; line-height:1.55; } .shell { display:block; } .sidebar,#top-link { display:none; } main { padding:0; } h1 { font-size:25pt; } h2 { font-size:18pt; break-before:page; margin-top:0; padding-top:0; border:0; } h3 { font-size:13pt; } h1,h2,h3 { break-after:avoid; } pre { white-space:pre-wrap; overflow-wrap:anywhere; color:#132e41; background:#f2f5f7; font-size:9pt; border:1px solid #ddd; } table { font-size:9pt; } th,td { padding:6px; } tr { break-inside:avoid; } .table-wrap { overflow:visible; } a { color:inherit; } }
"""


def navigation(tokens):
    groups = []
    for chapter in tokens:
        links = [f'<li><a href="#{escape(chapter["id"])}">Đầu chương</a></li>']
        for lesson in chapter["children"]:
            links.append(
                f'<li><a href="#{escape(lesson["id"])}">{escape(lesson["name"])}</a></li>'
            )
        expanded = " open" if not groups else ""
        groups.append(
            f'<details{expanded}><summary>{escape(chapter["name"])}</summary>'
            f'<ul>{"".join(links)}</ul></details>'
        )
    return "\n".join(groups)


def main():
    converter = markdown.Markdown(
        extensions=["tables", "fenced_code", "toc", "sane_lists"],
        extension_configs={"toc": {"toc_depth": "2-3"}},
    )
    source = SOURCE.read_text(encoding="utf-8").replace("[TOC]", "")
    body = converter.convert(source)
    body = body.replace("<table>", '<div class="table-wrap"><table>')
    body = body.replace("</table>", "</table></div>")
    toc = navigation(converter.toc_tokens)
    count = len(converter.toc_tokens)
    document = f'''<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Giải thích ChainageTag từ đầu: khái niệm, ví dụ từng bước, Python, OCR và bài tập có đáp án.">
<title>Từ con số 0 đến làm chủ ChainageTag</title>
<style>{STYLE}</style>
</head>
<body id="dau-trang">
<div class="shell">
<aside class="sidebar" aria-label="Mục lục">
<div class="brand">CHAINAGETAG · TỰ HỌC</div>
<p>{count} chương (0–22) · Ví dụ từng bước<br>Mở tên chương để chọn bài nhỏ.<br>Ctrl+F để tìm từ hoặc tên hàm.</p>
<button type="button" onclick="window.print()">In / Lưu PDF</button>
<p><strong>Mục lục</strong></p>
<nav class="toc" aria-label="Chương và bài học">{toc}</nav>
</aside>
<main>{body}
<footer>Bản giải thích mở rộng ngày 26/10/2026. Ví dụ minh họa không phải số đo OCR mới. Các bài cải tiến trong tài liệu chưa tự thay đổi chương trình.</footer>
</main>
</div>
<a id="top-link" href="#dau-trang">↑ Đầu trang</a>
</body>
</html>
'''
    DESTINATION.write_text(document, encoding="utf-8")
    print(f"Built {count} chapters; {len(document):,} characters.")


if __name__ == "__main__":
    main()
