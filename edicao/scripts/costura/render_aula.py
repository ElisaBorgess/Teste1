"""uso: render_aula.py PLANO.json SAIDA.mp4 [--ate SEG]"""
import sys, json, subprocess, re
from PIL import Image, ImageDraw
P = json.load(open(sys.argv[1])); out = sys.argv[2]
ATE = float(sys.argv[sys.argv.index('--ate') + 1]) if '--ate' in sys.argv else None
B = '/home/user/costura'
FW, FH, FX, FY = 300, 360, 20, 700
CROP = P.get('crop', [1080, 1296, 0, 330])
m = Image.new('L', (FW, FH), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, FW - 1, FH - 1], 26, fill=255); m.save(f'{B}/mask.png')
COR = {'coxa': 'colcha', 'coxas': 'colchas', 'costura': 'Costura', 'ali': 'a Lia'}
def cor(w):
    core = re.sub(r'[^\wÀ-ÿ]', '', w)
    if core.lower() in COR and not (core.lower() == 'ali'): return w.replace(core, COR[core.lower()])
    return w
CORR = [(r'\bluna\b', 'aluna'), (r'\btrevar\b', 'travar'), (r'entre o trecho', 'entra o trecho'), (r'como estar escondido', 'Começar escondido'),
 (r'é formal e', 'for mal e'), (r'\bcostura\b', 'Costura'), (r'\b(o|abre o) hoje\b', r'\1 Hoje'), (r'\bo criar\b', 'o Criar'), (r'\bas ideias te dão', 'as Ideias te dão'),
 (r'\bo aprender\b', 'o Aprender'), (r'em criar\b', 'em Criar'), (r'\bo caderno\b', 'o Caderno'), (r'\bas leituras\b', 'as Leituras'), (r'é o perfil\b', 'é o Perfil'),
 (r'no perfil\b', 'no Perfil'), (r'em editar perfil', 'em Editar perfil'), (r'Em escrever', 'Em Escrever'), (r'em já postei', 'em Já postei'), (r'em novo vídeo', 'em Novo vídeo'),
 (r'abra todos os vídeos', 'abra Todos os vídeos'), (r'em fazer (esse|este) vídeo', r'em Fazer \1 vídeo'), (r'aba pontos', 'aba Pontos'), (r'link ir para lá', 'link Ir para lá'),
 (r'abra o que funcionou', 'abra O que funcionou'), (r'^Em (temas|modelos|exemplos|legendas)', lambda m: 'Em ' + m.group(1).capitalize()), (r'^Em primeiras frases', 'Em Primeiras frases'),
 (r'^Em como gravar', 'Em Como gravar'), (r'em quero apagar', 'em Quero apagar'), (r'\bCláudio\b', 'Claude'), (r'\bcoxa\b', 'colcha')] + [tuple(x) for x in P.get('corr', [])]
def corrige(t, inicio):
    for a, b in CORR: t = re.sub(a, b, t)
    if inicio and t: t = t[0].upper() + t[1:]
    return t
