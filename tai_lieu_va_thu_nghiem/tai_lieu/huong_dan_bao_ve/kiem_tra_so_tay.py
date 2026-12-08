"""Kiểm tra PDF, độ phủ dòng mã và tính nguyên vẹn nguồn; tạo ảnh xem bố cục."""
from pathlib import Path
from html import unescape
import hashlib
import json
import re

import pypdfium2 as pdfium
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
NAME = 'SO_TAY_HIEU_CHUONG_TRINH_VA_BAO_VE_CHAINAGETAG'


def main():
    manifest = json.loads((OUT/'manifest_nguon.json').read_text(encoding='utf-8'))
    html = (OUT/(NAME+'.html')).read_text(encoding='utf-8')
    for number, item in enumerate(manifest['source_files'],1):
        path = ROOT/item['path']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == item['sha256'], str(path)
        ids = re.findall(r'id="file-'+str(number)+r'-L(\d+)"', html)
        assert list(map(int,ids)) == list(range(1,item['lines']+1)), item['path']
    assert hashlib.sha256((ROOT/'chuong_trinh/data/chainagetag.sqlite3').read_bytes()).hexdigest() == manifest['database']['sha256']
    doc = pdfium.PdfDocument(str(OUT/(NAME+'.pdf')))
    texts=[]
    for page in doc:
        tp=page.get_textpage()
        texts.append(tp.get_text_range())
        tp.close()
        page.close()
    alltext='\n'.join(texts)
    for term in ['SQLite','OCRSession','ProjectStore','_rename_all','PRAGMA','Đổi tên nhanh','6.6.', '9.5.', str(manifest['questions'])]:
        assert term in alltext, term
    assert str(manifest['total_lines']) in alltext or format(manifest['total_lines'], ',') in alltext
    assert '\ufffd' not in alltext, 'Replacement character in PDF text'
    headings = [(unescape(title),next((i+1 for i,t in enumerate(texts[2:],2) if re.sub(r'\s+',' ',unescape(title)) in re.sub(r'\s+',' ',t)),None)) for _,title in re.findall(r'<section class="chapter[^\"]*" id="([^"]+)">\s*<h1>(.*?)</h1>',html)]
    preview = OUT/'kiem_tra_trinh_bay'
    preview.mkdir(exist_ok=True)
    indices = sorted(set([0,1,2,3,8,15,25,35,45,len(doc)//2,len(doc)-2,len(doc)-1] + [p-1 for _,p in headings if p is not None]))
    indices = [i for i in indices if 0<=i<len(doc)]
    font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
    for offset in range(0,len(indices),12):
        chosen=indices[offset:offset+12]
        sheet=Image.new('RGB',(1320,3*490),'#dce5ea')
        draw=ImageDraw.Draw(sheet)
        for slot,i in enumerate(chosen):
            page=doc[i]
            bitmap=page.render(scale=.7)
            im=bitmap.to_pil().convert('RGB')
            im.thumbnail((310,447))
            x,y=(slot%4)*330,(slot//4)*490
            sheet.paste(im,(x+10,y+30))
            draw.text((x+12,y+7),f'Trang {i+1}',font=font,fill='#123449')
            bitmap.close()
            page.close()
        sheet.save(preview/f'bo_cuc_{offset//12+1}.jpg',quality=90)
    for i in [0,3,min(35,len(doc)-1),len(doc)-1]:
        page=doc[i]
        bitmap=page.render(scale=1.3)
        bitmap.to_pil().save(preview/f'chi_tiet_trang_{i+1}.png')
        bitmap.close()
        page.close()
    report={'pdf_pages':len(doc),'pdf_bytes':(OUT/(NAME+'.pdf')).stat().st_size,'questions':manifest['questions'],'functions':manifest['function_count'],'annotated_lines':manifest['total_lines'],'source_files_unchanged':True,'database_unchanged':True,'text_characters':len(alltext),'thin_pages':[i+1 for i,t in enumerate(texts) if len(t.strip())<100],'chapter_pages':headings,'preview_sheets':(len(indices)+11)//12}
    (OUT/'kiem_tra_chat_luong.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    (OUT/'noi_dung_pdf_kiem_tra.txt').write_text('\n\n'.join(f'TRANG {i+1}\n{t}' for i,t in enumerate(texts)),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False))
    doc.close()


if __name__=='__main__':main()
