// Gerador das apresentações do curso Storymaker Oficial.
// Uso: NODE_PATH=<node_modules> node build.js aulas/aula-01.js <saida.pptx>
// Cada aula é um módulo com { meta, slides }. Ver SCHEMA.md.
const pptxgen = require("pptxgenjs");
const sharp = require("sharp");
const QR = require("qrcode");
const React = require("react");
const RDS = require("react-dom/server");
const FI = require("react-icons/fi");
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");

const ASSETS = process.env.SM_ASSETS || path.join(__dirname, "assets"); // frames/, clips/, covers/, pages/, img/
const CACHE = process.env.SM_CACHE || "/tmp/sm-cache";
fs.mkdirSync(CACHE, { recursive: true });

// ---------- Identidade ----------
// Visual da apresentação da DocMe: fundo escuro com textura, arcos laranja e branco no canto,
// títulos em Poppins ExtraBold maiúsculo (laranja + branco) e texto em Public Sans.
const C = {
  laranja: "E7570C", laranjaEsc: "C2410C", terracota: "9A3412",
  grafite: "2B2A30", grafiteEsc: "1F1E24", fundoEsc: "1B1A1F", fundo: "1C1B20",
  branco: "FFFFFF", texto: "EEECE9", suave: "ABA9B0",
  card: "26252B", card2: "323138", linha: "3C3B42", neutro: "4A4950",
};
const F = { title: "Poppins ExtraBold", head: "Poppins", body: "Public Sans" };
const W = 13.333, H = 7.5, M = 0.65;
const DPI = 160;

// ---------- utilidades de imagem ----------
function key(...a) { // inclui tamanho e data dos arquivos usados: trocar a imagem invalida o cache
  const st = a.map(x => { try { if (typeof x === "string" && /\.(jpe?g|png|webp)$/i.test(x)) { const t = fs.statSync(asset(x)); return [t.size, Math.round(t.mtimeMs)]; } } catch {} return null; });
  return crypto.createHash("md5").update(JSON.stringify([a, st])).digest("hex").slice(0, 16);
}
function asset(p) { return path.isAbsolute(p) ? p : path.join(ASSETS, p); }
async function cached(k, ext, fn) {
  const f = path.join(CACHE, k + "." + ext);
  if (!fs.existsSync(f)) fs.writeFileSync(f, await fn());
  return f;
}
// ---------- fundos (textura de tecido + arcos), gerados em PNG/JPG ----------
const BGV = "v2";
function arco(cx, cy, r, cor, sw = 3.2, op = 1) { // círculo em polegadas → px
  return `<circle cx="${cx * DPI}" cy="${cy * DPI}" r="${r * DPI}" fill="none" stroke="${cor}" stroke-width="${sw}" opacity="${op}"/>`;
}
function bgSvg(kind) {
  const w = Math.round(W * DPI), h = Math.round(H * DPI);
  if (kind === "laranja") {
    return `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}"><rect width="${w}" height="${h}" fill="#${C.laranja}"/>
      ${arco(W + 0.5, H + 0.9, 3.1, "#ffffff", 3.2, 0.55)}${arco(W + 1.4, H + 0.3, 3.0, "#${C.terracota}", 3.2, 0.9)}</svg>`;
  }
  const arcs = kind === "capa"
    ? arco(-0.55, -1.1, 3.0, "#e7570c", 3.6) + arco(-1.1, -0.5, 2.4, "#e7570c", 3.2) + arco(-2.3, -0.4, 2.9, "#ffffff", 3.2)
    : arco(W + 0.35, -1.05, 1.95, "#e7570c", 3.0) + arco(W - 0.25, -1.45, 1.8, "#ffffff", 2.6, 0.85);
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}"><defs>
    <pattern id="p" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#1a191e"/>
      <rect x="0.6" y="0.8" width="4.2" height="3.4" rx="1.4" fill="#222127"/><rect x="5.6" y="5.8" width="4.2" height="3.4" rx="1.4" fill="#222127"/>
      <rect x="5.6" y="0.8" width="3.4" height="3.4" rx="1.4" fill="#1e1d22"/><rect x="0.6" y="5.8" width="3.4" height="3.4" rx="1.4" fill="#1e1d22"/></pattern>
    <radialGradient id="v" cx="50%" cy="42%" r="78%"><stop offset="0" stop-color="#2a2930" stop-opacity="0.35"/><stop offset="1" stop-color="#0e0d11" stop-opacity="0.55"/></radialGradient></defs>
    <rect width="${w}" height="${h}" fill="url(#p)"/><rect width="${w}" height="${h}" fill="url(#v)"/>${arcs}</svg>`;
}
async function fundo(kind) { return cached(`bg-${kind}-${BGV}`, "jpg", async () => sharp(Buffer.from(bgSvg(kind))).jpeg({ quality: 90 }).toBuffer()); }
const PADBG = 600, padCache = {};
async function padded(kind) { // fundo com margem, para recortar trechos que passam da borda
  if (!padCache[kind]) padCache[kind] = await sharp(await fundo(kind)).extend({ top: PADBG, bottom: PADBG, left: PADBG, right: PADBG, background: "#" + C.fundo }).png().toBuffer();
  return padCache[kind];
}
// "at": onde a imagem vai ficar. {kind, x, y} recorta exatamente o fundo daquele ponto; {bg} usa uma cor lisa (imagem sobre cartão)
async function under(at, wp, hp) {
  if (!at || at.bg) return sharp({ create: { width: wp, height: hp, channels: 3, background: "#" + ((at && at.bg) || C.fundo) } }).png().toBuffer();
  return sharp(await padded(at.kind)).extract({ left: Math.round(at.x * DPI) + PADBG, top: Math.round(at.y * DPI) + PADBG, width: wp, height: hp }).png().toBuffer();
}
async function sobre(png, at, q = 88) { // compõe a imagem com transparência sobre o fundo certo → JPG
  const m = await sharp(png).metadata();
  return sharp(await under(at, m.width, m.height)).composite([{ input: png }]).jpeg({ quality: q }).toBuffer();
}
function atKey(at) { return at ? (at.bg ? ["bg", at.bg] : [at.kind, BGV, Math.round(at.x * DPI), Math.round(at.y * DPI)]) : null; }

// imagem recortada (cover), cantos arredondados, sobre o fundo do slide
async function rounded(src, w, h, r = 0.18, at = null, pos = "attention") {
  const wp = Math.round(w * DPI), hp = Math.round(h * DPI), rp = Math.round(r * DPI);
  return cached(key("r2", src, w, h, r, atKey(at), pos), "jpg", async () => {
    const img = await sharp(asset(src)).resize(wp, hp, { fit: "cover", position: pos }).toBuffer();
    const mask = Buffer.from(`<svg width="${wp}" height="${hp}"><rect width="${wp}" height="${hp}" rx="${rp}" ry="${rp}"/></svg>`);
    return sobre(await sharp(img).composite([{ input: mask, blend: "dest-in" }]).png().toBuffer(), at, 86);
  });
}
// celular: moldura grafite + tela arredondada
const PH = 0.91 * 16 / 9 + 0.09; // altura/largura do celular: tela 9:16 + borda
async function phone(src, w, at = null, pos = "attention") {
  const h = w * PH;
  const wp = Math.round(w * DPI), hp = Math.round(h * DPI);
  const b = Math.round(wp * 0.045), r = Math.round(wp * 0.15), rs = Math.round(wp * 0.11);
  const sw = wp - 2 * b, sh = hp - 2 * b;
  return cached(key("ph2", src, w, atKey(at), pos), "jpg", async () => {
    let screen;
    if (src) {
      const img = await sharp(asset(src)).resize(sw, sh, { fit: "cover", position: pos }).toBuffer();
      const mask = Buffer.from(`<svg width="${sw}" height="${sh}"><rect width="${sw}" height="${sh}" rx="${rs}" ry="${rs}"/></svg>`);
      screen = await sharp(img).composite([{ input: mask, blend: "dest-in" }]).png().toBuffer();
    }
    const body = Buffer.from(`<svg width="${wp + 40}" height="${hp + 40}"><defs><filter id="s" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="9"/></filter></defs>
      <rect x="24" y="30" width="${wp - 8}" height="${hp - 8}" rx="${r}" fill="#000" opacity="0.55" filter="url(#s)"/>
      <rect x="20" y="20" width="${wp}" height="${hp}" rx="${r}" fill="#2e2d33" stroke="#4a4950" stroke-width="2"/>
      <rect x="${20 + b}" y="${20 + b}" width="${sw}" height="${sh}" rx="${rs}" fill="#3a3940"/></svg>`);
    const layers = screen ? [{ input: screen, left: 20 + b, top: 20 + b }] : [];
    return sobre(await sharp(body).composite(layers).png().toBuffer(), at);
  });
}
// moldura vazada (PNG transparente) que vai POR CIMA do vídeo: arredonda os cantos da tela
async function phoneMoldura(w) {
  const h = w * PH, wp = Math.round(w * DPI), hp = Math.round(h * DPI);
  const b = Math.round(wp * 0.045), r = Math.round(wp * 0.15), rs = Math.round(wp * 0.11);
  const sw = wp - 2 * b, sh = hp - 2 * b, rr = (x, y, w2, h2, k) => `M${x + k} ${y} H${x + w2 - k} A${k} ${k} 0 0 1 ${x + w2} ${y + k} V${y + h2 - k} A${k} ${k} 0 0 1 ${x + w2 - k} ${y + h2} H${x + k} A${k} ${k} 0 0 1 ${x} ${y + h2 - k} V${y + k} A${k} ${k} 0 0 1 ${x + k} ${y} Z`;
  const full = await sharp(Buffer.from(`<svg width="${wp + 40}" height="${hp + 40}"><path fill-rule="evenodd" fill="#2e2d33" stroke="#4a4950" stroke-width="2" d="${rr(20, 20, wp, hp, r)} ${rr(20 + b, 20 + b, sw, sh, rs)}"/></svg>`)).png().toBuffer();
  // só os 4 cantos (o meio fica livre para clicar no vídeo)
  const c = 20 + b + rs + 4, out = [];
  for (const [i, [left, top]] of [[0, 0], [wp + 40 - c, 0], [0, hp + 40 - c], [wp + 40 - c, hp + 40 - c]].entries())
    out.push({ path: await cached(key("phm2", w, i), "png", async () => sharp(full).extract({ left, top, width: c, height: c }).png().toBuffer()), dx: left / DPI, dy: top / DPI, s: c / DPI });
  return out;
}
function phoneGeom(x, y, w) { // posição da tela dentro do PNG do celular (para o vídeo)
  const pad = 20 / DPI, b = w * 0.045;
  return { img: { x: x - pad, y: y - pad, w: w + 40 / DPI, h: w * PH + 40 / DPI }, screen: { x: x + b, y: y + b, w: w - 2 * b, h: w * PH - 2 * b } };
}
// documento (capa/página de PDF) com sombra suave
async function doc(src, w, h, at = null) {
  const wp = Math.round(w * DPI), hp = Math.round(h * DPI), pad = 30;
  return cached(key("doc2", src, w, h, atKey(at)), "jpg", async () => {
    const img = await sharp(asset(src)).resize(wp, hp, { fit: "cover", position: "top" }).toBuffer();
    const sh = Buffer.from(`<svg width="${wp + 2 * pad}" height="${hp + 2 * pad}"><defs><filter id="s"><feGaussianBlur stdDeviation="10"/></filter></defs><rect x="${pad + 4}" y="${pad + 10}" width="${wp}" height="${hp}" rx="6" fill="#000" opacity="0.6" filter="url(#s)"/></svg>`);
    return sobre(await sharp(sh).composite([{ input: img, left: pad, top: pad }]).png().toBuffer(), at);
  });
}
function docGeom(x, y, w, h) { const p = 30 / DPI; return { x: x - p, y: y - p, w: w + 2 * p, h: h + 2 * p }; }
// recorte ampliado de uma página (zoom)
async function crop(src, rel, w, h, at = null) {
  const wp = Math.round(w * DPI), hp = Math.round(h * DPI);
  return cached(key("crop2", src, rel, w, h, atKey(at)), "jpg", async () => {
    const m = await sharp(asset(src)).metadata();
    const ex = { left: Math.round(rel[0] * m.width), top: Math.round(rel[1] * m.height), width: Math.round(rel[2] * m.width), height: Math.round(rel[3] * m.height) };
    const img = await sharp(asset(src)).extract(ex).resize(wp, hp, { fit: "cover" }).toBuffer();
    const r = Math.round(0.12 * DPI);
    const mask = Buffer.from(`<svg width="${wp}" height="${hp}"><rect width="${wp}" height="${hp}" rx="${r}"/></svg>`);
    const border = Buffer.from(`<svg width="${wp}" height="${hp}"><rect x="3" y="3" width="${wp - 6}" height="${hp - 6}" rx="${r}" fill="none" stroke="#${C.laranja}" stroke-width="6"/></svg>`);
    return sobre(await sharp(img).composite([{ input: mask, blend: "dest-in" }, { input: border }]).png().toBuffer(), at, 90);
  });
}
async function icon(name, color = C.laranja, size = 256) {
  const Comp = FI[name] || FI.FiCircle;
  return cached(key("ic", name, color, size), "png", async () => {
    const svg = RDS.renderToStaticMarkup(React.createElement(Comp, { size, color: "#" + color, strokeWidth: 1.6 }));
    return sharp(Buffer.from(svg)).png().toBuffer();
  });
}
async function qr(url) {
  return cached(key("qr", url), "png", async () => {
    const d = await QR.toDataURL(url, { margin: 1, width: 420, color: { dark: "#" + C.grafite, light: "#FFFFFF" } });
    return Buffer.from(d.split(",")[1], "base64");
  });
}
async function logoMark() {
  return cached("logomark", "png", async () => sharp(Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="256" height="256"><rect width="32" height="32" rx="9" fill="#e7570c"/><circle cx="16" cy="16" r="8.5" fill="#1b1a1f" stroke="#fff" stroke-width="3"/></svg>`)).png().toBuffer());
}

