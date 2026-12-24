import re,os,json,glob,shutil,html,zipfile
from urllib.parse import quote,unquote
os.chdir(os.path.dirname(os.path.abspath(__file__)));S='paginas-originais/';OUT='../site';shutil.rmtree(OUT,ignore_errors=True)
B='https://cursodecelebrantes.com.br';SLUG='curso-de-celebrante-de-casamento-rj-janeiro-2027';URL=f'{B}/artigos/{SLUG}/'
WA='https://wa.me/5521996749233?text='+quote('Oi, Rafael! Quero garantir minha vaga na turma presencial do dia 21/01.',safe='/')
def w(p,t):
    p=os.path.join(OUT,p);os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'w',encoding='utf8',newline='').write(t)
def one(t,a,b):
    assert t.count(a)==1,(a,t.count(a));return t.replace(a,b)
pages={}
for f in glob.glob(S+'*.html'):
    n=os.path.basename(f);t=open(f,encoding='utf8',newline='').read();o=t
    for a,b in [('17 de dezembro de 2026','21 de janeiro de 2027'),('das 8h30 às 18h','das 8h30 às 20h'),('<b>8h30 às 18h</b>','<b>8h30 às 20h</b>'),
      ('17/12/2026','21/01/2027'),('17/12','21/01'),('2026-12-17T08:30','2027-01-21T08:30'),('2026-12-17T18:00','2027-01-21T20:00'),('umo curso online','um curso online'),
      ('<p>Turma presencial quinta, 21/01, no Recreio.',f'<p><a href="/artigos/{SLUG}/">Turma presencial quinta, 21/01, no Recreio</a>.')]: t=t.replace(a,b)
    pages[n]=(o,t)
