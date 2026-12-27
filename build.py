"""把 data/ 和 src/index.html 合成单文件 dist/index.html，并裁剪字体。
用法：python build.py [NotoSerifSC-VF.ttf]"""
import base64, io, json, re, sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools import subset

R = Path(__file__).parent
html = (R/'src/index.html').read_text(encoding='utf8')
awards = json.loads((R/'data/awards.json').read_text(encoding='utf8'))
full = {p.stem: json.loads(p.read_text(encoding='utf8')) for p in (R/'data').glob('[0-9]*.json')}  # 文件名即页面编号，如 31-2.json
pack = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

# 日本海岸线：Natural Earth（公有领域），已预先裁出
html = html.replace('/*AWARDS*/', pack(awards)).replace('/*FULL*/', pack(full)).replace('/*EDITIONS*/', pack(json.loads((R/'data/editions.json').read_text(encoding='utf8')))).replace('/*NOTES*/', pack(json.loads((R/'data/notes.json').read_text(encoding='utf8')))).replace('/*JAPAN*/', (R/'data/japan.txt').read_text().strip())

font = Path(sys.argv[1] if len(sys.argv) > 1 else 'C:/Windows/Fonts/NotoSerifSC-VF.ttf')
f = TTFont(font)
o = subset.Options(flavor='woff', layout_features=['*'], notdef_outline=True)
s = subset.Subsetter(o)
chars = set(html) | set(map(chr, range(32, 127)))
s.populate(unicodes=[ord(c) for c in chars])
s.subset(f)
have = f.getBestCmap()
print('缺字：', ''.join(sorted(c for c in chars if c.isprintable() and ord(c) not in have)) or '无')
b = io.BytesIO(); f.flavor = 'woff'; f.save(b)
css = "@font-face{font-family:Kura;font-weight:200 900;font-display:block;src:url(data:font/woff;base64,%s) format('woff')}" % base64.b64encode(b.getvalue()).decode()
html = html.replace('/*FONT*/', css)
(R/'dist').mkdir(exist_ok=True)
(R/'dist/index.html').write_text(html, encoding='utf8', newline='\n')
print('dist/index.html', len(html)//1024, 'KB；字体', len(b.getvalue())//1024, 'KB')
