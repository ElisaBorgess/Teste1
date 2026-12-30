# Junta base.html, as fontes e o acervo inteiro e conteudo.json em um arquivo só: prototipo.html
import base64,json,sys,pathlib
d=pathlib.Path(__file__).parent; f=pathlib.Path(sys.argv[1])
F=[x for x in json.load(open(d.parent/'acervo/fichas.json')) ]
L=[dict(id=x['id'],n=x['nome'],f=x['formato'],r=x['mostra_o_rosto'],s=x['sentimento'],t=x['tempo'],q=x['por_que_prende'],e=x['esqueleto'],k=x['papeis'],x=x['exemplo'],c=x['cuidado'],p=x.get('producao'),m=x['mais_de_1_milhao'],pl=x['pilar'],h=x['referencia']['perfil'],u=x['referencia']['url'],v=x['referencia']['views'].replace('.',',').replace('M',' mi').replace('K',' mil')) for x in F]
b=lambda n:base64.b64encode((f/n).read_bytes()).decode()
j=lambda n:json.dumps(json.load(open(n)),ensure_ascii=False).replace('</','<\\/')
s=(d/'base.html').read_text().replace('%%FICHAS%%',json.dumps(L,ensure_ascii=False).replace('</','<\\/')).replace('%%GANCHOS%%',j(d.parent/'acervo/ganchos.json')).replace('%%ROTEIROS%%',j(d.parent/'acervo/roteiros.json')).replace('%%CONTEUDO%%',j(d/'conteudo.json')).replace('%%ANTON%%',b('anton.woff2')).replace('%%INTER%%',b('inter.woff2'))
(d/'prototipo.html').write_text(s); print(len(L),len(s)//1024,'KB')
