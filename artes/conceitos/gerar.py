import math, random, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

UP = '/root/.claude/uploads/b14d8760-769b-569d-8f42-c812d06b0bb0/'
FONT = '/tmp/claude-0/-home-user-Teste1/b14d8760-769b-569d-8f42-c812d06b0bb0/scratchpad/fonts/PatrickHand.ttf'
OUT = sys.argv[1]
W, H = 1080, 1350
INK = (25, 25, 25)
RED = (214, 40, 40)
random.seed(7)


def base(photo):
    im = Image.open(UP + photo + '-image.jpg').convert('RGB')
    w, h = im.size
    nh = int(w * 5 / 4)
    top = int((h - nh) * 0.4)
    return im.crop((0, top, w, top + nh)).resize((W, H), Image.LANCZOS)


def jitter_line(d, pts, color=INK, width=4, amp=1.6, step=10):
    out = []
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(x2 - x1, y2 - y1) / step))
        for i in range(n):
            t = i / n
            out.append((x1 + (x2 - x1) * t + random.uniform(-amp, amp), y1 + (y2 - y1) * t + random.uniform(-amp, amp)))
    out.append(pts[-1])
    d.line(out, fill=color, width=width, joint='curve')


def dashed(d, pts, color, width=4, dash=14, gap=10):
    seg = []
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        L = math.hypot(x2 - x1, y2 - y1)
        n = max(1, int(L / 4))
        for i in range(n + 1):
            seg.append((x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n))
    acc, on, cur = 0, True, [seg[0]]
    for a, b in zip(seg, seg[1:]):
        acc += math.hypot(b[0] - a[0], b[1] - a[1])
        cur.append(b)
        lim = dash if on else gap
        if acc >= lim:
            if on and len(cur) > 1:
                d.line(cur, fill=color, width=width)
            on, acc, cur = not on, 0, [b]


def axes(d, x, y, w, h):
    jitter_line(d, [(x, y), (x, y + h), (x + w, y + h)], width=4)


def label(d, cx, y, parts, size=40):
    f = ImageFont.truetype(FONT, size)
    total = sum(d.textlength(t, font=f) for t, _ in parts)
    x = cx - total / 2
    for t, caps in parts:
        d.text((x, y), t, font=f, fill=INK)
        tw = d.textlength(t, font=f)
        if caps:
            jitter_line(d, [(x, y + size + 4), (x + tw, y + size + 4)], width=3, amp=0.8)
        x += tw


def small(d, cx, y, text, size=26, color=(70, 70, 70)):
    f = ImageFont.truetype(FONT, size)
    d.text((cx - d.textlength(text, font=f) / 2, y), text, font=f, fill=color)


def card(img, box):
    x1, y1, x2, y2 = box
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x1 + 6, y1 + 10, x2 + 6, y2 + 10), 34, fill=(0, 0, 0, 90))
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    img = Image.alpha_composite(img.convert('RGBA'), sh)
    ImageDraw.Draw(img).rounded_rectangle(box, 34, fill=(255, 255, 255, 255))
    return img


def panels(box):
    x1, y1, x2, y2 = box
    pad = 46
    cw = x2 - x1 - 2 * pad
    ph = (y2 - y1 - 70) / 2
    p1 = (x1 + pad, y1 + 40, cw, ph - 110)
    p2 = (x1 + pad, y1 + 40 + ph, cw, ph - 110)
    return p1, p2, (x1 + x2) / 2, y1 + 40 + ph - 95, y1 + 40 + 2 * ph - 95, y2 - 52


def arte_constancia(d, box):
    p1, p2, cx, l1, l2, fy = panels(box)
    x, y, w, h = p1
    axes(d, x, y, w, h)
    jitter_line(d, [(x + 15, y + h * 0.45), (x + w - 10, y + h * 0.45)], width=5)
    label(d, cx, l1, [('O que te ', 0), ('ENSINARAM', 1)])
    x, y, w, h = p2
    axes(d, x, y, w, h)
    pts, peaks = [], []
    for i in range(121):
        t = i / 120
        px = x + 15 + t * (w - 25)
        py = y + h * 0.5 - math.sin(t * 2 * math.pi * 3) * h * 0.32
        pts.append((px, py))
    jitter_line(d, pts, width=5, amp=1.2, step=6)
    for k in range(3):
        t = (k + 0.25) / 3
        px = x + 15 + t * (w - 25)
        py = y + h * 0.5 - h * 0.32
        d.ellipse((px - 10, py - 10, px + 10, py + 10), fill=RED)
    label(d, cx, l2, [('Como ', 0), ('FUNCIONA', 1)])
    small(d, cx, fy, 'O que é seu sempre volta.')


