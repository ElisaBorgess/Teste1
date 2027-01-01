# Gera pacote-vendas.zip: a página pronta para o projeto separado de vendas no Lovable
import json, math, re, sys, zipfile
from pathlib import Path

D = Path(__file__).parent
SITE, SISTEMA, CONTATO = sys.argv[1], 'https://usecostura.lovable.app', sys.argv[2]
h = (D / 'base.html').read_text()
p = (D.parent / 'sistema/prototipo/base.html').read_text()
corte = lambda a, z: p[p.index(a):p.index(z)]
lib = corte('const T=[', 'document.getElementById') + corte('function bloco', 'const remendo') + corte('const quad=', 'const amostra')
usadas = ['hoje', 'ideias', 'escrever', 'gravar', 'perfil', 'modelos', 'dias', 'nav-Hoje', 'nav-Criar', 'nav-Perfil', 'nav-Ideias', 'nav-Aprender']
selo = 'M' + 'L'.join(f'{60+r*math.cos(a):.1f} {60+r*math.sin(a):.1f}' for k in range(48) for r, a in [(59 if k % 2 else 53, k * math.pi / 24)]) + 'Z'
fontes = "@font-face{font-family:Anton;font-display:swap;src:url(/vendas/anton.woff2)}@font-face{font-family:Inter;font-weight:100 900;font-display:swap;src:url(/vendas/inter.woff2)}"
titulo = 'Costura: poste tudo o que você gosta sem o seu perfil virar uma bagunça'
desc = 'Escolha os seus assuntos e receba a ideia, a primeira frase e o passo a passo do vídeo. Mesmo que você tenha vergonha de aparecer.'
meta = (f'<title>{titulo}</title><meta name="description" content="{desc}"><link rel="canonical" href="{SITE}/">'
        f'<meta property="og:type" content="website"><meta property="og:url" content="{SITE}/"><meta property="og:title" content="{titulo}">'
        f'<meta property="og:description" content="{desc}"><meta property="og:image" content="{SITE}/vendas/og.jpg"><meta name="twitter:card" content="summary_large_image">'
        '<link rel="icon" href="/vendas/icone.svg" type="image/svg+xml"><link rel="preload" href="/vendas/anton.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/vendas/hoje.webp" as="image">')
trocas = {
    '%%FONTES%%': fontes, '%%LIB%%': lib, '%%SELO%%': selo,
    '%%IMG%%': json.dumps({k: f'/vendas/{k}.webp' for k in usadas}),
    '%%elisa%%" alt': '/vendas/elisa.webp" loading="lazy" alt',
    '<title>Costura: poste tudo o que você gosta</title>': meta,
    '<footer>': f'<footer><a href="{SISTEMA}/privacidade">{CONTATO}</a>',
}
for k, v in trocas.items():
    assert k in h, k
    h = h.replace(k, v)
assert '%%' not in h
rota = '''import { createFileRoute } from "@tanstack/react-router";

// A página de vendas é um HTML pronto, entregue inteiro pelo servidor.
export const Route = createFileRoute("/")({
  server: {
    handlers: {
      GET: async () => {
        const { PAGINA } = await import("@/lib/pagina.server");
        return new Response(PAGINA, {
          headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-cache" },
        });
      },
    },
  },
});
'''
modulo = '// Página pronta. Não editar à mão.\nexport const PAGINA: string = ' + json.dumps(h, ensure_ascii=False) + ';\n'
icone = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><circle cx="24" cy="24" r="23" fill="#D7372B"/><circle cx="24" cy="24" r="18" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="2"/>'
         '<g fill="#fff"><circle cx="18" cy="18" r="3.4"/><circle cx="30" cy="18" r="3.4"/><circle cx="18" cy="30" r="3.4"/><circle cx="30" cy="30" r="3.4"/></g></svg>')
with zipfile.ZipFile(D / 'pacote-vendas.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('src/routes/index.tsx', rota)
    z.writestr('src/lib/pagina.server.ts', modulo)
    z.writestr('public/vendas/icone.svg', icone)
    for n in usadas + ['elisa']:
        z.write(D / f'img/{n}.webp', f'public/vendas/{n}.webp')
    for n in ['anton', 'inter']:
        z.write(D / f'fontes/{n}.woff2', f'public/vendas/{n}.woff2')
    z.write(D / 'img/og.jpg', 'public/vendas/og.jpg')
Path(sys.argv[3]).mkdir(parents=True, exist_ok=True)
(Path(sys.argv[3]) / 'index.html').write_text(h)
zipfile.ZipFile(D / 'pacote-vendas.zip').extractall(sys.argv[3])
print((D / 'pacote-vendas.zip').stat().st_size // 1024, 'KB')
