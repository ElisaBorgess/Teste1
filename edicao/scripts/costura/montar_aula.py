"""uso: montar_aula.py AULA_KEY DEMO.mp4 SAIDA.mp4 rec1[:trans1] [rec2 ...]  (grava plano em SAIDA.json)"""
import sys, json, re, unicodedata, subprocess, os
from difflib import SequenceMatcher
key, demo, saida = sys.argv[1:4]
recs = sys.argv[4:]
B = '/home/user/costura'
if key.endswith('.txt'):
    txt = open(key).read()
    sents = [x.strip() for x in re.split(r'(?<=[.?!])\s+', txt) if x.strip()]
    falas = [{'fala': x, 't': 0} for x in sents]; fim = 0
else:
    T = json.load(open('/home/user/Teste1/produtos/costura/aulas/edicao/tempos-dos-demos.json'))[key]
    falas = T['falas']; fim = T['fim']
def norm(w):
    w = unicodedata.normalize('NFD', w.lower()); w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]', '', w)
# palavras de todas as gravações, com índice da gravação
W = []
for ri, r in enumerate(recs):
    for x in json.load(open(f'{B}/trans/{os.path.basename(r).rsplit(".",1)[0]}.json')):
        n = norm(x['w'])
        if n: W.append({**x, 'n': n, 'r': ri})
tn = [x['n'] for x in W]
MAP = {'clique': 'clica', 'puxe': 'puxa', 'para': 'pra'}
plano = []; pos = 0; idx = []
EXC = json.loads(os.environ.get('EXCLUIR', '[]'))  # [[rec, s, e], ...]
for fi, f in enumerate(falas):
    F = [MAP.get(norm(w), norm(w)) for w in f['fala'].split() if norm(w)]
    F2 = F
    cands = []
    lim = min(len(W), pos + 4 * len(F) + 60)
    for j in range(pos, lim):
        if tn[j] not in F[:3] and MAP.get(tn[j], tn[j]) not in F[:3]: continue
        seg = [MAP.get(t, t) for t in tn[j:j + len(F) + 6]]
        sm = SequenceMatcher(None, F, seg, autojunk=False)
        blocks = [b for b in sm.get_matching_blocks() if b.size]
        if not blocks: continue
        kb = [blocks[0]]
        for b in blocks[1:]:
            pv = kb[-1]
            if b.b - (pv.b + pv.size) <= 2 and b.a - (pv.a + pv.size) <= 3: kb.append(b)
            elif b.size >= 3 and b.b - (pv.b + pv.size) <= 6: kb.append(b)
            else: break
        blocks = kb
        m = sum(b.size for b in blocks)
        last = j + blocks[-1].b + blocks[-1].size - 1
        cands.append((m / len(F), j + blocks[0].b, last))
    if not cands:
        for j in range(pos, lim):
            seg = [MAP.get(t, t) for t in tn[j:j + len(F) + 6]]
            sm = SequenceMatcher(None, F, seg, autojunk=False)
            blocks = [b for b in sm.get_matching_blocks() if b.size]
            if blocks and blocks[0].b <= 2:
                cands.append((sum(b.size for b in blocks) / len(F), j + blocks[0].b, j + blocks[-1].b + blocks[-1].size - 1))
    if not cands:
        print('SEM MATCH', fi, f['fala']); plano.append(None); continue
    best = max(c[0] for c in cands)
    ok = [c for c in cands if c[0] >= best - 0.12]
    sc, j, last = max(ok, key=lambda c: c[1])  # a última tomada
    perto = [c for c in cands if j - 6 <= c[1] < j and c[0] >= sc - 0.2]
    if perto: sc2, j, last2 = min(perto, key=lambda c: c[1]); last = max(last, last2)
    # ajusta início: primeira palavra que casa com F[0..2]
    while j - 1 >= pos and W[j - 1]['r'] == W[j]['r'] and W[j]['s'] - W[j - 1]['e'] < 0.35 and len(W[j - 1]['n']) <= 3: j -= 1
    FS = json.loads(os.environ.get('FORCAR', '{}'))
    if str(fi) in FS: j = next(q for q in range(len(W)) if W[q]['r'] == FS[str(fi)][0] and W[q]['s'] >= FS[str(fi)][1])
    k = last
    while k + 1 < len(W) and k + 1 - last <= 4 and W[k + 1]['r'] == W[k]['r'] and W[k + 1]['s'] - W[k]['e'] < 0.45 and not re.search(r'[.?!]$', W[k]['w']): k += 1
    if k + 1 < len(W) and re.search(r'[.?!]$', W[k]['w']): last = k
    ws = W[j:last + 1]
    # tira recomeços: trigrama repetido a poucas palavras de distância
    mudou = True
    while mudou:
        mudou = False
        ns = [x['n'] for x in ws]
        for a in range(len(ns) - 3):
            for b in range(a + 2, min(len(ns) - 3, a + 25)):
                if ns[a:a + 4] == ns[b:b + 4]:
                    print('   recomeço cortado:', ' '.join(x['w'] for x in ws[a:b]))
                    ws = ws[:a] + ws[b:]; mudou = True; break
            if mudou: break
    # quebra em trechos por pausa longa ou troca de gravação
    trechos = []; cur = [ws[0]]
    for a, b in zip(ws, ws[1:]):
        if b['r'] != a['r'] or b['s'] - a['e'] > 0.6: trechos.append(cur); cur = [b]
        else: cur.append(b)
    trechos.append(cur)
    idx.append((j, last, ws))
    plano.append({'fala': fi, 'score': round(sc, 2), 'trechos': [{'r': t[0]['r'], 's': max(0, t[0]['s'] - 0.08), 'e': t[-1]['e'] + 0.18, 'words': [{'w': x['w'], 's': x['s'], 'e': x['e']} for x in t]} for t in trechos]})
    pos = last + 1
    print(fi, round(sc, 2), f"{ws[0]['s']:.1f}-{ws[-1]['e']:.1f}", ' '.join(x['w'] for x in ws)[:90])
# pós: estende cada fala até a próxima se a fala for contínua (sem pausa > 0.6s)
def trechos_de(ws):
    ws = [x for x in ws if not any(x['r'] == r and s_ <= x['s'] < e_ for r, s_, e_ in EXC)]
    out = []; cur = [ws[0]]
    for a, b in zip(ws, ws[1:]):
        if b['r'] != a['r'] or b['s'] - a['e'] > 0.6: out.append(cur); cur = [b]
        else: cur.append(b)
    out.append(cur)
    return [{'r': t[0]['r'], 's': max(0, t[0]['s'] - 0.08), 'e': t[-1]['e'] + 0.18, 'words': [{'w': x['w'], 's': x['s'], 'e': x['e']} for x in t]} for t in out]
pi = 0
for n, pl in enumerate(plano):
    if pl is None: continue
    j, last, ws = idx[pi]; pi += 1
    nxt = idx[pi][0] if pi < len(idx) else len(W)
    k = last
    while k + 1 < nxt and W[k + 1]['r'] == W[k]['r'] and W[k + 1]['s'] - W[k]['e'] < 0.6 and not re.search(r'[.?!]$', W[k]['w']): k += 1
    if k > last: ws = ws + W[last + 1:k + 1]
    pl['trechos'] = trechos_de(ws)
    pl['texto'] = ' '.join(w['w'] for t in pl['trechos'] for w in t['words'])
json.dump({'key': key, 'demo': demo, 'recs': recs, 'falas': falas, 'fim': fim, 'plano': plano}, open(saida.rsplit('.', 1)[0] + '.json', 'w'), ensure_ascii=False, indent=1)
