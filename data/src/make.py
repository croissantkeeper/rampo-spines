"""把 作品一.txt、作品二.txt、年.txt、人.txt 合成 data/<编号>.json、editions.json、notes.json。
用法：python data/src/make.py。没有写在文本里的 11 页（3 11 15 31-2 39 41 44-2 47 51 60 68）是手写的 json，不会被改动。"""
import json, re
from pathlib import Path
H = Path(__file__).parent; D = H.parent
A = json.loads((D/'awards.json').read_text(encoding='utf8'))
E = json.loads((D/'editions.json').read_text(encoding='utf8'))
U = json.loads((H/'链接.json').read_text(encoding='utf8'))
rd = lambda f: (H/f).read_text(encoding='utf8').splitlines()
years, cur = {}, None
for l in rd('年.txt'):
    if l.startswith('%'): cur = years.setdefault(l[1:].strip(), [])
    elif l.strip():
        d, ja, zh, en = l.split('|')[:4]; cur.append(dict(d=d, ja=ja, zh=zh, en=en))
works = {}
for f in ('作品一.txt', '作品二.txt'):
    for l in rd(f):
        if l.startswith('@'): cur = works.setdefault(l[1:].strip(), [])
        elif l.strip(): cur.append((l[0], l[2:].strip()))
notes = {}
for l in rd('人.txt'):
    if l.strip(): n, zh, en = l.split('|'); notes.setdefault(n, []).append(dict(zh=zh, en=en))
C = '〇一二三四五六七八九十'
W = 'zero one two three four five six seven eight nine ten'.split()
key = lambda d: float(re.match(r'\d+(\.\d+)?', d).group().replace('.', '.0') if re.match(r'\d+\.\d$', d) else re.match(r'\d+(\.\d+)?', d).group())
nth = lambda n: f"{n}{'th' if 10 < n % 100 < 14 else {1:'st',2:'nd',3:'rd'}.get(n % 10, 'th')}"
for id, rows in works.items():
    n = int(id.split('-')[0]); e = A[n-1]; k = int(id.split('-')[1])-1 if '-' in id else 0; w = e['w'][k]; ed = E[str(n)]
    g = lambda c: [v for t, v in rows if t == c]
    sp = lambda c, m: [v.split('|', m-1) for v in g(c)]
    word = sp('w', 3)[0]
    path = [dict(y=int(y), ja=ja, zh=z, en=en) for y, ja, z, en in sp('-', 4)]
    for t in w.get('tries', []):
        path.append(dict(y=A[t['n']-1]['y'], ja=t['t'], zh=f"第 {t['n']} 回入围，落选。", en=f"Shortlisted for the {nth(t['n'])} prize, and loses."))
    path.sort(key=lambda p: p['y'])
    o = e['w'][1-k] if len(e['w']) > 1 else None
    path.append(dict(y=e['y'], ja=w['ja'], win=True, zh=f"第 {n} 回，" + (f"与{o['az']}的《{o['zh']}》同时获奖。" if o else '获奖。'),
                     en=f"The {nth(n)} prize" + (f", shared with {o['en']} by {o['ae']}." if o else '.')))
    ev = list(years[str(n)]); t = len(e['c']) + len(e['w'])
    if len(ev) < 3 and ed['d']:
        m = len(ed['j'])
        q = f"从 {ed['q']} 篇应征作品中，" if ed['q'] else ''
        ev.append(dict(d=ed['d'], ja='選考会', zh=(f"{q}评委从 {t} 部入围作品里选出{'两部' if o else '一部'}。" if e['c'] else '评委决定把第一回的奖给这部辞典。'),
                       en=(f"From {ed['q']} entries and a shortlist of {W[t]}, the judges choose {'two' if o else 'one'}." if ed['q'] else f"From a shortlist of {W[t]}, the judges choose {'two' if o else 'one'}.") if e['c'] else 'The judges give the first prize to this dictionary.'))
    ev.sort(key=lambda v: [int(x) for x in (re.findall(r'\d+', v['d'])+['0'])[:2]])
    assert len(ev) == 3, (id, len(ev))
    pl = [dict(ja=a[0], x=float(a[1]), y=float(a[2]), k=a[3], pref=a[4], zh=a[5], en=a[6]) for a in sp('p', 7)]
    b = sp('b', 4); life = g('l')
    after = [dict(y=int(y), zh=z, en=en) for y, z, en in sp('+', 3)]
    org = [dict(ja='選考経過・選評', o='日本推理作家協会', u=e['url'], zh='评选经过与评委的选评。选评可能谈到谜底，请读完小说再看。', en='How the prize was decided, with the judges’ comments. They may discuss the solution, so read the novel first.')]
    u = U.get(id, {}); src = [[f'日本推理作家協会 第{n}回', e['url']]]
    if u.get('buy'):
        bw = 'bookwalker' in u['buy']; org.append(dict(ja=f"『{w['ja']}』", o='BOOK☆WALKER' if bw else '講談社', u=u['buy'], zh='日文原著，可试读电子版。' if bw else '日文原著的出版社页面。', en='The Japanese original as an e-book, with a sample.' if bw else 'The publisher’s page for the Japanese original.'))
        src.append([('BOOK☆WALKER：' if bw else '講談社：')+w['ja'], u['buy']])
    for t in u.get('wiki', []): src.append(['日文维基百科：'+t, 'https://ja.wikipedia.org/wiki/'+t.replace(' ', '_')])
    src += u.get('more', [])
    x = dict(case=dict(zh=g('z'), en=g('e')), path=path, year=ev, word=dict(ja=word[0], zh=word[1], en=word[2]),
             screen=[dict(date=s[0], net=s[1], ja=s[2], zh=s[3], en=s[4]) for s in sp('s', 5)], places=pl,
             author=dict(life=life[0] if life else '', zh=g('a'), en=g('A'), after=after), origin=org, sources=src)
    if b: x['born'] = dict(pref=b[0][0], ja=b[0][1], x=float(b[0][2]), y=float(b[0][3]))
    (D/f'{id}.json').write_text(json.dumps(x, ensure_ascii=False, indent=1), encoding='utf8')
(D/'notes.json').write_text(json.dumps(notes, ensure_ascii=False, indent=1), encoding='utf8')
ids = {str(e['n'])+(f'-{i+1}' if len(e['w']) > 1 else '') for e in A for i in range(len(e['w']))}
print('生成', len(works), '页；仍缺', sorted(ids - {p.stem for p in D.glob('[0-9]*.json')}))
