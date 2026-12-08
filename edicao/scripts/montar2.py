"""Uso: python3 montar2.py plano.json
Segmentos: [arquivo, ini_s, fim_s, {opções}]; opções: vertical, pb, legenda_total, sem_zoom.
Inserts de vídeo: {"type":"video","src":"v2/X.mp4","from":s,"em":[arquivo,t],"dur":s}."""
import json, re, sys
plano = json.load(open(sys.argv[1]))
BASE = plano['base']; PASTA = plano.get('pasta', '')
FPS = 30
GAP = plano.get('gap', 0.8); PAD_I = plano.get('pad_i', 0.12); PAD_F = plano.get('pad_f', 0.2)
ZOOM = plano.get('zoom', 1.08)
corr = plano.get('correcoes', {})
caixa_alta = plano.get('caixa_alta', False)
def txt(w):
    t = w.strip() if not caixa_alta else w.strip('.,;!?…').strip()
    k = re.sub(r'[.,;!?…]', '', t).lower()
    if k in corr: t = t.lower().replace(k, corr[k])
    return t.upper() if caixa_alta else t
trans = {}
def words(n):
    if n not in trans: trans[n] = json.load(open(f'{BASE}/transcricoes/{n}.json'))
    return trans[n]

clips, mapa, todas, totais = [], [], [], []
out = 0; zi = 0
for seg in plano['segmentos']:
    n, a, b = seg[:3]; op = seg[3] if len(seg) > 3 else {}
    ws = [w for w in words(n) if w['s'] >= a - 0.05 and w['e'] <= b + 0.05]
    if op.get('inteiro'):  # usa o trecho todo, sem cortar pausas
        blocos = [None]
    else:
        if not ws: continue
        blocos, cur = [], [ws[0]]
        for w in ws[1:]:
            if w['s'] - cur[-1]['e'] > GAP: blocos.append(cur); cur = [w]
            else: cur.append(w)
        blocos.append(cur)
    for bl in blocos:
        if bl is None: si, sf, bl = a, b, ws
        else: si = max(a, bl[0]['s'] - PAD_I); sf = min(b, bl[-1]['e'] + PAD_F)
        f0 = round(si * FPS); dur = round(sf * FPS) - f0
        if dur < 6: continue
        z = 1.0 if (op.get('vertical') or op.get('sem_zoom')) else [1.0, ZOOM][zi % 2]; zi += 1
        src = f"{PASTA}{n}{'v' if op.get('vertical') else ''}.mp4"
        clips.append({'src': src, 'from': f0, 'start': out, 'dur': dur, 'zoom': z, 'vertical': bool(op.get('vertical')), 'pb': bool(op.get('pb'))})
        mapa.append((n, si, sf, out))
        for w in bl:
            item = (w, out + round((w['s'] - si) * FPS))
            todas.append(item)
            if op.get('legenda_total'): totais.append(item)
        out += dur

def para_saida(n, t):
    for m, si, sf, o in mapa:
        if m == n and si - 0.01 <= t <= sf + 0.01: return o + round((t - si) * FPS)
    c = [(si, o) for m, si, sf, o in mapa if m == n and si >= t]
    if c: return min(c)[1]
    raise SystemExit(f'tempo fora da edição: {n} {t}')

def chunks(ws, maxw):
    res = []
    g = []
    for w, f in ws:
        g.append((w, f))
        if len(g) >= maxw or re.search(r'[.!?…]$', w['w']) or (len(g) >= 3 and w['w'].endswith(',')): res.append(g); g = []
    if g: res.append(g)
    return res

def norm(t): return re.sub(r'[^\wà-ú]', '', t.lower())
caps = []
seq = [norm(w['w']) for w, _ in todas]
for fr in plano.get('frases', []):
    fr, _, exibe = fr.partition(' => ')
    alvo = [norm(x) for x in fr.split()]
    ach = [i for i in range(len(seq)) if seq[i:i+len(alvo)] == alvo]
    if not ach: print('NÃO ACHEI:', fr); continue
    ws = todas[ach[0]:ach[0]+len(alvo)]
    texto = exibe or (fr[0].lower() + fr[1:])
    caps.append({'s': ws[0][1], 'e': ws[-1][1] + round((ws[-1][0]['e'] - ws[-1][0]['s']) * FPS) + 24, 'words': [{'t': texto, 's': ws[0][1]}]})
for g in chunks(totais, 5):
    caps.append({'s': g[0][1], 'e': g[-1][1] + round((g[-1][0]['e'] - g[-1][0]['s']) * FPS) + 6, 'words': [{'t': txt(w['w']), 's': f} for w, f in g]})
caps.sort(key=lambda c: c['s'])
for i in range(len(caps) - 1):
    caps[i]['e'] = min(caps[i]['e'], caps[i+1]['s'])

inserts = []
for ins in plano.get('inserts', []):
    ins = dict(ins); s = para_saida(*ins.pop('em'))
    e = min(out, s + round(ins.pop('dur') * FPS))
    if 'from' in ins: ins['from'] = round(ins['from'] * FPS)
    ins.update({'s': s, 'e': e}); inserts.append(ins)

edl = {'durationInFrames': out, 'clips': clips, 'caps': caps, 'inserts': inserts, 'sfx': [], 'estiloLegenda': plano.get('estilo_legenda', 'hormozi')}
json.dump(edl, open(f"/home/user/edicao/remotion/public/{plano['saida']}", 'w'), ensure_ascii=False)
print(f'duração {out/FPS/60:.1f} min, {len(clips)} cortes, {len(caps)} legendas, {len(inserts)} inserts')
for c in caps: print(f"  {c['s']//30//60}:{c['s']//30%60:02d} {' '.join(w['t'] for w in c['words'])}")
