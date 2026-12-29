import json,re,html,subprocess,sys,os
sys.path.insert(0,os.path.dirname(__file__)); from pages import PAGES
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src=open(ROOT+'/ia/src.html').read()
ROOTCSS=re.search(r':root\{[^}]*\}',src).group(0)
P=json.loads(subprocess.run(['node','-e',"eval(require('fs').readFileSync('%s/ia/prompts.js','utf8').replace(/const |let /g,'var '));console.log(JSON.stringify(VI_PROMPTS))"%ROOT],capture_output=True,text=True).stdout)
P={p['id']:p for p in P}
LOGO='https://videoimovel.com.br/wp-content/uploads/2026/11/vi-logo-mark.png'
CSS=ROOTCSS+"""
.vi-seo *{box-sizing:border-box}
.vi-seo{background:var(--bg);color:var(--fg);font:17px/1.65 var(--fb);-webkit-font-smoothing:antialiased}
.vi-seo h1,.vi-seo h2,.vi-seo h3{font-family:var(--fd);letter-spacing:-.025em;line-height:1.15;margin:0}
.vi-seo a{color:inherit}
.vi-seo .wrap{max-width:1100px;margin:0 auto;padding:0 18px}
.vi-seo .nav{position:sticky;top:0;z-index:20;background:rgba(251,251,253,.9);backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
.vi-seo .nav .wrap{display:flex;align-items:center;justify-content:space-between;height:60px;gap:16px}
.vi-seo .brand{display:flex;align-items:center;gap:10px;font:800 17px var(--fd);text-decoration:none}
.vi-seo .nav ul{display:flex;gap:22px;list-style:none;margin:0;padding:0;font-size:.92rem}
.vi-seo .nav ul a{text-decoration:none;color:var(--muted)}
@media (max-width:760px){.vi-seo .nav ul{display:none}}
.vi-seo .btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;font:700 .95rem var(--fd);padding:13px 22px;border-radius:999px;border:0;cursor:pointer;text-decoration:none}
.vi-seo .btn-p{background:var(--brand);color:var(--brand-fg)}
.vi-seo .btn-a{background:var(--accent);color:#04201d}
.vi-seo .btn-g{background:transparent;color:var(--fg);border:1px solid var(--line)}
.vi-seo .btn-s{padding:9px 14px;font-size:.85rem}
.vi-seo .eyebrow{font:700 .78rem var(--fd);letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin:0 0 14px}
.vi-seo .crumbs{font-size:.82rem;color:var(--muted);margin:24px 0 0}
.vi-seo .crumbs a{color:var(--muted)}
.vi-seo .hero{padding:clamp(28px,6vw,72px) 0 clamp(24px,4vw,40px)}
.vi-seo .hero h1{font-size:clamp(2rem,5vw,3.3rem);max-width:18ch}
.vi-seo .hero .lead{font-size:clamp(1.05rem,1.6vw,1.2rem);color:var(--muted);max-width:62ch;margin:18px 0 24px}
.vi-seo .grid{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:48px;align-items:start;padding-bottom:56px}
@media (max-width:900px){.vi-seo .grid{grid-template-columns:1fr;gap:28px}}
.vi-seo article h2{font-size:clamp(1.4rem,2.6vw,1.8rem);margin:42px 0 14px}
.vi-seo article h2:first-child{margin-top:0}
.vi-seo article p{margin:0 0 16px;max-width:68ch}
.vi-seo article ul{margin:0 0 18px;padding-left:22px;max-width:68ch}
.vi-seo article li{margin:0 0 8px}
.vi-seo .tip{border-left:3px solid var(--accent);background:color-mix(in srgb,var(--accent) 9%,transparent);padding:14px 18px;border-radius:0 14px 14px 0;margin:22px 0;max-width:68ch}
.vi-seo .pbox{border:1px solid var(--line);border-radius:18px;background:var(--card);box-shadow:var(--shadow);margin:20px 0 26px;overflow:hidden}
.vi-seo .pbox header{padding:18px 20px 12px}
.vi-seo .pbox h3{font-size:1.08rem}
.vi-seo .pbox header p{margin:6px 0 0;color:var(--muted);font-size:.93rem}
.vi-seo .pbox pre{margin:0;padding:16px 20px;background:var(--band);font:400 .84rem/1.55 ui-monospace,Menlo,Consolas,monospace;white-space:pre-wrap;max-height:260px;overflow:auto;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.vi-seo .pbox pre b{color:var(--accent);font-weight:600}
.vi-seo .pbox .acts{display:flex;gap:10px;flex-wrap:wrap;padding:14px 20px}
.vi-seo aside{position:sticky;top:84px;display:grid;gap:16px}
.vi-seo .side{border:1px solid var(--line);border-radius:18px;padding:20px;background:var(--card)}
.vi-seo .side h3{font-size:1.02rem;margin-bottom:8px}
.vi-seo .side p{margin:0 0 14px;font-size:.92rem;color:var(--muted)}
.vi-seo .side.dark{background:var(--ink);color:var(--ink-fg);border-color:var(--ink)}
.vi-seo .side.dark p{color:var(--ink-muted)}
.vi-seo .side ul{list-style:none;padding:0;margin:0;display:grid;gap:8px;font-size:.92rem}
.vi-seo .side ul a{color:var(--accent);text-decoration:none;font-weight:600}
.vi-seo .faq{background:var(--band);padding:56px 0}
.vi-seo .faq h2{font-size:clamp(1.5rem,3vw,2.1rem);margin-bottom:20px}
.vi-seo details{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 20px;margin:0 0 10px;max-width:820px}
.vi-seo summary{font:700 1rem var(--fd);cursor:pointer}
.vi-seo details p{margin:10px 0 0;color:var(--muted)}
.vi-seo .final{background:var(--ink);color:var(--ink-fg);padding:56px 0;text-align:center}
.vi-seo .final h2{font-size:clamp(1.6rem,3.4vw,2.4rem);max-width:24ch;margin:0 auto 12px}
.vi-seo .final p{color:var(--ink-muted);max-width:58ch;margin:0 auto 22px}
.vi-seo .final .acts{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.vi-seo .final .btn-g{color:var(--ink-fg);border-color:rgba(244,245,248,.3)}
.vi-seo footer{padding:26px 0;font-size:.82rem;color:var(--muted);border-top:1px solid var(--line)}
.vi-seo footer .wrap{display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between}
.vi-seo .toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%) translateY(20px);opacity:0;background:var(--ink);color:#fff;padding:10px 18px;border-radius:999px;font-size:.9rem;transition:.2s;pointer-events:none;z-index:50}
.vi-seo .toast.on{opacity:1;transform:translateX(-50%) translateY(0)}
"""
def esc(s): return html.escape(s,quote=False)
def tpl(p):
    lab={f['k']:f['l'] for f in p['f']}
    t=esc(p['p'])
    return re.sub(r'\{(\w+)\}',lambda m:'<b>['+esc(lab.get(m.group(1),m.group(1)))+']</b>',t)
