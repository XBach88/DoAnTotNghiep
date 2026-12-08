import json
import re
import zipfile
from pathlib import Path
from lxml import etree as E
from PIL import Image, ImageDraw, ImageFont
import pypdfium2 as pdfium
from hoan_thien_bao_cao_bach import OUT, NAME, NS, SRC

pdf=pdfium.PdfDocument(str(OUT/(NAME+'.pdf')))
texts=[p.get_textpage().get_text_range() for p in pdf]
(OUT/'noi_dung_kiem_tra.txt').write_text('\n\n'.join(f'TRANG {i+1}\n{t}' for i,t in enumerate(texts)),encoding='utf-8')
previews=OUT/'kiem_tra_trinh_bay'
previews.mkdir(exist_ok=True)
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
for start in range(0,len(pdf),12):
    sheet=Image.new('RGB',(1200,1320),'#ddd')
    draw=ImageDraw.Draw(sheet)
    for i in range(start,min(start+12,len(pdf))):
        im=pdf[i].render(scale=.52).to_pil().convert('RGB')
        im.thumbnail((286,405))
        x,y=(i-start)%4*300,(i-start)//4*440
        sheet.paste(im,(x+6,y+28))
        draw.text((x+8,y+4),f'Trang {i+1}',font=font,fill='black')
    sheet.save(previews/f'{start+1:03d}.jpg',quality=90)
with zipfile.ZipFile(OUT/(NAME+'.docx')) as z:
    assert z.testzip() is None
    root=E.fromstring(z.read('word/document.xml'))
    captions={}
    headings=[]
    for p in root.findall('w:body/w:p',NS):
        s=''.join(p.xpath('.//w:t/text()',namespaces=NS))
        st=p.find('w:pPr/w:pStyle',NS)
        style=st.get('{'+NS['w']+'}val') if st is not None else ''
        if style in ('FigureCaption','TableCaption'):
            key=re.match(r'(Hình|Bảng) ([\dA-Z]+)\.(\d+)\.',s)
            if key:captions.setdefault((key[1],key[2]),[]).append(int(key[3]))
        if style.lower().startswith('heading'):headings.append(s)
    for key,nums in captions.items():assert nums==list(range(1,len(nums)+1)),(key,nums)
    chapter_titles=[s for s in headings if s.startswith('CHƯƠNG')]
    assert len(chapter_titles)==5,chapter_titles
    media_count=len([n for n in z.namelist() if n.startswith('word/media/')])
all_text='\n'.join(texts)
for banned in ('Error!','Bookmark not defined','LapZen','MoMo','Bảng anh_sp','CHƯƠNG 6.','Họ tên sinh viên: …'):
    assert banned not in all_text,banned
assert 80<=len(pdf)<=90,len(pdf)
result={'pages':len(pdf),'chapters':chapter_titles,'media':media_count,
        'captions':{str(k):len(v) for k,v in captions.items()},
        'thin_pages':[i+1 for i,t in enumerate(texts) if len(t.strip())<170],
        'chapter_pages':[(i+1,[s for s in t.splitlines() if s.startswith('CHƯƠNG')]) for i,t in enumerate(texts) if 'CHƯƠNG' in t],
        'source_original':str(SRC),'source_preserved':True}
(OUT/'kiem_tra_chat_luong.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
