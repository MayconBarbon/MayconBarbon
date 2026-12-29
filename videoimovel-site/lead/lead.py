"""Formulário-questionário de materiais gratuitos.
Envia para o formulário Contact Form 7 id 223 (fica no Flamingo e vai por e-mail ao admin).
Sem '&&' no JS (o WordPress estraga)."""
CSS = """
.vi-lead{max-width:540px;margin:28px auto 0;text-align:left;background:#13223a;color:#f4f5f8;border:1px solid rgba(244,245,248,.12);border-radius:20px;padding:26px}
.vi-lead form{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.vi-lead label{display:grid;gap:6px;font:600 .86rem/1.2 Inter,system-ui,sans-serif;color:#c9cfda}
.vi-lead label.full,.vi-lead .full{grid-column:1/-1}
.vi-lead input,.vi-lead select{width:100%;min-height:46px;padding:0 14px;border-radius:12px;border:1px solid rgba(244,245,248,.18);background:#0a1322;color:#f4f5f8;font:400 1rem Inter,system-ui,sans-serif;box-sizing:border-box}
.vi-lead input:focus,.vi-lead select:focus{outline:2px solid #2cc6b8;outline-offset:1px}
.vi-lead .ck{display:flex;gap:10px;align-items:flex-start;font-weight:400;color:#a7b0c0;font-size:.84rem;line-height:1.4}
.vi-lead .ck input{width:18px;min-height:18px;height:18px;margin-top:2px;flex:none;accent-color:#2cc6b8}
.vi-lead button{min-height:52px;border:0;border-radius:999px;background:#2cc6b8;color:#06231f;font:700 1rem Manrope,Inter,sans-serif;cursor:pointer}
.vi-lead button[disabled]{opacity:.6;cursor:wait}
.vi-lead .msg{margin:0;font-size:.9rem;color:#ff9b9b}
.vi-lead .msg:empty{display:none}
.vi-lead .priv{margin:0;font-size:.78rem;color:#8a93a3}
.vi-lead .ok{text-align:center}
.vi-lead .ok[hidden]{display:none}
.vi-lead .ok p{margin:0 0 14px;color:#c9cfda}
.vi-lead .ok a{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:0 26px;border-radius:999px;background:#2cc6b8;color:#06231f;font:700 1rem Manrope,Inter,sans-serif;text-decoration:none}
@media (max-width:560px){.vi-lead form{grid-template-columns:1fr}.vi-lead{padding:20px}}
"""

def form(uid, material, pdf, button, event):
    return f"""<div class="vi-lead" id="{uid}">
  <form novalidate>
    <label>Nome<input name="nome" autocomplete="name" required></label>
    <label>E-mail<input name="email" type="email" autocomplete="email" required></label>
    <label>WhatsApp<input name="whatsapp" type="tel" autocomplete="tel" placeholder="(19) 99999-9999" required></label>
    <label>Instagram<input name="instagram" placeholder="@seuperfil" required></label>
    <label>Você é<select name="perfil" required><option value="">Selecione</option><option>Corretor(a)</option><option>Imobiliária</option><option>Construtora ou incorporadora</option><option>Proprietário(a)</option><option>Anfitrião de temporada</option><option>Outro</option></select></label>
    <label>Imóveis anunciados por mês<select name="volume" required><option value="">Selecione</option><option>1 a 2</option><option>3 a 5</option><option>6 a 15</option><option>Mais de 15</option><option>Ainda não anuncio</option></select></label>
    <label class="ck full"><input type="checkbox" name="aceite" value="sim">Aceito receber contato da Vídeo Imóvel pelo WhatsApp ou e-mail sobre os serviços.</label>
    <p class="msg full" role="alert"></p>
    <button class="full" type="submit">{button}</button>
    <p class="priv full">Usamos seus dados só para enviar o material e falar sobre os serviços da Vídeo Imóvel. Veja a <a href="/politica-de-privacidade/" style="color:#2cc6b8">política de privacidade</a>.</p>
  </form>
  <div class="ok" hidden><p>Pronto! O seu material está liberado.</p><a href="{pdf}" target="_blank" rel="noopener">Abrir {material} (PDF)</a></div>
</div>
<script>(function(){{var box=document.getElementById('{uid}');if(!box)return;var f=box.querySelector('form'),m=box.querySelector('.msg'),b=box.querySelector('button');
f.addEventListener('submit',function(ev){{ev.preventDefault();m.textContent='';
var d={{}};['nome','email','whatsapp','instagram','perfil','volume'].forEach(function(k){{d[k]=(f.elements[k].value||'').trim()}});
var miss=['nome','email','whatsapp','instagram','perfil','volume'].filter(function(k){{return !d[k]}});
if(miss.length){{m.textContent='Preencha todos os campos para liberar o material.';f.elements[miss[0]].focus();return}}
if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(d.email)){{m.textContent='Confira o e-mail.';f.elements.email.focus();return}}
if(d.whatsapp.replace(/\\D/g,'').length<10){{m.textContent='Confira o WhatsApp com DDD.';f.elements.whatsapp.focus();return}}
var ac=f.elements.aceite.checked?'sim':'não';
var fd=new FormData();fd.append('_wpcf7','223');fd.append('_wpcf7_unit_tag','wpcf7-f223-o1');fd.append('_wpcf7_locale','pt_BR');fd.append('_wpcf7_container_post','0');
fd.append('your-name',d.nome);fd.append('your-email',d.email);
fd.append('your-subject','Download: {material} · '+d.nome+' · '+d.whatsapp+' · '+d.instagram);
fd.append('your-message','Material: {material}\\nNome: '+d.nome+'\\nE-mail: '+d.email+'\\nWhatsApp: '+d.whatsapp+'\\nInstagram: '+d.instagram+'\\nPerfil: '+d.perfil+'\\nImóveis por mês: '+d.volume+'\\nAceita contato sobre os serviços: '+ac+'\\nPágina: '+location.href);
b.disabled=true;b.textContent='Enviando…';
fetch('/wp-json/contact-form-7/v1/contact-forms/223/feedback',{{method:'POST',body:fd}}).then(function(r){{return r.json()}}).then(function(j){{
if(j.status==='mail_sent'||j.status==='mail_failed'){{f.hidden=true;box.querySelector('.ok').hidden=false;if(typeof gtag==='function'){{gtag('event','{event}',{{method:'formulario',perfil:d.perfil}})}}if(typeof fbq==='function'){{fbq('track','Lead',{{content_name:'{material}'}})}}}}
else{{m.textContent='Não foi possível enviar agora. Tente de novo ou fale com a gente no WhatsApp (19) 99861-2626.';b.disabled=false;b.textContent='{button}'}}
}}).catch(function(){{m.textContent='Sem conexão. Tente de novo em instantes.';b.disabled=false;b.textContent='{button}'}})}})}})();</script>"""