def bars(d, p, vals, reds, names=None):
    x, y, w, h = p
    axes(d, x, y, w, h)
    n = len(vals)
    gap = w / n
    bw = gap * 0.55
    for i, v in enumerate(vals):
        bx = x + gap * i + (gap - bw) / 2 + 8
        top = y + h - v * (h - 12)
        col = RED if i in reds else INK
        jitter_line(d, [(bx, y + h), (bx, top), (bx + bw, top), (bx + bw, y + h)], color=col, width=4)
        if names:
            small(d, bx + bw / 2, y + h + 6, names[i], size=24)


def arte_vitrine(d, box):
    p1, p2, cx, l1, l2, fy = panels(box)
    bars(d, p1, [0.92, 0.06], [0], ['planejando', 'fazendo'])
    label(d, cx, l1 + 18, [('', 0), ('VITRINE', 1)])
    bars(d, p2, [0.18, 0.85], [1], ['planejando', 'fazendo'])
    label(d, cx, l2 + 18, [('', 0), ('USO', 1)])
    small(d, cx, fy, 'Começa feio. Ajeita depois.')


def arte_pareto(d, box):
    p1, p2, cx, l1, l2, fy = panels(box)
    bars(d, p1, [0.5] * 10, [])
    label(d, cx, l1, [('Como você ', 0), ('TRATA', 1), (' suas tarefas', 0)], size=36)
    bars(d, p2, [0.9, 0.82] + [0.07] * 8, [0, 1])
    x, y, w, h = p2
    small(d, x + w * 0.62, y + h * 0.18, '20% das tarefas', size=24, color=RED)
    small(d, x + w * 0.62, y + h * 0.18 + 28, '= 80% do resultado', size=24, color=RED)
    label(d, cx, l2, [('Como elas ', 0), ('PESAM', 1)], size=36)
    small(d, cx, fy, 'Faz os 20% primeiro.')


def arte_costura(d, box):
    p1, p2, cx, l1, l2, fy = panels(box)
    names = ['marketing', 'arte', 'filosofia', 'escrita', 'desenho']
    rel = [(0.12, 0.18), (0.55, 0.1), (0.86, 0.35), (0.22, 0.68), (0.72, 0.72)]
    for p, connect in ((p1, False), (p2, True)):
        x, y, w, h = p
        pts = [(x + rx * w, y + ry * h) for rx, ry in rel]
        if connect:
            order = [3, 0, 1, 2, 4]
            dashed(d, [pts[i] for i in order], RED, width=4)
        for (px, py), nm in zip(pts, names):
            d.ellipse((px - 9, py - 9, px + 9, py + 9), fill=INK)
            f = ImageFont.truetype(FONT, 24); tw = d.textlength(nm, font=f)
            d.rectangle((px - tw / 2 - 3, py + 13, px + tw / 2 + 3, py + 40), fill='white')
            small(d, px, py + 12, nm, size=24, color=INK)
    label(d, cx, l1, [('Como ', 0), ('PARECE', 1)])
    label(d, cx, l2, [('Como ', 0), ('É', 1)])
    small(d, cx, fy, 'Não é nicho. É linha.')


ARTES = [
    ('1-constancia', '8cee471e', (520, 690, 1050, 1320), arte_constancia),
    ('2-vitrine', 'ed922406', (520, 690, 1050, 1320), arte_vitrine),
    ('3-80-20', '55123387', (520, 690, 1050, 1320), arte_pareto),
    ('4-costura', '6a43a311', (30, 690, 560, 1320), arte_costura),
]

for name, photo, box, fn in ARTES:
    img = card(base(photo), box)
    fn(ImageDraw.Draw(img), box)
    img.convert('RGB').save(f'{OUT}/arte-{name}.jpg', quality=92)
    print('ok', name)