# presencial ou online
n='artigos__curso-de-celebrante-presencial-ou-online__.html';tpl,t=pages[n]
t=one(t,'As informações de inscrição são enviadas pelo WhatsApp.',f'<a href="/artigos/{SLUG}/">Veja tudo sobre a turma de janeiro</a>.')
t=one(t,'"dateModified": "2026-11-25"','"dateModified": "2026-12-24"');t=one(t,'Atualizado em 25 de novembro de 2026','Atualizado em 24 de dezembro de 2026')
pages[n]=(tpl,t)
# indice
n='artigos__.html';o,t=pages[n]
card=f'<a class="card" href="/artigos/{SLUG}/"><img src="/assets/album-turma-aula.jpg" alt="Turma do curso presencial de celebrante de casamento" loading="lazy"><div><span class="eyebrow">Turma de janeiro de 2027</span><h2>Curso de celebrante de casamento no Rio: turma presencial em 21 de janeiro</h2><p>Um dia inteiro no Recreio, das 8h30 às 20h. O que você aprende e como garantir a vaga.</p></div></a>'
t=one(t,'<section class="listing"><div class="wrap"><div class="related-grid">','<section class="listing"><div class="wrap"><div class="related-grid">'+card);pages[n]=(o,t)
# artigo novo
faq=[('Quando é o próximo curso de celebrante de casamento no Rio de Janeiro?','Quinta-feira, 21 de janeiro de 2027, das 8h30 às 20h, no Recreio dos Bandeirantes, Rio de Janeiro.'),
('Preciso ter experiência?','Não. O curso começa do zero, explicando o papel do celebrante. E serve também pra quem já celebra e quer crescer.'),
('O curso tem certificado?','Tem. Você recebe certificado de conclusão de curso livre, válido em todo o Brasil. Ele não é diploma universitário nem autorização religiosa ou de cartório.'),
('Quanto custa o curso presencial?','O valor e as formas de pagamento eu passo pelo WhatsApp. Quem já fez o curso online paga metade no presencial.'),
('Moro fora do Rio. Posso fazer?','Pode. Como tudo acontece em um dia, dá pra se programar pra vir. Se não der, o curso online tem o mesmo conteúdo central e você faz de onde estiver.'),
('Vou conseguir clientes depois do curso?','O curso te ensina a divulgar, montar proposta e fechar. Mas eu não prometo renda automática. Quem coloca em prática começa a ser chamado.')]
T='Curso de celebrante de casamento no RJ: janeiro de 2027';H='Curso de celebrante de casamento no Rio: turma presencial em 21 de janeiro de 2027'
D='Curso presencial de celebrante de casamento no Recreio, Rio de Janeiro, em 21/01/2027, das 8h30 às 20h. Veja o que você aprende e garanta a sua vaga.'
IMG=B+'/assets/album-turma-aula.jpg'
body=open('artigo-janeiro-2027.html',encoding='utf8').read().replace('@WA@',WA).replace('@FAQ@','\n'.join(f'<h3>{q}</h3>\n<p>{a}</p>' for q,a in faq))
words=len(re.sub('<[^>]+>',' ',body).split());mins=round(words/200)
toc=[('para-quem','Pra quem é'),('o-que-aprende','O que você aprende'),('presencial','Por que presencial'),('incluso','O que está incluído'),('professor','Quem dá a aula'),('inscricao','Como garantir a vaga'),('duvidas','Dúvidas')]
P={"@type":"Person","name":"Rafael Lessa","url":B+"/sobre/"}
ld=[{"@context":"https://schema.org","@type":"BlogPosting","headline":H,"description":D,"datePublished":"2026-12-24","dateModified":"2026-12-24","author":P,"publisher":P,"mainEntityOfPage":URL,"image":IMG,"inLanguage":"pt-BR"},
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},
{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":x,"item":u} for i,(x,u) in enumerate([("Início",B+"/"),("Artigos",B+"/artigos/"),("Turma de janeiro de 2027",URL)])]}]
t=pages['artigos__curso-de-celebrante-presencial-ou-online__.html'][1]
t=t.replace(B+'/artigos/curso-de-celebrante-presencial-ou-online/',URL)
t=one(t,'<title>Curso de celebrante presencial ou online: qual escolher? | Rafael Lessa</title>',f'<title>{T}</title>')
t=t.replace('Compare curso presencial, curso online gravado e mentoria individual para escolher a formação de celebrante que combina com sua rotina.',D)
t=t.replace('content="Curso de celebrante presencial ou online: qual escolher?"',f'content="{H}"')
t=t.replace(f'content="{B}/assets/aluno-certificado-valber.webp"',f'content="{IMG}"')
t=re.sub(r'<script type="application/ld\+json">.*?</script>',lambda m:'\n'.join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False)+'</script>' for x in ld),t,count=1,flags=re.S)
t=re.sub(r'<div class="inner">.*?</div></div></section><div class="wrap content">.*?</aside></div>',lambda m:f'<div class="inner"><span class="eyebrow">Turma de janeiro de 2027</span><h1>{H}</h1><p class="dek">Um dia inteiro no Recreio dos Bandeirantes, das 8h30 às 20h, pra aprender a celebrar e a ser chamado.</p><p class="meta">Por Rafael Lessa · Publicado em 24 de dezembro de 2026 · Leitura de {mins} minutos</p></div></div></section><div class="wrap content">'+body.strip()+'<aside class="toc"><strong>Neste artigo</strong>'+''.join(f'<a href="#{i}">{x}</a>' for i,x in toc)+'</aside></div>',t,count=1,flags=re.S)
t=re.sub(r'<div class="related-grid">.*?</div></div></section></main>','<div class="related-grid"><a class="card" href="/artigos/precisa-curso-certificado-para-ser-celebrante/"><span class="eyebrow">Formação e certificado</span><h3>Precisa de curso ou certificado para ser celebrante de casamento?</h3></a><a class="card" href="/artigos/quanto-ganha-um-celebrante-de-casamentos/"><span class="eyebrow">Mercado e remuneração</span><h3>Quanto ganha um celebrante de casamentos? Valores, custos e realidade da profissão</h3></a><a class="card" href="/artigos/curso-de-celebrante-presencial-ou-online/"><span class="eyebrow">Escolha da formação</span><h3>Curso de celebrante presencial ou online: qual escolher?</h3></a></div></div></section></main>',t,count=1,flags=re.S)
t=one(t,f'<a href="/artigos/{SLUG}/">Turma presencial quinta, 21/01, no Recreio</a>','<a href="/presencial/">Turma presencial quinta, 21/01, no Recreio</a>')
w(f'artigos/{SLUG}/index.html',t);art=t
for n,(o,t) in sorted(pages.items()):
    if o!=t:
        p='index.html' if n=='home.html' else unquote(n[:-5]).replace('__','/')+'index.html'
        w(p,t);print('mudou',p)
s=open(S+'cursodecelebrantes.com.br-sitemap.xml',encoding='utf8').read()
w('sitemap.xml',one(s,f'<url><loc>{B}/artigos/</loc></url>',f'<url><loc>{B}/artigos/</loc><lastmod>2026-12-24</lastmod></url>\n<url><loc>{URL}</loc><lastmod>2026-12-24</lastmod></url>'))
z='../site-curso.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as Z:
    for r,_,fs in os.walk(OUT):
        for f in fs: Z.write(os.path.join(r,f),os.path.relpath(os.path.join(r,f),OUT))
# checagens
allt=[(r+'/'+f,open(r+'/'+f,encoding='utf8').read()) for r,_,fs in os.walk(OUT) for f in fs]
for p,t in allt:
    for bad in ['17/12','17 de dezembro','2026-12-17','às 18h','T18:00']: assert bad not in t,(p,bad)
    for j in re.findall(r'(?s)<script type="application/ld\+json">(.*?)</script>',t): json.loads(j)
assert '—' not in art and '@WA@' not in art
known={u.strip().replace(B,'') for u in open(S+'urls.txt')}|{f'/artigos/{SLUG}/'}
print('links ruins',[h for h in re.findall(r'href="(/[^"#?]*)',art) if not h.startswith('/assets') and h not in known])
print('ids',[i for i,_ in toc if f'id="{i}"' not in art]);print('palavras',words,'title',len(T),'desc',len(D),'arquivos',len(allt))
