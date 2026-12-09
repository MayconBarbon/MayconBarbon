/*
 * Página de oferta — Curso Storymaker Oficial
 * Lê window.SITE_CONFIG.curso (../assets/js/config.js):
 *   curso: { titulo, preco, checkout, ofertaUrl, garantiaDias }
 * - checkout vazio: os botões de compra aparecem como "Em breve" (sem link).
 * - checkout preenchido: o botão leva ao checkout da Kiwify repassando
 *   os parâmetros utm_* (e src/sck) que vieram no endereço desta página.
 */
(function () {
  "use strict";
  var cfg = window.SITE_CONFIG || {};
  var curso = cfg.curso || {};

  function brl(v) {
    return "R$ " + Number(v).toFixed(2).replace(".", ",");
  }

  // preço e garantia
  if (typeof curso.preco === "number") {
    document.querySelectorAll("[data-preco]").forEach(function (el) { el.textContent = brl(curso.preco); });
  }
  if (curso.garantiaDias) {
    document.querySelectorAll("[data-garantia]").forEach(function (el) { el.textContent = String(curso.garantiaDias); });
  }

  // repassa UTMs da página para o checkout
  function comUtm(url) {
    var params = new URLSearchParams(window.location.search);
    var manter = new URLSearchParams();
    params.forEach(function (valor, chave) {
      if (/^utm_/.test(chave) || chave === "src" || chave === "sck") manter.set(chave, valor);
    });
    var qs = manter.toString();
    if (!qs) return url;
    try {
      var u = new URL(url);
      manter.forEach(function (valor, chave) { u.searchParams.set(chave, valor); });
      return u.toString();
    } catch (e) {
      return url + (url.indexOf("?") === -1 ? "?" : "&") + qs;
    }
  }

  var checkout = (curso.checkout || "").trim();
  document.querySelectorAll("[data-comprar]").forEach(function (a) {
    if (checkout) {
      a.href = comUtm(checkout);
      a.addEventListener("click", function () {
        if (typeof window.fbq === "function") {
          window.fbq("track", "InitiateCheckout", { value: curso.preco || 49.9, currency: "BRL" });
        }
      });
    } else {
      // primeiro botão (topo) continua rolando até o preço; o do card vira "Em breve"
      if (a.closest(".of-oferta")) {
        var off = document.createElement("span");
        off.className = a.className + " btn--off";
        off.setAttribute("aria-disabled", "true");
        off.textContent = "Em breve";
        a.replaceWith(off);
      }
    }
  });

  // VSL: quando data-vsl tiver o endereço do vídeo, troca a capa por um player
  var player = document.querySelector("[data-vsl]");
  var src = player && player.getAttribute("data-vsl");
  if (player && src) {
    var capa = player.querySelector("img");
    var aviso = player.querySelector(".of-player__aviso");
    if (aviso) aviso.remove();
    var botao = document.createElement("button");
    botao.className = "of-player__play";
    botao.type = "button";
    botao.innerHTML = '<span aria-hidden="true"></span><b class="sr">Assistir ao vídeo de apresentação</b>';
    player.appendChild(botao);
    botao.addEventListener("click", function () {
      var v = document.createElement("video");
      v.src = src;
      v.controls = true;
      v.autoplay = true;
      v.playsInline = true;
      if (capa) v.poster = capa.src;
      player.innerHTML = "";
      player.appendChild(v);
    });
  }

  // contato no rodapé
  var contato = document.querySelector("[data-of-contato]");
  if (contato) {
    var partes = [];
    if (cfg.emailContato) partes.push('Contato: <a href="mailto:' + cfg.emailContato + '">' + cfg.emailContato + "</a>");
    if (cfg.instagram) partes.push('<a href="' + cfg.instagram + '" rel="noopener">Instagram</a>');
    if (partes.length) contato.innerHTML = partes.join(" · ");
    else contato.remove();
  }
})();