async function wordmark() { // marca + "Storymaker" (branco, para o fundo escuro) + "Oficial" (laranja) como imagem: fica igual em qualquer programa
  const f = await cached("wordmark-branco-v1", "png", async () => {
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="200"><rect x="0" y="22" width="156" height="156" rx="44" fill="#e7570c"/><circle cx="78" cy="100" r="41" fill="#1b1a1f" stroke="#fff" stroke-width="14"/><text x="196" y="138" font-family="Sora" font-weight="700" font-size="108" letter-spacing="-2"><tspan fill="#ffffff">Storymaker</tspan><tspan fill="#e7570c">Oficial</tspan></text></svg>`;
    return sharp(Buffer.from(svg)).trim({ threshold: 1 }).png().toBuffer();
  });
  const m = await sharp(f).metadata();
  return { path: f, ratio: m.width / m.height };
}

// ---------- textos ----------
const T = {
  eyebrow: { fontFace: F.body, fontSize: 10, bold: true, color: C.laranja, charSpacing: 3, margin: 0 },
  title: { fontFace: F.title, fontSize: 30, color: C.branco, margin: 0, valign: "top", lineSpacingMultiple: 0.95 },
  frase: { fontFace: F.head, fontSize: 34, bold: true, color: C.branco, margin: 0, valign: "top" },
  body: { fontFace: F.body, fontSize: 16, color: C.texto, margin: 0, valign: "top" },
  small: { fontFace: F.body, fontSize: 12, color: C.suave, margin: 0, valign: "top" },
};
const UP = (t) => (t || "").toLocaleUpperCase("pt-BR"); // títulos em maiúsculas, como na apresentação da DocMe
function o(base, extra) { return Object.assign({ isTextBox: true }, JSON.parse(JSON.stringify(base)), extra); }
// marcação simples: **negrito** e ==laranja==
function runs(text, base = {}, hl = C.laranja) {
  const parts = []; const re = /(\*\*[^*]+\*\*|==[^=]+==)/g; let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) parts.push({ text: text.slice(last, m.index), options: {} });
    const t = m[0];
    if (t.startsWith("**")) parts.push({ text: t.slice(2, -2), options: base.fontFace === F.title ? {} : { bold: true } });
    else parts.push({ text: t.slice(2, -2), options: { color: hl, bold: base.fontFace !== F.title } });
    last = m.index + t.length;
  }
  if (last < text.length) parts.push({ text: text.slice(last), options: {} });
  return parts.map(p => ({ text: p.text, options: Object.assign({}, base, p.options) }));
}
function lines(arr, base = {}, gap = 10) { // array de strings → parágrafos
  const out = [];
  arr.forEach((s, i) => {
    const { bullet, ...rest } = base;
    const r = runs(s, rest);
    r[r.length - 1].options.breakLine = i < arr.length - 1;
    r[0].options.paraSpaceAfter = gap;
    if (bullet) r[0].options.bullet = bullet;
    out.push(...r);
  });
  return out;
}

// ---------- notas do apresentador ----------
// ---------- vídeos: link clicável em todo slide que mostra vídeo ou frames de vídeo ----------
const VIDEOS = {
  wk: { nome: "workshop.mp4", url: "https://drive.google.com/file/d/1UwI8WC2gYbtXWOg1BK1brZL7M5h91pNz/view" },
  lv: { nome: "lancamento-livro.mp4", url: "https://drive.google.com/file/d/1DO8NUObWF1CBNUZWhwQBii-xsJ4UvoXI/view" },
  an: { nome: "aniversario.mp4", url: "https://drive.google.com/file/d/1te6QaN_UHfWkvrhM9ymQHC4IYRNbJo-C/view" },
  sa: { nome: "reel-3.mp4", url: "https://storymakeroficial.com.br/assets/video/salao/reel-3.mp4" },
};
const CLIPS = { "clip-workshop": "wk", "clip-lancamento": "lv", "clip-aniversario": "an", "clip-salao": "sa" };
function videoDe(s) { // { nome, url } do vídeo mostrado no slide (link explícito do slide tem prioridade)
  if (s.fonte && typeof s.fonte === "object" && s.fonte.link) return { nome: s.fonte.titulo.replace(/^Vídeo:\s*/, ""), url: s.fonte.link };
  if (s.video && CLIPS[s.video]) return VIDEOS[CLIPS[s.video]];
  const m = JSON.stringify({ ...s, notes: undefined }).match(/frames\/(wk|lv|an|sa)-/);
  return m ? VIDEOS[m[1]] : null;
}
function notesText(n, s) {
  if (!n) return "";
  const L = [];
  const v = videoDe(s);
  if (v) L.push(`► VÍDEO PARA DAR PLAY: ${v.url}`);
  if (n.tempo) L.push(`⏱ ${n.tempo}`);
  const lab = [["introduzir", "COMO INTRODUZIR"], ["explicar", "O QUE EXPLICAR"], ["exemplos", "EXEMPLOS PARA CITAR"], ["experiencia", "EXPERIÊNCIA REAL (documentada)"], ["reforcar", "REFORCE"], ["acao", "AÇÃO NA GRAVAÇÃO"], ["pergunta", "PERGUNTA AO ALUNO"], ["transicao", "TRANSIÇÃO"], ["cuidado", "CUIDADO"]];
  for (const [k, l] of lab) if (n[k]) L.push(`${l}: ${Array.isArray(n[k]) ? n[k].join(" · ") : n[k]}`);
  return L.join("\n\n");
}

// ---------- duração: soma do "tempo" das notas ----------
function segundos(t) { // "40 s", "1 min", "1 min 30 s", "1min30"
  if (!t) return 0; let x = 0; const m = /(\d+)\s*min/.exec(t), k = /(\d+)\s*s\b/.exec(t), r = /min\s*(\d+)(?!\s*s)/.exec(t);
  if (m) x += 60 * +m[1]; if (k) x += +k[1]; else if (r) x += +r[1]; return x;
}
function duracao(L) { // o texto da capa passa a usar o tempo somado das notas
  const tot = L.slides.reduce((a, s) => a + segundos(s.notes && s.notes.tempo), 0), min = Math.round(tot / 60);
  return { tot, min, texto: (L.meta.duracao || "").replace(/cerca de \d+ minutos/, `cerca de ${min} minutos`) };
}

// ---------- montagem ----------
async function build(lessonFile, out) {
  const L = require(path.resolve(lessonFile));
  const meta = L.meta;
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE";
  pres.author = "DocMe Comunicação";
  pres.company = "Storymaker Oficial";
  pres.title = `${meta.rotulo} — ${meta.titulo}`;
  pres.theme = { headFontFace: F.head, bodyFontFace: F.body };
  const wm = await wordmark();
  const RECT = pres.shapes.RECTANGLE;

  // layouts: conteúdo (arcos pequenos no canto direito), capa (arcos grandes à esquerda) e laranja (frase de impacto)
  const fwH = 0.2, fwW = fwH * wm.ratio;
  const assinatura = { fontFace: F.body, fontSize: 8.5, margin: 0, valign: "middle" };
  pres.defineSlideMaster({ title: "CONTEUDO", background: { path: await fundo("conteudo") },
    objects: [
      { text: { text: `${meta.rotulo.toUpperCase()}  ·  ${meta.curto.toUpperCase()}`, options: { x: M, y: 0.33, w: 7, h: 0.32, fontFace: F.body, fontSize: 9, bold: true, color: C.suave, charSpacing: 2, margin: 0, valign: "middle" } } },
      { image: { x: M, y: H - 0.5, w: fwW, h: fwH, path: wm.path } },
      { text: { text: "Método desenvolvido pela DocMe Comunicação", options: { ...assinatura, x: W - M - 6.75, y: H - 0.55, w: 6, h: 0.3, color: C.suave, align: "right" } } },
    ],
    slideNumber: { x: W - M - 0.6, y: H - 0.55, w: 0.6, h: 0.3, fontFace: F.body, fontSize: 9, bold: true, color: C.laranja, align: "right" } });
  pres.defineSlideMaster({ title: "CAPA", background: { path: await fundo("capa") }, objects: [] });
  pres.defineSlideMaster({ title: "LARANJA", background: { path: await fundo("laranja") },
    objects: [{ text: { text: "Método desenvolvido pela DocMe Comunicação", options: { ...assinatura, x: M, y: H - 0.55, w: 6, h: 0.3, color: C.grafiteEsc } } }],
    slideNumber: { x: W - M - 0.6, y: H - 0.55, w: 0.6, h: 0.3, fontFace: F.body, fontSize: 9, bold: true, color: C.grafiteEsc, align: "right" } });

  let reveal = 0; // contador de grupos de revelação
  const R = (g) => ({ objectName: `rv${String(g).padStart(2, "0")}_${++reveal}` });

  for (const s of L.slides) {
    const KIND = s.type === "capa" || s.type === "encerramento" ? "capa" : s.type === "citacao" ? "laranja" : "conteudo";
    const sl = pres.addSlide({ masterName: { capa: "CAPA", laranja: "LARANJA", conteudo: "CONTEUDO" }[KIND] });
    sl.addNotes(notesText(s.notes, s));
    const at = (x, y) => ({ kind: KIND, x, y }); // posição da imagem: recorta o fundo certo por baixo dela

    // títulos: Poppins ExtraBold em maiúsculas (≈ 0,66 em por caractere); diminui até caber em 2 linhas
    const tLines = (t, w, size = 30) => Math.ceil(UP(t).replace(/==|\*\*/g, "").length * 0.66 * size / 72 / w);
    const tSize = (t, w, max = 30, min = 22) => { let z = max; while (z > min && tLines(t, w, z) > 2) z -= 1; return z; };
    const title = (t, y = 0.95, wTitle = W - 2 * M) => {
      if (!t) return;
      const z = tSize(t, wTitle), n = Math.min(3, tLines(t, wTitle, z));
      sl.addText(runs(UP(t), { fontFace: F.title }), o(T.title, { x: M, y, w: wTitle, h: n * z * 1.0 / 72 + 0.12, fontSize: z }));
    };
    const eyebrow = (t, y = 0.95) => { if (t) sl.addText(t.toUpperCase(), o(T.eyebrow, { x: M, y, w: 8, h: 0.22 })); };
    const head = () => { eyebrow(s.eyebrow, 0.98); title(s.title, 1.25, s.titleW || W - 2 * M); };
    const VID = videoDe(s);
    const linkRun = (txt = "► Assistir ao vídeo") => ({ text: `${txt} (${VID.nome})`, options: { bold: true, color: C.laranja, underline: { style: "sng" }, hyperlink: { url: VID.url, tooltip: "Abrir o vídeo" } } });
    const fonte = (txt, x = M, y = H - 0.95, w = 8) => { if (txt) sl.addText(txt, o(T.small, { x, y, w, h: 0.3, fontSize: 10, italic: true })); };
    // cartão no estilo da DocMe: retângulo escuro com fio laranja no topo (hl = cartão laranja escuro)
    const card = (x, y, w, h, g, { hl = false, fio = C.laranja, fill } = {}) => {
      const rv = g ? R : () => ({});
      sl.addShape(RECT, { x, y, w, h, fill: { color: fill || (hl ? C.laranjaEsc : C.card) }, line: { type: "none" }, ...rv(g) });
      sl.addShape(RECT, { x, y, w, h: 0.05, fill: { color: hl ? C.branco : fio }, line: { type: "none" }, ...rv(g) });
    };

    switch (s.type) {
      case "capa": {
        const tag = meta.tag || (meta.tipo === "bonus" ? "BÔNUS" : "AULA");
        const wmh = 0.34;
        sl.addImage({ path: wm.path, x: W - M - wmh * wm.ratio, y: 0.5, w: wmh * wm.ratio, h: wmh });
        sl.addText("CURSO STORYMAKER OFICIAL", o(T.eyebrow, { x: M, y: 2.05, w: 6, h: 0.3, fontSize: 11 }));
        sl.addText([{ text: tag + " ", options: { color: C.branco } }, { text: meta.numero, options: { color: C.laranja } }], o({}, { x: M, y: 2.4, w: 6, h: 0.55, fontFace: F.title, fontSize: 24, margin: 0, valign: "middle" }));
        const ls = UP(s.title).replace(/==|\*\*/g, "").split("\n"), maxc = Math.max(...ls.map(l => l.length));
        const z = Math.min(s.titleSize || 84, Math.floor((W - 2 * M - 0.3) * 72 / (0.7 * maxc)));
        sl.addText(runs(UP(s.title), { fontFace: F.title }), o({}, { x: M - 0.03, y: 3.0, w: W - 2 * M, h: ls.length * z * 0.95 / 72 + 0.15, fontFace: F.title, fontSize: z, color: C.branco, margin: 0, valign: "top", lineSpacingMultiple: 0.9 }));
        sl.addText(s.subtitle || "", o(T.body, { x: M, y: 3.0 + ls.length * z * 0.95 / 72 + 0.55, w: 9.5, h: 0.75, fontSize: 18, color: C.suave }));
        sl.addText("Método desenvolvido pela DocMe Comunicação", o(T.small, { x: M, y: H - 0.65, w: 6, h: 0.3, fontSize: 10 }));
        sl.addText((L.meta.duracao || "").replace(/\s*·\s*cerca de \d+ minutos/, ""), o(T.small, { x: W - M - 5, y: H - 0.65, w: 5, h: 0.3, fontSize: 10, align: "right" }));
        break;
      }
      case "declaracao": { // frase grande + imagem opcional (celular ou foto)
        const hasImg = !!s.image;
        eyebrow(s.eyebrow, 1.15);
        sl.addText(runs(s.text), o(T.frase, { x: M, y: 1.55, w: hasImg ? 7.4 : W - 2 * M - 1, h: 3.2, fontSize: s.size || 34, lineSpacingMultiple: 1.05 }));
        if (s.sub) sl.addText(runs(s.sub), o(T.body, { x: M, y: 4.95, w: hasImg ? 7.2 : 10, h: 1.4, fontSize: 17, color: C.suave }));
        if (hasImg) {
          if (s.image.phone) { const pw = 2.75; const g = phoneGeom(W - M - pw - 0.3, 1.05, pw); sl.addImage({ path: await phone(s.image.src, pw, at(g.img.x, g.img.y), s.image.pos), ...g.img }); }
          else { const iw = s.image.w || 3.6, ih = s.image.h || 4.8; sl.addImage({ path: await rounded(s.image.src, iw, ih, 0.2, at(W - M - iw, 1.15), s.image.pos), x: W - M - iw, y: 1.15, w: iw, h: ih }); }
          if (s.image.caption || VID) sl.addText([...(s.image.caption ? [{ text: s.image.caption + (VID ? "\n" : "") }] : []), ...(VID ? [linkRun()] : [])], o(T.small, { x: W - M - 5.2, y: VID ? 6.08 : 6.25, w: 5.2, h: VID ? 0.6 : 0.4, fontSize: 10, align: "right" }));
        }
        break;
      }
      case "objetivos": {
        head();
        const n = s.items.length, gap = 0.3, cw = (W - 2 * M - gap * (n - 1)) / n;
        for (const [i, it] of s.items.entries()) {
          const x = M + i * (cw + gap), y = 2.75;
          card(x, y, cw, 3.4, i + 1);
          sl.addText(String(i + 1).padStart(2, "0"), o({}, { x: x + 0.35, y: y + 0.35, w: 1.5, h: 0.8, fontFace: F.title, fontSize: 40, color: C.laranja, margin: 0, ...R(i + 1) }));
          sl.addText(runs(it), o(T.body, { x: x + 0.35, y: y + 1.35, w: cw - 0.7, h: 1.85, fontSize: 16, ...R(i + 1) }));
        }
        break;
      }
      case "cards": { // 2 a 4 cartões com ícone
        head();
        const n = s.items.length, gap = 0.3, cw = (W - 2 * M - gap * (n - 1)) / n, y = s.y || 2.65, ch = s.h || 3.5;
        for (let i = 0; i < n; i++) {
          const it = s.items[i], x = M + i * (cw + gap), hl = !!it.destaque;
          card(x, y, cw, ch, i + 1, { hl });
          sl.addShape(pres.shapes.OVAL, { x: x + 0.35, y: y + 0.4, w: 0.7, h: 0.7, fill: { color: hl ? C.terracota : C.card2 }, line: { type: "none" }, ...R(i + 1) });
          sl.addImage({ path: await icon(it.icon || "FiCircle", hl ? C.branco : C.laranja), x: x + 0.5, y: y + 0.55, w: 0.4, h: 0.4, ...R(i + 1) });
          sl.addText(runs(it.titulo, {}, hl ? C.branco : C.laranja), o({}, { x: x + 0.35, y: y + 1.35, w: cw - 0.7, h: 0.6, fontFace: F.head, fontSize: 18, bold: true, color: C.branco, margin: 0, valign: "top", ...R(i + 1) }));
          sl.addText(runs(it.texto || "", {}, hl ? C.branco : C.laranja), o(T.body, { x: x + 0.35, y: y + 2.0, w: cw - 0.7, h: ch - 2.25, fontSize: 14, color: hl ? C.branco : C.texto, ...R(i + 1) }));
        }
        if (s.nota) fonte(s.nota, M, 6.5, W - 2 * M);
        break;
      }
      case "equacao": { // A + B + C = D
        head();
        const n = s.items.length, gap = 0.55, bw = (W - 2 * M - 3.0 - gap * n) / n, y = 3.1, bh = 1.7;
        for (const [i, it] of s.items.entries()) {
          const x = M + i * (bw + gap);
          card(x, y, bw, bh, i + 1);
          sl.addImage({ path: await icon(it.icon), x: x + bw / 2 - 0.22, y: y + 0.28, w: 0.44, h: 0.44, ...R(i + 1) });
          sl.addText(it.texto, o({}, { x: x + 0.15, y: y + 0.85, w: bw - 0.3, h: 0.65, fontFace: F.head, fontSize: 17, bold: true, color: C.branco, align: "center", margin: 0, valign: "middle", ...R(i + 1) }));
          sl.addText(i < n - 1 ? "+" : "=", o({}, { x: x + bw, y, w: gap, h: bh, fontFace: F.title, fontSize: 30, color: C.laranja, align: "center", valign: "middle", margin: 0, ...R(i + 1) }));
        }
        const rx = M + n * (bw + gap);
        sl.addShape(RECT, { x: rx, y, w: W - M - rx, h: bh, fill: { color: C.laranja }, line: { type: "none" }, ...R(n + 1) });
        sl.addText(UP(s.resultado), o({}, { x: rx + 0.15, y, w: W - M - rx - 0.3, h: bh, fontFace: F.title, fontSize: 22, color: C.branco, align: "center", valign: "middle", margin: 0, ...R(n + 1) }));
        if (s.legenda) sl.addText(runs(s.legenda), o(T.body, { x: M, y: 5.35, w: W - 2 * M, h: 1, fontSize: 16, color: C.suave }));
        break;
      }
      case "fluxo": { // etapas horizontais
        head();
        const n = s.items.length, gap = 0.18, bw = (W - 2 * M - gap * (n - 1)) / n, y = s.y || 2.85;
        for (const [i, it] of s.items.entries()) {
          const x = M + i * (bw + gap);
          const hl = s.destaque && s.destaque.includes(i);
          card(x, y, bw, 2.9, i + 1, { hl });
          sl.addText(String(i + 1).padStart(2, "0"), o({}, { x: x + 0.25, y: y + 0.28, w: 1, h: 0.5, fontFace: F.title, fontSize: 22, color: hl ? C.branco : C.laranja, margin: 0, ...R(i + 1) }));
          if (it.icon) sl.addImage({ path: await icon(it.icon, hl ? C.branco : C.suave), x: x + bw - 0.6, y: y + 0.3, w: 0.34, h: 0.34, ...R(i + 1) });
          const fz = n > 5 ? 14 : n > 4 ? 15 : 16, tl = Math.ceil(it.titulo.length * 0.6 * fz / 72 / (bw - 0.45)), ty = y + 0.95 + Math.max(2, tl) * fz * 1.22 / 72 + 0.12;
          sl.addText(it.titulo, o({}, { x: x + 0.25, y: y + 0.95, w: bw - 0.45, h: ty - y - 1.0, fontFace: F.head, fontSize: fz, bold: true, color: C.branco, margin: 0, valign: "top", ...R(i + 1) }));
          if (it.texto) sl.addText(runs(it.texto, {}, hl ? C.branco : C.laranja), o(T.body, { x: x + 0.25, y: ty, w: bw - 0.45, h: y + 2.8 - ty, fontSize: n > 5 ? 11.5 : 12.5, color: hl ? C.branco : C.texto, ...R(i + 1) }));
        }
        if (s.legenda) sl.addText(runs(s.legenda), o(T.body, { x: M, y: y + 3.15, w: W - 2 * M, h: 0.7, fontSize: 15, color: C.suave, ...R(n + 1) }));
        break;
      }
      case "comparacao": { // duas colunas, opcionalmente com imagens
        head();
        const cw = (W - 2 * M - 0.4) / 2, y = 2.5;
        for (const [i, col] of [s.esquerda, s.direita].entries()) {
          const x = M + i * (cw + 0.4), good = col.tom === "certo", bad = col.tom === "errado";
          card(x, y, cw, 3.95, i + 1, { fio: bad ? C.neutro : C.laranja });
          const ic = good ? "FiCheck" : bad ? "FiX" : col.icon || "FiCircle";
          sl.addShape(pres.shapes.OVAL, { x: x + 0.3, y: y + 0.32, w: 0.5, h: 0.5, fill: { color: good ? C.laranja : bad ? C.neutro : C.card2 }, line: { type: "none" }, ...R(i + 1) });
          sl.addImage({ path: await icon(ic, good || bad ? C.branco : C.laranja), x: x + 0.42, y: y + 0.44, w: 0.26, h: 0.26, ...R(i + 1) });
          sl.addText(col.titulo, o({}, { x: x + 0.95, y: y + 0.32, w: cw - 1.2, h: 0.5, fontFace: F.head, fontSize: 18, bold: true, color: C.branco, margin: 0, valign: "middle", ...R(i + 1) }));
          if (col.imagens) {
            const k = col.imagens.length, iw = Math.min(1.25, (cw - 0.6 - 0.15 * (k - 1)) / k), ih = iw * 1.42;
            for (let j = 0; j < k; j++) {
              const im = col.imagens[j];
              sl.addImage({ path: await rounded(im.src, iw, ih, 0.12, { bg: C.card }), x: x + 0.3 + j * (iw + 0.15), y: y + 1.0, w: iw, h: ih, ...R(i + 1) });
              if (im.label) sl.addText(im.label, o(T.small, { x: x + 0.3 + j * (iw + 0.15), y: y + 1.05 + ih, w: iw, h: 0.28, fontSize: 9.5, bold: true, align: "center", ...R(i + 1) }));
            }
            if (col.itens) sl.addText(lines(col.itens, { fontSize: 13, bullet: { indent: 12 } }, 4), o(T.body, { x: x + 0.3, y: y + 1.0 + ih + 0.42, w: cw - 0.6, h: 3.95 - (1.4 + ih) - 0.15, ...R(i + 1) }));
          } else if (col.itens) {
            sl.addText(lines(col.itens, { fontSize: 15, bullet: { indent: 14 } }, 10), o(T.body, { x: x + 0.3, y: y + 1.05, w: cw - 0.6, h: 2.7, ...R(i + 1) }));
          }
        }
        if (s.legenda || VID) sl.addText([...(s.legenda ? runs(s.legenda + (VID ? "  " : "")) : []), ...(VID ? [linkRun()] : [])], o(T.body, { x: M, y: 6.52, w: W - 2 * M, h: 0.4, fontSize: 13, color: C.suave }));
        break;
      }
      case "exemplo": { // celular com vídeo ou frame + o que observar
        eyebrow(s.eyebrow || "Exemplo real", 0.98);
        title(s.title, 1.25, 7.6);
        const pw = 2.85, px = W - M - pw - 0.25, py = 0.95;
        const g = phoneGeom(px, py, pw);
        const poster = s.video ? `clips/${s.video}.jpg` : s.frame;
        sl.addImage({ path: await phone(poster, pw, at(g.img.x, g.img.y)), ...g.img });
        if (s.video) {
          const clip = asset(`clips/${s.video}.mp4`);
          sl.addMedia({ type: "video", path: clip, cover: "image/jpeg;base64," + fs.readFileSync(asset(`clips/${s.video}.jpg`)).toString("base64"), ...g.screen });
          for (const k of await phoneMoldura(pw)) sl.addImage({ path: k.path, x: g.img.x + k.dx, y: g.img.y + k.dy, w: k.s, h: k.s, altText: "Canto da moldura do celular" });
        }
        let y = 2.4;
        if (s.observe) {
          sl.addText("O QUE OBSERVAR", o(T.eyebrow, { x: M, y, w: 6, h: 0.25, color: C.suave }));
          sl.addText(lines(s.observe, { fontSize: 15, bullet: { indent: 14 } }, 8), o(T.body, { x: M, y: y + 0.35, w: 7.4, h: 1.9 }));
          y += 2.4;
        }
        if (s.estrategia) {
          sl.addShape(RECT, { x: M, y, w: 7.4, h: 1.25, fill: { color: C.card }, line: { type: "none" } });
          sl.addShape(RECT, { x: M, y, w: 0.06, h: 1.25, fill: { color: C.laranja }, line: { type: "none" } });
          sl.addText(runs(s.estrategia), o(T.body, { x: M + 0.3, y: y + 0.15, w: 6.85, h: 0.95, fontSize: 14, valign: "middle" }));
        }
        const src = s.fonte;
        if (src) {
          const qy = H - 1.5;
          if (src.link) sl.addImage({ path: await qr(src.link), x: px - 1.3, y: qy - 0.15, w: 0.95, h: 0.95 });
          sl.addText([{ text: src.titulo + "\n", options: { bold: true, color: C.branco } }, { text: src.detalhe, options: { color: C.suave, ...(src.link ? { hyperlink: { url: src.link } } : {}) } }, ...(!src.link && VID ? [{ text: "\n" }, linkRun()] : [])], o(T.small, { x: M, y: !src.link && VID ? qy - 0.1 : qy, w: px - M - 1.5, h: !src.link && VID ? 0.9 : 0.75, fontSize: 10, valign: "middle" }));
        }
        break;
      }
      case "sequencia": { // frames lado a lado com rótulo e minutagem
        head();
        const y0 = s.y || 2.45, fhMax = H - 1.3 - 0.85 - y0; // frame + minutagem + rótulo (2 linhas) acima da legenda
        const n = s.frames.length, gap = 0.22, fw = Math.min(fhMax / 1.62, (W - 2 * M - gap * (n - 1)) / n), fh = fw * 1.62;
        const total = n * fw + (n - 1) * gap, x0 = M + (W - 2 * M - total) / 2, y = s.y || 2.45;
        for (let i = 0; i < n; i++) {
          const f = s.frames[i], x = x0 + i * (fw + gap);
          sl.addImage({ path: await rounded(f.src, fw, fh, 0.14, at(x, y), f.pos), x, y, w: fw, h: fh, ...R(i + 1) });
          if (f.tag) {
            sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + 0.12, y: y + 0.12, w: Math.min(fw - 0.24, 0.18 + f.tag.length * 0.085), h: 0.3, rectRadius: 0.06, fill: { color: f.alerta ? C.grafite : C.laranjaEsc }, line: { type: "none" }, ...R(i + 1) });
            sl.addText(f.tag.toUpperCase(), o({}, { x: x + 0.12, y: y + 0.12, w: Math.min(fw - 0.24, 0.18 + f.tag.length * 0.085), h: 0.3, fontFace: F.body, fontSize: 8.5, bold: true, color: C.branco, align: "center", valign: "middle", margin: 0, charSpacing: 1, ...R(i + 1) }));
          }
          if (f.marca) { // círculo de destaque sobre o frame (coordenadas relativas)
            const [mx, my, mw, mh] = f.marca;
            sl.addShape(pres.shapes.OVAL, { x: x + mx * fw, y: y + my * fh, w: mw * fw, h: mh * fh, fill: { type: "none" }, line: { color: C.laranja, width: 2.5 }, ...R(i + 1) });
          }
          if (f.tc) sl.addText(f.tc, o(T.small, { x, y: y + fh + 0.08, w: fw, h: 0.22, fontSize: 9.5, bold: true, color: C.laranja, ...R(i + 1) }));
          sl.addText(f.label || "", o({}, { x, y: y + fh + 0.32, w: fw, h: 0.5, fontFace: F.head, fontSize: 11.5, bold: true, color: C.branco, margin: 0, valign: "top", ...R(i + 1) }));
        }
        if (s.legenda) sl.addText(runs(s.legenda), o(T.body, { x: M, y: H - 1.25, w: W - 2 * M - 1, h: 0.55, fontSize: 14, color: C.suave }));
        if (s.fonte || VID) sl.addText([...(s.fonte ? [{ text: s.fonte + (VID ? "  ·  " : ""), options: { italic: true } }] : []), ...(VID ? [linkRun()] : [])], o(T.small, { x: M, y: H - 0.8, w: W - 2 * M - 1, h: 0.3, fontSize: 10 }));
        break;
      }
      case "caso": { // estudo de caso
        eyebrow(s.eyebrow || "Estudo de caso", 0.98);
        title(s.title, 1.25, W - 2 * M);
        const hasImg = !!s.image, cw = hasImg ? 8.2 : W - 2 * M, bw = (cw - 0.25) / 2, bh = 1.95;
        const blocks = [["Contexto", s.contexto, "FiMapPin"], ["Desafio", s.desafio, "FiAlertTriangle"], ["Solução", s.solucao, "FiZap"], ["Resultado", s.resultado, "FiCheckCircle"]];
        for (let i = 0; i < 4; i++) {
          const [lab, txt, ic] = blocks[i]; const x = M + (i % 2) * (bw + 0.25), y = 2.3 + Math.floor(i / 2) * (bh + 0.22), hl = i === 3;
          card(x, y, bw, bh, i + 1, { hl });
          sl.addImage({ path: await icon(ic, hl ? C.branco : C.laranja), x: x + 0.25, y: y + 0.27, w: 0.3, h: 0.3, ...R(i + 1) });
          sl.addText(lab.toUpperCase(), o(T.eyebrow, { x: x + 0.68, y: y + 0.29, w: 3, h: 0.26, color: C.branco, ...R(i + 1) }));
          sl.addText(runs(txt || "", {}, hl ? C.branco : C.laranja), o(T.body, { x: x + 0.25, y: y + 0.72, w: bw - 0.5, h: bh - 0.87, fontSize: 13.5, color: hl ? C.branco : C.texto, ...R(i + 1) }));
        }
        if (hasImg) {
          const iw = 3.45, ih = 4.12;
          if (s.image.phone) { const pw = 2.3; const g = phoneGeom(W - M - pw - 0.55, 2.25, pw); sl.addImage({ path: await phone(s.image.src, pw, at(g.img.x, g.img.y), s.image.pos), ...g.img }); }
          else sl.addImage({ path: await rounded(s.image.src, iw, ih, 0.16, at(W - M - iw, 2.3), s.image.pos), x: W - M - iw, y: 2.3, w: iw, h: ih });
          if (s.image.caption || VID) sl.addText([...(s.image.caption ? [{ text: s.image.caption + (VID ? "\n" : "") }] : []), ...(VID ? [linkRun()] : [])], o(T.small, { x: W - M - iw - 1, y: 6.47, w: iw + 1, h: VID ? 0.42 : 0.3, fontSize: 9.5, align: "right" }));
        }
        break;
      }
      case "lista": { // erros comuns / boas práticas
        head();
        const n = s.items.length, ok = s.tom === "certo", y0 = 2.45, rh = Math.min(0.95, 4.2 / n);
        const two = n > 4; const cols = two ? 2 : 1, per = Math.ceil(n / cols), cw = (W - 2 * M - (cols - 1) * 0.4) / cols, rh2 = two ? Math.min(1.25, 4.2 / per) : rh;
        for (let i = 0; i < n; i++) {
          const it = s.items[i], c = Math.floor(i / per), r = i % per, x = M + c * (cw + 0.4), y = y0 + r * rh2;
          sl.addShape(pres.shapes.OVAL, { x, y: y + 0.05, w: 0.46, h: 0.46, fill: { color: ok ? C.laranja : C.neutro }, line: { type: "none" }, ...R(i + 1) });
          sl.addImage({ path: await icon(ok ? "FiCheck" : "FiX", C.branco), x: x + 0.11, y: y + 0.16, w: 0.24, h: 0.24, ...R(i + 1) });
          sl.addText([{ text: it.titulo + (it.texto ? "\n" : ""), options: { bold: true, fontFace: F.head, fontSize: 15.5, color: C.branco } }, ...(it.texto ? runs(it.texto, { fontSize: 13, color: C.suave }) : [])], o(T.body, { x: x + 0.7, y, w: cw - 0.8, h: rh2 - 0.1, ...R(i + 1) }));
        }
        break;
      }
      case "material": { // aprofunde: capa + página + texto
        eyebrow(s.eyebrow || "Aprofunde seu conhecimento", 0.98);
        title(s.title, 1.25, 7.4);
        const dy = tLines(s.title, 7.4, tSize(s.title, 7.4)) > 1 ? 0.45 : 0, du = dy * 0.25;
        const cw = 2.3, ch = cw * 1.414;
        const cg = docGeom(W - M - cw - (s.pagina ? 2.35 : 0.2), 2.25, cw, ch);
        sl.addImage({ path: await doc(s.capa, cw, ch, at(cg.x, cg.y)), ...cg });
        if (s.pagina) {
          const pw2 = 2.15, ph2 = pw2 * 1.414, pg = docGeom(W - M - pw2, 2.75, pw2, ph2);
          sl.addImage({ path: await doc(s.pagina, pw2, ph2, at(pg.x, pg.y)), ...pg });
          sl.addText(s.paginaRotulo || "", o(T.small, { x: W - M - pw2, y: 2.75 + ph2 + 0.15, w: pw2, h: 0.3, fontSize: 9.5, align: "center" }));
        }
        const badgeCol = { "INCLUSO NO CURSO": C.laranjaEsc, "BÔNUS DO CURSO": C.laranjaEsc }[s.selo] || C.neutro;
        if (s.selo) {
          sl.addShape(RECT, { x: M, y: 2.35 + dy, w: 0.3 + s.selo.length * 0.105, h: 0.36, fill: { color: badgeCol }, line: { type: "none" } });
          sl.addText(s.selo, o({}, { x: M, y: 2.35 + dy, w: 0.3 + s.selo.length * 0.105, h: 0.36, fontFace: F.body, fontSize: 9.5, bold: true, color: C.branco, align: "center", valign: "middle", margin: 0, charSpacing: 1 }));
        }
        sl.addText([{ text: s.nome + "\n", options: { fontFace: F.head, fontSize: 20, bold: true, color: C.branco } }, { text: s.onde || "", options: { fontSize: 13, color: C.laranja, bold: true } }], o(T.body, { x: M, y: 2.9 + dy, w: 6.9, h: 0.95 }));
        sl.addText(runs(s.resumo || ""), o(T.body, { x: M, y: 3.95 + dy, w: 6.9, h: 1.3 - dy + du, fontSize: 15 }));
        if (s.uso) {
          card(M, 5.35 + du, 6.9, 0.95, 0);
          sl.addImage({ path: await icon("FiClock"), x: M + 0.22, y: 5.64 + du, w: 0.36, h: 0.36 });
          sl.addText(runs(s.uso), o(T.body, { x: M + 0.75, y: 5.45 + du, w: 6.0, h: 0.8, fontSize: 13, valign: "middle" }));
        }
        if (s.link) sl.addText([{ text: s.link.replace("https://", ""), options: { hyperlink: { url: s.link }, color: C.laranja } }], o(T.small, { x: M, y: 6.45 + du, w: 6.9, h: 0.3, fontSize: 10.5 }));
        if (s.botao) { // botão clicável (ex.: abrir o arquivo da planilha que está na mesma pasta)
          const by = s.uso ? 6.42 + du : 5.5;
          sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: by, w: 6.9, h: 0.46, rectRadius: 0.08, fill: { color: C.laranjaEsc }, line: { type: "none" }, hyperlink: { url: s.botao.url, tooltip: s.botao.dica || "Abrir" } });
          sl.addText([{ text: s.botao.texto, options: { hyperlink: { url: s.botao.url, tooltip: s.botao.dica || "Abrir" }, color: C.branco, bold: true } }], o({}, { x: M, y: by, w: 6.9, h: 0.46, fontFace: F.body, fontSize: 13, color: C.branco, align: "center", valign: "middle", margin: 0 }));
        }
        break;
      }
      case "pagina": { // página real do PDF com ampliação
        eyebrow(s.eyebrow || "Da teoria à prática", 0.98);
        title(s.title, 1.25, W - 2 * M);
        const pw = 3.3, ph = pw * 1.414, pg = docGeom(M + 0.1, 2.15, pw, ph * 0.98);
        sl.addImage({ path: await doc(s.pagina, pw, ph, at(pg.x, pg.y)), ...pg });
        const [rx, ry, rw, rh] = s.zoom;
        sl.addShape(RECT, { x: M + 0.1 + rx * pw, y: 2.15 + ry * ph, w: rw * pw, h: rh * ph, fill: { type: "none" }, line: { color: C.laranja, width: 2.25 } });
        if (s.prints) { // prova real: prints das publicações no lugar da ampliação
          const x0 = M + pw + 0.9, iw = 1.95, ih = iw * 1.5, gp = 0.3;
          for (const [i, p] of s.prints.entries()) {
            const x = x0 + i * (iw + gp);
            sl.addImage({ path: await rounded(p.src, iw, ih, 0.14, at(x, 2.15), p.pos), x, y: 2.15, w: iw, h: ih, ...R(i + 1) });
            sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + 0.12, y: 2.27, w: 0.2 + p.tag.length * 0.085, h: 0.3, rectRadius: 0.06, fill: { color: p.alerta ? C.grafite : C.laranjaEsc }, line: { type: "none" }, ...R(i + 1) });
            sl.addText(p.tag.toUpperCase(), o({}, { x: x + 0.12, y: 2.27, w: 0.2 + p.tag.length * 0.085, h: 0.3, fontFace: F.body, fontSize: 8.5, bold: true, color: C.branco, align: "center", valign: "middle", margin: 0, charSpacing: 1, ...R(i + 1) }));
            sl.addText([{ text: p.valor + "\n", options: { fontFace: F.title, fontSize: 22, color: C.laranja } }, { text: p.label, options: { fontSize: 11, color: C.suave } }], o(T.body, { x, y: 2.25 + ih, w: iw + 0.2, h: 0.85, ...R(i + 1) }));
          }
          const tx = x0 + s.prints.length * (iw + gp) + 0.1;
          sl.addText(runs(s.texto || ""), o(T.body, { x: tx, y: 2.2, w: W - M - tx, h: 3.4, fontSize: 15 }));
          if (s.rodape) fonte(s.rodape, x0, H - 1.0, 7.5);
          break;
        }
        const zw = 5.0, zh = zw * (rh * ph) / (rw * pw);
        const zh2 = Math.min(zh, 3.0), zw2 = zh2 < zh ? zw * zh2 / zh : zw;
        sl.addImage({ path: await crop(s.pagina, s.zoom, zw2, zh2, at(M + pw + 0.9, 2.15)), x: M + pw + 0.9, y: 2.15, w: zw2, h: zh2 });
        sl.addText(runs(s.texto || ""), o(T.body, { x: M + pw + 0.9, y: 2.3 + zh2, w: W - M - (M + pw + 0.9), h: 1.6, fontSize: 15 }));
        if (s.rodape) fonte(s.rodape, M + pw + 0.9, H - 1.0, 7);
        break;
      }
      case "artigos": {
        head();
        const n = s.items.length, gap = 0.3, cw = (W - 2 * M - gap * (n - 1)) / n;
        for (let i = 0; i < n; i++) {
          const a = s.items[i], x = M + i * (cw + gap), y = 2.55;
          card(x, y, cw, 3.8, 0);
          sl.addImage({ path: await icon("FiFileText"), x: x + 0.3, y: y + 0.32, w: 0.36, h: 0.36 });
          sl.addText("ARTIGO NO SITE", o(T.eyebrow, { x: x + 0.78, y: y + 0.38, w: 2.5, h: 0.25, color: C.suave }));
          sl.addText(a.titulo, o({}, { x: x + 0.3, y: y + 0.87, w: cw - 0.6, h: 1.0, fontFace: F.head, fontSize: 16, bold: true, color: C.branco, margin: 0, valign: "top" }));
          sl.addText(runs(a.resumo || ""), o(T.body, { x: x + 0.3, y: y + 1.9, w: cw - 1.55, h: 1.55, fontSize: 12, color: C.suave }));
          sl.addImage({ path: await qr(a.url), x: x + cw - 1.15, y: y + 2.55, w: 0.9, h: 0.9, hyperlink: { url: a.url, tooltip: a.titulo } });
          sl.addText([{ text: "Abrir artigo", options: { hyperlink: { url: a.url }, color: C.laranja, bold: true } }], o(T.small, { x: x + 0.3, y: y + 3.2, w: 1.8, h: 0.3, fontSize: 11 }));
        }
        if (s.nota) fonte(s.nota, M, 6.5, W - 2 * M);
        break;
      }
      case "exercicio": {
        eyebrow(s.eyebrow || "Exercício prático", 0.98);
        title(s.title, 1.25, 8);
        sl.addText(lines(s.passos.map((p, i) => `==${String(i + 1).padStart(2, "0")}==   ${p}`), { fontSize: 16 }, 14), o(T.body, { x: M, y: 2.45, w: 7.6, h: 3.6 }));
        const bx = 9.05, bw = W - M - bx;
        sl.addShape(RECT, { x: bx, y: 2.4, w: bw, h: 3.85, fill: { color: C.terracota }, line: { type: "none" } });
        sl.addShape(RECT, { x: bx, y: 2.4, w: bw, h: 0.05, fill: { color: C.laranja }, line: { type: "none" } });
        sl.addImage({ path: await icon(s.icon || "FiEdit3", C.branco), x: bx + 0.35, y: 2.75, w: 0.5, h: 0.5 });
        sl.addText([{ text: "ENTREGA\n", options: { fontSize: 10, bold: true, charSpacing: 2 } }, ...runs(s.entrega || "", { fontSize: 15 }, C.branco)], o(T.body, { x: bx + 0.35, y: 3.45, w: bw - 0.7, h: 1.55, color: C.branco }));
        if (s.material) sl.addText([{ text: "USE\n", options: { fontSize: 10, bold: true, charSpacing: 2 } }, { text: s.material, options: { fontSize: 13 } }], o(T.body, { x: bx + 0.35, y: 5.05, w: bw - 0.7, h: 1.05, color: C.branco }));
        break;
      }
      case "resumo": {
        head();
        const n = s.items.length, cols = n > 4 ? 3 : 2, rows = Math.ceil(n / cols), gap = 0.25, cw = (W - 2 * M - gap * (cols - 1)) / cols, rh = Math.min(1.85, (4.35 - gap * (rows - 1)) / rows);
        for (const [i, it] of s.items.entries()) {
          const x = M + (i % cols) * (cw + gap), y = 2.45 + Math.floor(i / cols) * (rh + gap);
          card(x, y, cw, rh, 0);
          sl.addText(String(i + 1).padStart(2, "0"), o({}, { x: x + 0.3, y: y + 0.27, w: 0.8, h: 0.45, fontFace: F.title, fontSize: 18, color: C.laranja, margin: 0 }));
          sl.addText(runs(it), o(T.body, { x: x + 1.05, y: y + 0.24, w: cw - 1.3, h: rh - 0.4, fontSize: 15 }));
        }
        break;
      }
      case "numeros": { // destaques numéricos
        head();
        const n = s.items.length, gap = 0.3, cw = (W - 2 * M - gap * (n - 1)) / n;
        for (const [i, it] of s.items.entries()) {
          const x = M + i * (cw + gap), y = 2.8;
          sl.addText(it.valor, o({}, { x, y, w: cw, h: 1.3, fontFace: F.title, fontSize: it.valor.length > 6 ? 44 : 60, color: C.laranja, margin: 0, valign: "bottom", ...R(i + 1) }));
          sl.addShape(RECT, { x, y: y + 1.38, w: Math.min(cw - 0.3, 2.6), h: 0.02, fill: { color: C.linha }, line: { type: "none" }, ...R(i + 1) });
          sl.addText(runs(it.texto), o(T.body, { x, y: y + 1.5, w: cw - 0.2, h: 1.5, fontSize: 15, ...R(i + 1) }));
        }
        if (s.nota) fonte(s.nota, M, 6.45, W - 2 * M);
        break;
      }
      case "tabela": {
        head();
        const rows = [s.cabecalho.map(c => ({ text: c, options: { bold: true, color: C.branco, fill: { color: C.laranjaEsc }, fontFace: F.body, fontSize: 13 } }))]
          .concat(s.linhas.map((l, i) => l.map((c, j) => ({ text: c, options: { color: j === 0 ? C.branco : C.texto, fill: { color: i % 2 ? C.card2 : C.card }, fontFace: F.body, fontSize: 13, bold: j === 0 } }))));
        sl.addTable(rows, { x: M, y: 2.45, w: W - 2 * M, colW: s.colW, border: { type: "solid", pt: 0.5, color: C.linha }, margin: [6, 10, 6, 10], valign: "middle" });
        if (s.nota) fonte(s.nota, M, 6.45, W - 2 * M);
        break;
      }
      case "linhaTempo": {
        head();
        const n = s.items.length, x0 = M + 0.2, x1 = W - M - 0.2, y = 3.55;
        sl.addShape(pres.shapes.LINE, { x: x0, y, w: x1 - x0, h: 0, line: { color: C.linha, width: 2 } });
        for (const [i, it] of s.items.entries()) {
          const x = x0 + (x1 - x0) * (n === 1 ? 0.5 : i / (n - 1));
          const hl = s.destaque && s.destaque.includes(i);
          sl.addShape(pres.shapes.OVAL, { x: x - 0.17, y: y - 0.17, w: 0.34, h: 0.34, fill: { color: hl ? C.laranja : C.fundoEsc }, line: { color: C.laranja, width: 2 }, ...R(i + 1) });
          const tw = Math.min(2.0, (x1 - x0) / (n - 1) - 0.05);
          // nas pontas a caixa encolhe até a margem (não invade a vizinha nem passa da borda)
          const lft = Math.max(M, x - tw / 2), rgt = Math.min(W - M, x + tw / 2), tx = lft, tww = rgt - lft;
          const al = lft > x - tw / 2 + 0.01 ? "left" : rgt < x + tw / 2 - 0.01 ? "right" : "center";
          sl.addText(it.titulo, o({}, { x: tx, y: y - 1.0, w: tww, h: 0.7, fontFace: F.head, fontSize: 13, bold: true, color: hl ? C.laranja : C.branco, align: al, valign: "bottom", margin: 0, ...R(i + 1) }));
          if (it.texto) sl.addText(runs(it.texto), o(T.small, { x: tx, y: y + 0.35, w: tww, h: 1.0, fontSize: n > 6 ? 10 : 11, align: al, ...R(i + 1) }));
        }
        if (s.legenda) sl.addText(runs(s.legenda), o(T.body, { x: M, y: 5.35, w: W - 2 * M, h: 0.9, fontSize: 16 }));
        break;
      }
      case "citacao": { // slide laranja: título grande em branco (regra da marca), texto pequeno em grafite escuro
        sl.addText("“", o({}, { x: M - 0.1, y: 0.75, w: 1.5, h: 1.5, fontFace: F.title, fontSize: 120, color: C.branco, margin: 0 }));
        sl.addText(runs(UP(s.text), { fontFace: F.title }, C.branco), o(T.title, { x: M + 0.9, y: 1.85, w: W - 2 * M - 1.8, h: 3.2, fontSize: Math.min(s.size || 36, 36), valign: "middle", lineSpacingMultiple: 1.0 }));
        if (s.autor) sl.addText(s.autor, o(T.small, { x: M + 0.9, y: 5.25, w: 8, h: 0.4, fontSize: 13, color: C.grafiteEsc, bold: true }));
        break;
      }
      case "galeria": { // grade de fotos reais com legenda curta
        head();
        const n = s.items.length, gap = 0.2, fw = Math.min(1.9, (W - 2 * M - gap * (n - 1)) / n), fh = fw * 1.7;
        const total = n * fw + (n - 1) * gap, x0 = M + (W - 2 * M - total) / 2, y = 2.35;
        for (let i = 0; i < n; i++) {
          const it = s.items[i], x = x0 + i * (fw + gap);
          sl.addImage({ path: await rounded(it.src, fw, fh, 0.14, at(x, y), it.pos), x, y, w: fw, h: fh, ...R(i + 1) });
          sl.addText(it.label, o({}, { x, y: y + fh + 0.1, w: fw, h: 0.55, fontFace: F.head, fontSize: 11.5, bold: true, color: C.branco, margin: 0, valign: "top", ...R(i + 1) }));
        }
        if (s.legenda || VID) sl.addText([...(s.legenda ? runs(s.legenda + (VID ? "  " : "")) : []), ...(VID ? [linkRun()] : [])], o(T.body, { x: M, y: H - 1.15, w: W - 2 * M, h: 0.5, fontSize: 14, color: C.suave }));
        break;
      }
      case "paleta": { // identidade: cores com código e uso
        head();
        const n = s.items.length, gap = 0.25, cw = (W - 2 * M - gap * (n - 1)) / n, y = 2.45;
        for (const [i, it] of s.items.entries()) {
          const x = M + i * (cw + gap);
          sl.addShape(RECT, { x, y, w: cw, h: 2.0, fill: { color: it.cor }, line: { color: C.linha, width: 1 }, ...R(i + 1) });
          sl.addText(it.nome, o({}, { x, y: y + 2.2, w: cw, h: 0.4, fontFace: F.head, fontSize: 15, bold: true, color: C.branco, margin: 0, ...R(i + 1) }));
          sl.addText("#" + it.cor, o(T.small, { x, y: y + 2.6, w: cw, h: 0.3, fontSize: 11, bold: true, color: C.laranja, ...R(i + 1) }));
          sl.addText(runs(it.uso), o(T.small, { x, y: y + 2.95, w: cw - 0.05, h: 1.1, fontSize: 11, color: C.texto, ...R(i + 1) }));
        }
        if (s.nota) fonte(s.nota, M, 6.55, W - 2 * M);
        break;
      }
      case "tipografia": { // identidade: escala tipográfica
        head();
        let y = 2.4;
        for (const [i, it] of s.items.entries()) {
          const face = it.fonte === "body" ? F.body : it.fonte === "title" ? F.title : F.head;
          sl.addText(it.rotulo, o(T.small, { x: M, y: y + 0.08, w: 2.6, h: 0.5, fontSize: 11, bold: true, ...R(i + 1) }));
          sl.addText(it.exemplo, o({}, { x: M + 2.8, y, w: W - 2 * M - 2.8, h: it.h || 0.75, fontFace: face, fontSize: it.tamanho, bold: face !== F.title && !!it.bold, color: it.laranja ? C.laranja : C.branco, margin: 0, valign: "top", charSpacing: it.charSpacing || 0, ...R(i + 1) }));
          y += (it.h || 0.75) + 0.12;
        }
        break;
      }
      case "encerramento": {
        const wmh = 0.34;
        sl.addImage({ path: wm.path, x: W - M - wmh * wm.ratio, y: 0.5, w: wmh * wm.ratio, h: wmh });
        sl.addText((s.eyebrow || "Próxima aula").toUpperCase(), o(T.eyebrow, { x: M, y: 2.2, w: 6, h: 0.3, fontSize: 12 }));
        const tw = 11.2; let z = Math.min(s.size || 54, 54); while (z > 34 && tLines(s.title, tw, z) > 2) z -= 2;
        const nl = tLines(s.title, tw, z);
        sl.addText(runs(UP(s.title), { fontFace: F.title }), o({}, { x: M - 0.03, y: 2.6, w: tw, h: nl * z / 72 + 0.2, fontFace: F.title, fontSize: z, color: C.branco, margin: 0, valign: "top", lineSpacingMultiple: 0.92 }));
        if (s.sub) sl.addText(runs(s.sub), o(T.body, { x: M, y: 2.6 + nl * z / 72 + 0.45, w: 9, h: 0.9, fontSize: 18, color: C.suave }));
        sl.addText("Método desenvolvido pela DocMe Comunicação", o(T.small, { x: M, y: H - 0.65, w: 6, h: 0.3, fontSize: 10 }));
        sl.addText(meta.rotulo, o(T.small, { x: W - M - 4, y: H - 0.65, w: 4, h: 0.3, fontSize: 10, align: "right" }));
        break;
      }
      default: throw new Error("tipo desconhecido: " + s.type);
    }
  }
  await pres.writeFile({ fileName: out });
  return { slides: L.slides.length };
}

if (require.main === module) {
  build(process.argv[2], process.argv[3]).then(r => console.log("ok", process.argv[3], r.slides, "slides")).catch(e => { console.error(e); process.exit(1); });
}
module.exports = { build, duracao, segundos, videoDe };
