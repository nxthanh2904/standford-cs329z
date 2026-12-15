"""Render selected full pages without modifying the PDF, plus review contact sheets."""
from pathlib import Path
import hashlib, json
import pymupdf
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parents[1]
SELECTED = {
4: [4,6,7,9,12,17,18,20,24,25,27,28,30,33,34,37,39,40,42,43,45,48,50,52,53,54,56,59,60,63,64,67],
6: [12,16,17,18,19,20,24,26,27,28,34,35,38,40,41,42,44,45,46,48,50,52,57,59,62,63,64,65,66,67,68,69,70,77,79,80,81,82],
7: [9,16,18,19,20,21,26,28,31,32,34,35,36,37,38,40,43,44,45,46,49,54,55,56,59,60,61,62,63,64,65,66,71,72,73,76,77,79,82,84,85,88,89,90,91,97,98,99,100],
8: [10,13,14,18,19,20,21,22,23,24,25,26,27,31,33,34,37,38,41,42,47,48,54,55,56,58,59,60,63,65,66,67,71,72,74,75,76,78,80,81,85,86,87,88,89]}
for n, selected in SELECTED.items():
    key=f'lecture-{n:02}'
    folder=ROOT/'site/assets/images'/key
    folder.mkdir(parents=True,exist_ok=True)
    doc=pymupdf.open(next((ROOT/'docs'/key).glob('*.pdf')))
    crops=[]
    for num in selected:
        page=doc[num-1]
        scale=1600/page.rect.width
        pix=page.get_pixmap(matrix=pymupdf.Matrix(scale,scale),alpha=False)
        path=folder/f'slide-{num:03}.png'
        pix.save(path)
        crops.append({'page':num,'path':path.relative_to(ROOT).as_posix(),'source':next((ROOT/'docs'/key).glob('*.pdf')).relative_to(ROOT).as_posix(),'rect':list(page.rect),'scale':scale,'width':pix.width,'height':pix.height,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
    (ROOT/'notes'/key/'slide-crops.json').write_text(json.dumps({'crops':crops},indent=2),encoding='utf-8')
    for batch in range(0,len(selected),9):
        sheet=Image.new('RGB',(1800,3*370),'#dddddd')
        draw=ImageDraw.Draw(sheet)
        for i,num in enumerate(selected[batch:batch+9]):
            im=Image.open(folder/f'slide-{num:03}.png')
            im.thumbnail((596,338))
            x=(i%3)*600;y=(i//3)*370
            sheet.paste(im,(x,y+27));draw.text((x+10,y+7),f'{key} PDF {num}',fill='black')
        sheet.save(ROOT/'notes'/key/f'contact-{batch//9+1:02}.png')
    print(key, len(crops),'pages rendered')
