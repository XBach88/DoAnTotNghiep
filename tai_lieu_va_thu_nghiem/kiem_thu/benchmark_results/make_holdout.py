import json
from pathlib import Path
from PIL import Image, ImageDraw

old = json.loads((Path(__file__).resolve().parent / 'after.json').read_text(encoding='utf8'))
parents = [Path(old['rows'][i]['path']).parent for i in (0,40)]
files = [p for parent in parents for p in sorted(parent.glob('*.jpg'))[40:46]]
sheet = Image.new('RGB',(1000,1200),'white')
draw = ImageDraw.Draw(sheet)
for i,p in enumerate(files):
    with Image.open(p) as src:
        im = src.convert('RGB')
    roi = im.crop((int(im.width*.5),int(im.height*.235),im.width,int(im.height*.34)))
    roi.thumbnail((495,170))
    x,y = (i%2)*500,(i//2)*200
    sheet.paste(roi,(x,y+25))
    draw.text((x+4,y+3),f'{i}: {p.name[:13]}',fill='black')
sheet.save(Path(__file__).resolve().parent / 'holdout_sheet.jpg')
(Path(__file__).resolve().parent / 'holdout_paths.json').write_text(json.dumps([str(p) for p in files],ensure_ascii=False),encoding='utf8')
print(len(files))