falas, fim = P['falas'], P['fim']
CAM = '--camera' in sys.argv
flt, vparts, fparts = [], [], []
t_out = 0.0; ass = []; avisos = []
for i, pl in enumerate(P['plano']):
    if pl is None: continue
    t0 = falas[i]['t']; t1 = falas[i + 1]['t'] if i + 1 < len(falas) else fim
    d = sum(tr['e'] - tr['s'] for tr in pl['trechos'])
    if i == len(P['plano']) - 1: d += 0.6
    L = t1 - t0
    f = min(1.0, d / L) if L > 0 else 1.0
    if L > 0 and L / d > 1.8: avisos.append(f'fala {i}: demo {L:.1f}s em {d:.1f}s ({L/d:.1f}x)')
    if not CAM: flt.append(f"[0:v]trim={t0}:{t1},setpts=(PTS-STARTPTS)*{f:.5f},tpad=stop_mode=clone:stop_duration={max(0, d - L * f) + 0.2:.3f},trim=duration={d:.3f},setpts=PTS-STARTPTS[d{i}]")
    if not CAM: vparts.append(f'[d{i}]')
    words = []
    for k, tr in enumerate(pl['trechos']):
        r = tr['r'] + 1; e = tr['e'] + (0.6 if (i == len(P['plano']) - 1 and k == len(pl['trechos']) - 1) else 0)
        flt.append(f"[{r}:v]trim={tr['s']}:{e},setpts=PTS-STARTPTS[f{i}_{k}];[{r}:a]atrim={tr['s']}:{e},asetpts=PTS-STARTPTS[a{i}_{k}]")
        fparts.append(f'[f{i}_{k}][a{i}_{k}]')
        for w in tr['words']: words.append({'w': cor(w['w']), 's': t_out + w['s'] - tr['s'], 'e': t_out + w['e'] - tr['s']})
        t_out += e - tr['s']
    # legendas: cartões de até 2 linhas de 42 caracteres
    card = []; primeiro = [card]
    def fecha():
        if card: ass.append([card[0]['s'], card[-1]['e'] + 0.25, corrige(' '.join(x['w'] for x in card), card is primeiro[0])])
    for w in words:
        txt = ' '.join(x['w'] for x in card + [w])
        if card and (len(txt) > 80 or (re.search(r'[.?!]$', card[-1]['w']) and len(' '.join(x['w'] for x in card)) >= 18)):
            fecha(); card = []; primeiro[0] = None
        card.append(w)
    fecha()
for a, b in zip(ass, ass[1:]): a[1] = min(a[1], b[0])
def quebra(t):
    if len(t) <= 44: return t
    meio = len(t) // 2; esp = [m.start() for m in re.finditer(' ', t)]
    k = min(esp, key=lambda x: abs(x - meio)); return t[:k] + r'\N' + t[k + 1:]
def ts(x): h = int(x // 3600); m_ = int(x % 3600 // 60); s = x % 60; return f'{h}:{m_:02d}:{s:05.2f}'
A = open(f'{B}/legenda.ass', 'w')
A.write(("""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: L,Inter Medium,34,&H00FFFFFF,&H00FFFFFF,&H4D1E1E1E,&H00000000,0,0,0,0,100,100,0,0,3,10,0,2," + ('20' if CAM else '360') + ",20,34,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""))
for s, e, t in ass:
    if ATE and s > ATE: break
    A.write(f'Dialogue: 0,{ts(s)},{ts(e)},L,,0,0,0,,{quebra(t)}\n')
A.close()
n = len(vparts)
if not CAM: flt.append(''.join(vparts) + f'concat=n={n}:v=1:a=0,fps=30,format=yuv420p[dv]')
flt.append(''.join(fparts) + f'concat=n={len(fparts)}:v=1:a=1[fv][fa]')
ni = len(P['recs']) + 1
if CAM:
    flt.append(f"[fv]scale=1920:1080,fps=30,format=yuv420p,subtitles={B}/legenda.ass[vo]")
else:
  flt.append(f"[fv]crop={CROP[0]}:{CROP[1]}:{CROP[2]}:{CROP[3]},scale={FW}:{FH},fps=30,format=yuva420p[fs];[{ni}:v]format=gray,scale={FW}:{FH}[mk];[fs][mk]alphamerge[fr]")
  flt.append(f"[dv][fr]overlay={FX}:{FY}:shortest=1,subtitles={B}/legenda.ass[vo]")
cmd = ['ffmpeg', '-v', 'error', '-y', '-i', P['demo'] if not CAM else P['recs'][0]] + sum([['-i', r] for r in P['recs']], []) + ['-loop', '1', '-i', f'{B}/mask.png',
       '-filter_complex', ';'.join(flt), '-map', '[vo]', '-map', '[fa]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-ac', '2', '-movflags', '+faststart', '-shortest']
if ATE: cmd += ['-t', str(ATE)]
cmd.append(out)
print('duração prevista', round(t_out, 1), 's;', len(ass), 'legendas'); [print('aviso', a) for a in avisos]
subprocess.run(cmd, check=True)
