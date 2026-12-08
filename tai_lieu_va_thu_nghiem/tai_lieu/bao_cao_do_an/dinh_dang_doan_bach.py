"""Apply a 1 cm first-line indent to body prose, preserving all report text."""
import sys
import zipfile
import shutil
from datetime import datetime
from pathlib import Path
from lxml import etree as E
import hoan_thien_bao_cao_bach as base

HERE=Path(__file__).resolve().parent
TARGET=HERE.parent/'Đồ án_LuongXuanBach_2221050484_Dong_nhat_ten_kho.docx'
NS=base.NS; W='{'+NS['w']+'}'

def build():
    backups=HERE/'sao_luu_truoc_thut_dau_dong';backups.mkdir(exist_ok=True)
    shutil.copy2(TARGET,backups/(TARGET.stem+'_'+datetime.now().strftime('%Y%m%d_%H%M%S')+'.docx'))
    with zipfile.ZipFile(TARGET) as z:files={n:z.read(n) for n in z.namelist()}
    root=E.fromstring(files['word/document.xml']); body=root.find('w:body',NS)
    before=root.xpath('//w:t/text()',namespaces=NS)
    started=False; count=0
    for p in body.findall('w:p',NS):
        value=''.join(p.xpath('.//w:t/text()',namespaces=NS)).strip()
        if value=='LỜI CẢM ƠN':started=True
        if not started or not value:continue
        pp=p.find('w:pPr',NS)
        if pp is None:pp=E.Element(W+'pPr');p.insert(0,pp)
        st=pp.find('w:pStyle',NS)
        style=st.get(W+'val') if st is not None else 'Normal'
        align=pp.find('w:jc',NS)
        if style!='Normal' or (align is not None and align.get(W+'val') in ('center','right')):continue
        if p.find('.//w:drawing',NS) is not None or pp.find('w:numPr',NS) is not None:continue
        runs=[r for r in p.findall('w:r',NS) if ''.join(r.xpath('.//w:t/text()',namespaces=NS)).strip()]
        if runs and len(value)<140 and all(r.find('w:rPr/w:b',NS) is not None for r in runs):continue
        ind=pp.find('w:ind',NS)
        if ind is None:ind=E.SubElement(pp,W+'ind')
        for key in ('hanging','hangingChars','firstLineChars'):
            ind.attrib.pop(W+key,None)
        ind.set(W+'firstLine','567')
        count+=1
    assert root.xpath('//w:t/text()',namespaces=NS)==before
    files['word/document.xml']=E.tostring(root,encoding='UTF-8',xml_declaration=True,standalone=True)
    with zipfile.ZipFile(TARGET,'w',zipfile.ZIP_DEFLATED) as z:
        for name,data in files.items():z.writestr(name,data)
    print('Applied 1 cm first-line indent to',count,'paragraphs. All text preserved.',flush=True)

if __name__=='__main__':
    if '--render' in sys.argv:
        base.OUT=TARGET.parent;base.NAME=TARGET.stem;base.render()
    else:build()