def plain(p):
    lab={f['k']:f['l'] for f in p['f']}
    return re.sub(r'\{(\w+)\}',lambda m:'['+lab.get(m.group(1),m.group(1))+']',p['p'])
def pbox(pid):
    p=P[pid]
    return f'''<div class="pbox"><header><h3>{esc(p['t'])}</h3><p>{esc(p['d'])}</p></header>
<pre data-copy>{tpl(p)}</pre>
<div class="acts"><button class="btn btn-p btn-s" type="button" data-cp>Copiar comando</button><a class="btn btn-g btn-s" href="/ia-para-corretores/#{pid}">Preencher na Central →</a></div></div>'''
JS="""<script>(function(){var t=document.getElementById('vi-toast');function toast(m){t.textContent=m;t.classList.add('on');clearTimeout(t._h);t._h=setTimeout(function(){t.classList.remove('on')},1800)}
[].forEach.call(document.querySelectorAll('[data-cp]'),function(b){b.addEventListener('click',function(){var pre=b.closest('.pbox').querySelector('pre');var tx=pre.innerText;
var fb=function(){var a=document.createElement('textarea');a.value=tx;document.body.appendChild(a);a.select();try{document.execCommand('copy')}catch(e){}document.body.removeChild(a);toast('Comando copiado. Troque o que está entre colchetes.')};
if(navigator.clipboard){navigator.clipboard.writeText(tx).then(function(){toast('Comando copiado. Troque o que está entre colchetes.')},fb)}else{fb()}
if(typeof gtag==='function'){gtag('event','copy_prompt_seo',{page:location.pathname})}})})})();</script>"""
def build(pg):
    T={x['slug']:x for x in PAGES}
    url='https://videoimovel.com.br/'+pg['slug']+'/'
    body=[]
    for kind,val in pg['body']:
        if kind=='h2': body.append(f'<h2>{esc(val)}</h2>')
        elif kind=='p': body.append(f'<p>{val}</p>')
        elif kind=='ul': body.append('<ul>'+''.join(f'<li>{i}</li>' for i in val)+'</ul>')
        elif kind=='tip': body.append(f'<div class="tip">{val}</div>')
        elif kind=='prompt': body.append(pbox(val))
    rel=''.join(f'<li><a href="/{s}/">{esc(T[s]["h1"])}</a></li>' for s in pg['related'])
    faq=''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in pg['faq'])
    ld=[{"@context":"https://schema.org","@type":"WebPage","name":pg['h1'],"description":pg['meta'],"url":url,"inLanguage":"pt-BR","publisher":{"@type":"Organization","name":"Vídeo Imóvel","url":"https://videoimovel.com.br/"}},
        {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in pg['faq']]},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Vídeo Imóvel","item":"https://videoimovel.com.br/"},{"@type":"ListItem","position":2,"name":"IA para corretores","item":"https://videoimovel.com.br/ia-para-corretores/"},{"@type":"ListItem","position":3,"name":pg['h1'],"item":url}]}]
    out=f'''<!-- wp:html -->
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&family=Inter:wght@400;500;600&display=swap">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<div class="vi-seo">
<header class="nav"><div class="wrap"><a class="brand" href="/"><img src="{LOGO}" alt="" width="30" height="24">Vídeo Imóvel</a>
<ul><li><a href="/ia-para-corretores/">Central de IA</a></li><li><a href="/#planos">Vídeos para imóveis</a></li><li><a href="/assinatura/">Assinatura</a></li><li><a href="/blog/">Blog</a></li></ul>
<a class="btn btn-p btn-s" href="{pg['cta'][1]}">Usar grátis</a></div></header>
<div class="wrap"><p class="crumbs"><a href="/">Vídeo Imóvel</a> › <a href="/ia-para-corretores/">IA para corretores</a> › {esc(pg['h1'])}</p></div>
<section class="hero"><div class="wrap"><p class="eyebrow">{esc(pg['eyebrow'])}</p><h1>{esc(pg['h1'])}</h1><p class="lead">{esc(pg['lead'])}</p>
<a class="btn btn-a" href="{pg['cta'][1]}">{esc(pg['cta'][0])}</a></div></section>
<div class="wrap grid"><article>{''.join(body)}</article>
<aside><div class="side dark"><h3>Central de IA para Corretores</h3><p>26 comandos gratuitos, com campos para preencher e exemplos. Sem cadastro.</p><a class="btn btn-a btn-s" href="/ia-para-corretores/">Abrir a Central</a></div>
<div class="side"><h3>Fotos do imóvel viram vídeo</h3><p>Envie as fotos, inclusive de celular, e receba o vídeo pronto de 48 horas a 5 dias. A partir de R$ 139,50.</p><a class="btn btn-p btn-s" href="/#planos">Ver planos de vídeo</a></div>
<div class="side"><h3>Leia também</h3><ul>{rel}<li><a href="/guia-fotos-celular/">Guia grátis de fotos pelo celular</a></li></ul></div></aside></div>
<section class="faq"><div class="wrap"><h2>Perguntas frequentes</h2>{faq}</div></section>
<section class="final"><div class="wrap"><h2>Texto pronto. Agora, um vídeo à altura do imóvel.</h2><p>Transformamos as fotos do imóvel em vídeo com movimento, trilha e o seu contato. Vertical ou horizontal, à sua escolha.</p>
<div class="acts"><a class="btn btn-a" href="/#planos">Ver planos de vídeo</a><a class="btn btn-g" href="https://wa.me/5519998612626?text=Ol%C3%A1!%20Vim%20pela%20Central%20de%20IA%20e%20quero%20um%20v%C3%ADdeo%20do%20meu%20im%C3%B3vel." target="_blank" rel="noopener">Falar no WhatsApp</a></div></div></section>
<footer><div class="wrap"><span>© Vídeo Imóvel · Atendimento em todo o Brasil, das 8h às 20h</span><span>ChatGPT, Claude e Gemini são marcas de seus respectivos donos. A Vídeo Imóvel não tem vínculo com essas empresas.</span></div></footer>
<div class="toast" id="vi-toast" role="status"></div>
</div>
{JS}
<!-- /wp:html -->
'''
    assert '&&' not in out, pg['slug']
    return out
if __name__=='__main__':
    os.makedirs(os.path.dirname(__file__)+'/out',exist_ok=True)
    for pg in PAGES:
        o=build(pg); open(os.path.dirname(__file__)+f"/out/{pg['slug']}.html",'w').write(o)
        words=len(re.sub(r'<[^>]+>',' ',re.sub(r'<style.*?</style>|<script.*?</script>','',o,flags=re.S)).split())
        print(pg['slug'],len(o),'palavras',words)
