// Gera ia/index.html (biblioteca estática para SEO + gerador) a partir de src.html e prompts.js
const fs=require('fs'),vm=require('vm'),D=__dirname;
const ctx={};vm.createContext(ctx);vm.runInContext(fs.readFileSync(D+'/prompts.js','utf8')+';this.C=VI_CATS;this.P=VI_PROMPTS;',ctx);
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let lib='';
for(const [k,name] of ctx.C){const ps=ctx.P.filter(p=>p.cat===k);if(!ps.length)continue;
 lib+=`<div class="cat"><h3>${esc(name)}</h3><div class="cards">`;
 for(const p of ps){let t=p.p;for(const f of p.f)t=t.split('{'+f.k+'}').join('['+f.l.toUpperCase()+']');
  lib+=`<article class="card" id="cmd-${p.id}"><h4>${esc(p.t)}</h4><p>${esc(p.d)}</p><details><summary>Ver o comando completo</summary><pre>${esc(t)}</pre></details><a class="btn btn-g btn-s use" href="#${p.id}" data-use="${p.id}">Personalizar no gerador</a></article>`}
 lib+='</div></div>'}
const faq=[
['O que é um prompt para corretor de imóveis?','É o texto que você envia para uma inteligência artificial, como o ChatGPT, explicando o que ela deve fazer. Um bom prompt diz quem a IA deve ser, quais dados usar, o que entregar e o que ela não pode inventar. Os comandos desta página já seguem essa estrutura: você só completa com os dados do imóvel ou do cliente.'],
['Como usar o ChatGPT para criar anúncios de imóveis?','Abra o "Criador de anúncio imobiliário" no gerador, preencha tipo, bairro, metragem, diferenciais, valor, público e canal, e copie o comando. Cole no ChatGPT, no Claude ou no Gemini. A resposta traz títulos, texto e diferenciais usando só as informações que você deu. Sempre revise antes de publicar.'],
['A IA pode inventar informações sobre o imóvel?','Pode, por isso os comandos pedem que a IA use apenas os dados informados e marque como [CONFIRMAR] o que estiver faltando. Mesmo assim, confira metragens, valores, condições e documentos antes de publicar. A responsabilidade pelas informações do anúncio continua sendo do corretor.'],
['Preciso pagar ou me cadastrar?','Não. A Central de IA para Corretores é gratuita e não pede cadastro. Para usar a IA você precisa de uma conta no ChatGPT, no Claude ou no Gemini, que têm versões gratuitas.'],
['Os dados que eu digito ficam salvos?','Não. O gerador monta o comando no seu próprio navegador. Nada é enviado para a Vídeo Imóvel. Os dados só saem do seu aparelho quando você cola o comando em uma IA, então evite incluir CPF, documentos ou dados sensíveis de clientes.'],
['Qual IA é melhor para o mercado imobiliário?','ChatGPT, Claude e Gemini funcionam bem com estes comandos. Vale testar o mesmo comando nas três e ficar com a resposta que soa mais natural para o seu público. O que mais muda o resultado é a qualidade dos dados que você preenche.']];
let fh='';for(const [q,a] of faq)fh+=`<details><summary>${esc(q)}</summary><p>${esc(a)}</p></details>`;
const ld={"@context":"https://schema.org","@graph":[
 {"@type":"WebApplication","name":"Central de IA para Corretores","url":"https://videoimovel.com.br/ia-para-corretores/","applicationCategory":"BusinessApplication","operatingSystem":"Web","offers":{"@type":"Offer","price":"0","priceCurrency":"BRL"},"publisher":{"@type":"Organization","name":"Vídeo Imóvel","url":"https://videoimovel.com.br/"}},
 {"@type":"FAQPage","mainEntity":faq.map(([q,a])=>({"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}}))}]};
let s=fs.readFileSync(D+'/src.html','utf8').replace('{{LIBRARY}}',lib).replace('{{FAQ}}',fh).replace('{{COUNT}}',ctx.P.length).replace('{{JSONLD}}',JSON.stringify(ld).replace(/</g,'\\u003c'));
fs.writeFileSync(D+'/index.html',s);console.log('ok',ctx.P.length,'comandos',s.length,'bytes');
