# Junta base.html, as fontes e as 40 fichas completas em um arquivo só: prototipo.html
import base64,json,sys,pathlib
d=pathlib.Path(__file__).parent; f=pathlib.Path(sys.argv[1])
F=[x for x in json.load(open(d.parent/'acervo/fichas.json')) if x.get('producao')]
L=[dict(id=x['id'],n=x['nome'],f=x['formato'],r=x['mostra_o_rosto'],s=x['sentimento'],t=x['tempo'],q=x['por_que_prende'],e=x['esqueleto'],x=x['exemplo'],c=x['cuidado'],p=x['producao'],h=x['referencia']['perfil'],u=x['referencia']['url'],v=x['referencia']['views'].replace('.',',').replace('M',' mi')) for x in F]
b=lambda n:base64.b64encode((f/n).read_bytes()).decode()
s=(d/'base.html').read_text().replace('%%FICHAS%%',json.dumps(L,ensure_ascii=False).replace('</','<\\/')).replace('%%ANTON%%',b('anton.woff2')).replace('%%INTER%%',b('inter.woff2'))
(d/'prototipo.html').write_text(s); print(len(L),len(s)//1024,'KB')
