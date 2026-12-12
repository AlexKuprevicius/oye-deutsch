import json, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
F = ['n', 'k', 'ovr', 'pts', 'next', 'cur', 'gl', 'as', 'sv', 'ap', 'mn', 'wn', 'hats', 'cup', 'hero', 'titles', 'lives', 'streak', 'mem', 'mod', 'conq', 'allr', 'boots', 's', 'num', 'tk', 'csd', 'blk']
best = {}
for p in d['players']:
    if p['k'] not in best or p['ex'] > best[p['k']]['ex']: best[p['k']] = p
rows = []
for p in best.values():
    s = p['s']; s = None if not any(s.values()) else s
    r = [p['n'], p['k'], p['ovr'], p['pts'], p['next'], p['cur'], p['gl'], p['as'], p['sv'], p['ap'], p['mn'], p['wn'], p['hats'], p['cup'], p['hero'], p['titles'] or 0,
         p['lives'], p['streak'], p['mem'], 1 if p['mod'] else 0, 1 if p['conq'] else 0, 1 if p['allr'] else 0, p['boots'], s, p['num'], p.get('tk', 0), p.get('csd', 0), p.get('blk', 0)]
    rows.append(r)
out = {'at': d['at'], 'tier': d['tier'], 'season': d['season'], 'md': d['md'], 'league': d['league'], 'table': d['table'], 'results': d['results'], 'legends': d['legends'],
       'trophies': d['trophies'], 'firsts': d['firsts'], 'shame': d['shame'], 'f': F, 'p': rows}
js = json.dumps(out, ensure_ascii=True, separators=(',', ':')).replace('</', '<\\/')
t = open('template.html', encoding='utf-8').read()
t = t.replace('/*DATA*/', js).replace('/*CREST*/', open('crest.b64').read()).replace('/*NEXTLIVE*/', sys.argv[3]).replace('/*FEEDBACK*/', sys.argv[4])
open(sys.argv[2], 'w', encoding='utf-8', errors='replace').write(t); print('ok', len(t) // 1024, 'KB', len(rows), 'Spieler')
