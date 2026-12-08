"""Present measured OCR results without the before/after comparison."""
import re
import sys
import shutil
import zipfile
from datetime import datetime
from pathlib import Path
from lxml import etree as E
import hoan_thien_bao_cao_bach as base
from bien_tap_van_phong_bach import paragraph

HERE=Path(__file__).resolve().parent
TARGET=HERE.parent/'Đồ án_LuongXuanBach_2221050484_Dong_nhat_ten_kho.docx'
NS=base.NS; W='{'+NS['w']+'}'
def text(el):return ''.join(el.xpath('.//w:t/text()',namespaces=NS))
def replace(p,s):
    ts=p.findall('.//w:t',NS); ts[0].text=s
    for t in ts[1:]:t.text=''

def build():
    backup=HERE/'sao_luu_truoc_bo_so_sanh';backup.mkdir(exist_ok=True)
    shutil.copy2(TARGET,backup/(TARGET.stem+'_'+datetime.now().strftime('%Y%m%d_%H%M%S')+'.docx'))
    with zipfile.ZipFile(TARGET) as z:files={n:z.read(n) for n in z.namelist()}
    root=E.fromstring(files['word/document.xml']); body=root.find('w:body',NS)
    removed_rids=[]; converted=0
    for p in list(body.findall('w:p',NS)):
        s=text(p); st=p.find('w:pPr/w:pStyle',NS)
        style=st.get(W+'val','') if st is not None else ''
        if style.lower().startswith('toc'):continue
        if s.startswith('Hình 5.8. Phân bố kết quả'):
            picture=p.getprevious()
            assert picture.find('.//w:drawing',NS) is not None
            removed_rids+=picture.xpath('.//a:blip/@r:embed',namespaces=NS)
            body.remove(picture);body.remove(p)
        elif s.startswith('Nguồn số liệu: comparison_final.json;'):
            body.remove(p)
        elif s.startswith(('Bảng 5.2. So sánh OCR','Bảng 5.3. So sánh lý trình')):
            replace(p,'Bảng 5.2. Kết quả nhận dạng trên bộ 80 ảnh' if s.startswith('Bảng 5.2.') else 'Bảng 5.3. Kết quả lý trình trên bộ 12 ảnh bổ sung')
            table=p.getnext();assert table.tag==W+'tbl'
            grid=table.find('w:tblGrid',NS)
            grid.remove(grid[1])
            for col,width in zip(grid,(5443,3628)):col.set(W+'w',str(width))
            for i,row in enumerate(table.findall('w:tr',NS)):
                cells=row.findall('w:tc',NS);assert len(cells)==3
                row.remove(cells[1]); remaining=row.findall('w:tc',NS)
                for tc,width in zip(remaining,(5443,3628)):
                    tc.find('w:tcPr/w:tcW',NS).set(W+'w',str(width))
                if i==0:replace(remaining[1].find('w:p',NS),'Kết quả')
            converted+=1
        elif s.startswith('Tỷ lệ lý trình đúng tăng 20 điểm phần trăm'):
            replace(p,'Trên bộ 80 ảnh, phiên bản được đo trả về đúng lý trình ở 70 ảnh, tương ứng 87,50%; 10 ảnh chưa xác định được lý trình và cần người sử dụng xem lại. Trong bộ này không ghi nhận trường hợp trả về lý trình khác nhãn chuẩn. Kết quả đó phản ánh tập ảnh đã đo, không bảo đảm mọi ảnh mới đều được nhận dạng đúng.')
            i=body.index(p)
            body.insert(i+1,paragraph('Khi xét đồng thời lý trình, ngày và làn, có 61/80 ảnh đúng cả ba trường, tương ứng 76,25%. Chênh lệch giữa tỷ lệ đúng lý trình và tỷ lệ đúng đồng thời cho thấy việc chỉ kiểm tra một trường chưa đủ để xác nhận tên ảnh hoàn chỉnh. Người sử dụng cần xem cả ngày và mã làn trước khi xuất, đặc biệt với những ảnh có chữ mờ hoặc thông tin làn không đầy đủ.'))
        elif s.startswith('Bộ bổ sung cho thấy xu hướng cải thiện'):
            replace(p,'Trên bộ bổ sung 12 ảnh, phiên bản được đo trả về đúng lý trình ở 10 ảnh, tương ứng 83,33%; 2 ảnh còn lại chưa xác định được lý trình và cần đối chiếu với ảnh gốc. Bộ này chỉ có nhãn dùng để chấm lý trình, nên không được sử dụng để kết luận về độ đúng của ngày hoặc mã làn, cũng không gộp với bộ chính để tính tỷ lệ đúng cả ba trường.')
        elif s.startswith('Hồ sơ thực nghiệm OCR gồm bộ 80 ảnh'):
            replace(p,'Dữ liệu thực nghiệm gồm bộ chính 80 ảnh có nhãn lý trình, ngày và mã làn, cùng bộ bổ sung 12 ảnh được chấm lý trình. Theo hồ sơ của đề tài, bộ bổ sung nằm ngoài bộ chính và không dùng để điều chỉnh thuật toán sau lần đo. Báo cáo trình bày kết quả nhận dạng của phiên bản đã được đo trên từng bộ ảnh; các trường được chấm phải được đối chiếu với đúng bộ nhãn tương ứng [3].')
        elif s.startswith('EasyOCR được lựa chọn cho ChainageTag dựa trên'):
            replace(p,s.replace('Việc đánh giá các cải tiến trong quy trình xử lý','Kết quả nhận dạng trên bộ ảnh thực nghiệm'))
        elif s.startswith('Về nhận dạng, hồ sơ OCR cho thấy phiên bản sau cải tiến'):
            replace(p,s.replace('phiên bản sau cải tiến','phiên bản được đo'))
        elif s.startswith('Hồ sơ thực nghiệm gồm benchmark_ground_truth.json'):
            replace(p,s.replace('lưu kết quả trước và sau cải tiến','lưu dữ liệu thực nghiệm').replace('cùng dữ liệu theo từng ảnh','cùng thông tin chi tiết theo từng ảnh'))
        elif s.startswith('Hai ví dụ dưới đây được trích từ phần after.rows'):
            replace(p,'Hai ví dụ dưới đây được trích từ kết quả của phiên bản đã đo trong comparison_final.json để minh họa cách đối chiếu dữ liệu chi tiết với nhãn. Chúng không phải kết quả chạy lại trong lần chỉnh sửa báo cáo.')
        elif s=='5.4. Kết quả thực nghiệm OCR đã lưu':
            replace(p,'5.4. Kết quả nhận dạng OCR')
    assert converted==2,converted
    relpath='word/_rels/document.xml.rels'
    rels=E.fromstring(files[relpath])
    used=set(root.xpath('//@r:embed',namespaces=NS))
    for rel in list(rels):
        if rel.get('Id') in removed_rids and rel.get('Id') not in used:
            target=rel.get('Target');rels.remove(rel)
            files.pop('word/'+target,None)
    files[relpath]=E.tostring(rels,encoding='UTF-8',xml_declaration=True,standalone=True)
    files['word/document.xml']=E.tostring(root,encoding='UTF-8',xml_declaration=True,standalone=True)
    with zipfile.ZipFile(TARGET,'w',zipfile.ZIP_DEFLATED) as z:
        for n,data in files.items():z.writestr(n,data)
    print('Removed comparison chart; retained only measured results in two tables.',flush=True)

if __name__=='__main__':
    if '--render' in sys.argv:
        base.OUT=TARGET.parent;base.NAME=TARGET.stem;base.render()
    else:build()
