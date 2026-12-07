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
const C = {
  laranja: "E7570C", laranjaEsc: "C2410C", terracota: "9A3412",
  grafite: "2B2A30", grafiteEsc: "1F1E24", fundoEsc: "1B1A1F",
  muted: "6E6D73", linha: "E7E5E1", cinza: "F4F3F1", creme: "FDF1EA", branco: "FFFFFF",
};
const F = { head: "Sora", body: "Inter" };
const W = 13.333, H = 7.5, M = 0.65;
const DPI = 160;

// ---------- utilidades de imagem ----------
function key(...a) { return crypto.createHash("md5").update(JSON.stringify(a)).digest("hex").slice(0, 16); }
function asset(p) { return path.isAbsolute(p) ? p : path.join(ASSETS, p); }
async function cached(k, ext, fn) {
  const f = path.join(CACHE, k + "." + ext);
  if (!fs.existsSync(f)) fs.writeFileSync(f, await fn());
  return f;
}
// imagem recortada (cover), cantos arredondados, achatada sobre a cor de fundo
async function rounded(src, w, h, r = 0.18, bg = C.branco, pos = "attention") {
  const wp = Math.round(w * DPI), hp = Math.round(h * DPI), rp = Math.round(r * DPI);
  return cached(key("r", src, w, h, r, bg, pos), "jpg", async () => {
    const img = await sharp(asset(src)).resize(wp, hp, { fit: "cover", position: pos }).toBuffer();
    const mask = Buffer.from(`<svg width="${wp}" height="${hp}"><rect width="${wp}" height="${hp}" rx="${rp}" ry="${rp}"/></svg>`);
    return sharp(img).composite([{ input: mask, blend: "dest-in" }]).flatten({ background: "#" + bg }).jpeg({ quality: 86 }).toBuffer();
  });
}
// celular: moldura grafite + tela arredondada
async function phone(src, w, bg = C.branco, pos = "attention") {
  const h = w * 2.04;
  const wp = Math.round(w * DPI), hp = Math.round(h * DPI);
  const b = Math.round(wp * 0.045), r = Math.round(wp * 0.17), rs = Math.round(wp * 0.13);
  const sw = wp - 2 * b, sh = hp - 2 * b;
  return cached(key("ph", src, w, bg, pos), "jpg", async () => {
    let screen;
    if (src) {
      const img = await sharp(asset(src)).resize(sw, sh, { fit: "cover", position: pos }).toBuffer();
      const mask = Buffer.from(`<svg width="${sw}" height="${sh}"><rect width="${sw}" height="${sh}" rx="${rs}" ry="${rs}"/></svg>`);
      screen = await sharp(img).composite([{ input: mask, blend: "dest-in" }]).png().toBuffer();
    }
    const body = Buffer.from(`<svg width="${wp + 40}" height="${hp + 40}"><defs><filter id="s" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="9"/></filter></defs>
      <rect x="24" y="30" width="${wp - 8}" height="${hp - 8}" rx="${r}" fill="#000" opacity="0.18" filter="url(#s)"/>
      <rect x="20" y="20" width="${wp}" height="${hp}" rx="${r}" fill="#${C.fundoEsc}"/>
      <rect x="${20 + b}" y="${20 + b}" width="${sw}" height="${sh}" rx="${rs}" fill="#3a3940"/></svg>`);
    const layers = screen ? [{ input: screen, left: 20 + b, top: 20 + b }] : [];
    return sharp(body).composite(layers).flatten({ background: "#" + bg }).jpeg({ quality: 88 }).toBuffer();
  });
}
function phoneGeom(x, y, w) { // posição da tela dentro do PNG do celular (para o vídeo)
  const pad = 20 / DPI, b = w * 0.045;
  return { img: { x: x - pad, y: y - pad, w: w + 40 / DPI, h: w * 2.04 + 40 / DPI }, screen: { x: x + b, y: y + b, w: w - 2 * b, h: w * 2.04 - 2 * b } };
}
// documento (capa/página de PDF) com sombra suave
async function doc(src, w, h, bg = C.branco) {
  const wp = Math.round(w * DPI), hp = Math.round(h * DPI), pad = 30;
  return cached(key("doc", src, w, h, bg), "jpg", async () => {
    const img = await sharp(asset(src)).resize(wp, hp, { fit: "cover", position: "top" }).toBuffer();
    const sh = Buffer.from(`<svg width="${wp + 2 * pad}" height="${hp + 2 * pad}"><defs><filter id="s"><feGaussianBlur stdDeviation="10"/></filter></defs><rect x="${pad + 4}" y="${pad + 10}" width="${wp}" height="${hp}" rx="6" fill="#000" opacity="0.2" filter="url(#s)"/></svg>`);
    return sharp(sh).composite([{ input: img, left: pad, top: pad }]).flatten({ background: "#" + bg }).jpeg({ quality: 88 }).toBuffer();
  });
}
function docGeom(x, y, w, h) { const p = 30 / DPI; return { x: x - p, y: y - p, w: w + 2 * p, h: h + 2 * p }; }
// recorte ampliado de uma página (zoom)
async function crop(src, rel, w, h, bg = C.branco) {
  const wp = Math.round(w * DPI), hp = Math.round(h * DPI);
  return cached(key("crop", src, rel, w, h), "jpg", async () => {
    const m = await sharp(asset(src)).metadata();
    const ex = { left: Math.round(rel[0] * m.width), top: Math.round(rel[1] * m.height), width: Math.round(rel[2] * m.width), height: Math.round(rel[3] * m.height) };
    const img = await sharp(asset(src)).extract(ex).resize(wp, hp, { fit: "cover" }).toBuffer();
    const r = Math.round(0.12 * DPI);
    const mask = Buffer.from(`<svg width="${wp}" height="${hp}"><rect width="${wp}" height="${hp}" rx="${r}"/></svg>`);
    const border = Buffer.from(`<svg width="${wp}" height="${hp}"><rect x="3" y="3" width="${wp - 6}" height="${hp - 6}" rx="${r}" fill="none" stroke="#${C.laranja}" stroke-width="6"/></svg>`);
    return sharp(img).composite([{ input: mask, blend: "dest-in" }, { input: border }]).flatten({ background: "#" + bg }).jpeg({ quality: 90 }).toBuffer();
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

async function wordmark() { // marca + "Storymaker" (grafite) + "Oficial" (laranja) como imagem: fica igual em qualquer programa
  const f = await cached("wordmark-v2", "png", async () => {
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="200"><rect x="0" y="22" width="156" height="156" rx="44" fill="#e7570c"/><circle cx="78" cy="100" r="41" fill="#1b1a1f" stroke="#fff" stroke-width="14"/><text x="196" y="138" font-family="Sora" font-weight="700" font-size="108" letter-spacing="-2"><tspan fill="#2b2a30">Storymaker</tspan><tspan fill="#e7570c">Oficial</tspan></text></svg>`;
    return sharp(Buffer.from(svg)).trim({ threshold: 1 }).png().toBuffer();
  });
  const m = await sharp(f).metadata();
  return { path: f, ratio: m.width / m.height };
}

// ---------- textos ----------
const T = {
  eyebrow: { fontFace: F.body, fontSize: 10, bold: true, color: C.laranja, charSpacing: 3, margin: 0 },
  title: { fontFace: F.head, fontSize: 32, bold: true, color: C.grafite, margin: 0, valign: "top" },
  body: { fontFace: F.body, fontSize: 16, color: C.grafite, margin: 0, valign: "top" },
  small: { fontFace: F.body, fontSize: 12, color: C.muted, margin: 0, valign: "top" },
};
function o(base, extra) { return Object.assign({ isTextBox: true }, JSON.parse(JSON.stringify(base)), extra); }
// marcação simples: **negrito** e ==laranja==
function runs(text, base = {}) {
  const parts = []; const re = /(\*\*[^*]+\*\*|==[^=]+==)/g; let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) parts.push({ text: text.slice(last, m.index), options: {} });
    const t = m[0];
    if (t.startsWith("**")) parts.push({ text: t.slice(2, -2), options: { bold: true } });
    else parts.push({ text: t.slice(2, -2), options: { color: C.laranja, bold: true } });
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
function notesText(n, s) {
  if (!n) return "";
  const L = [];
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
  const mark = await logoMark();
  const wm = await wordmark();
  const wmH = 0.26, wmW = wmH * wm.ratio;

  const chrome = [
    { image: { x: W - M - wmW, y: 0.36, w: wmW, h: wmH, path: wm.path } },
    { text: { text: `${meta.rotulo.toUpperCase()}  ·  ${meta.curto.toUpperCase()}`, options: { x: M, y: 0.33, w: 7, h: 0.32, fontFace: F.body, fontSize: 9, bold: true, color: C.muted, charSpacing: 2, margin: 0, valign: "middle" } } },
    { text: { text: "Método desenvolvido pela DocMe Comunicação", options: { x: M, y: H - 0.55, w: 6, h: 0.3, fontFace: F.body, fontSize: 8.5, color: C.muted, margin: 0, valign: "middle" } } },
  ];
  pres.defineSlideMaster({ title: "CONTEUDO", background: { color: C.branco }, objects: chrome,
    slideNumber: { x: W - M - 0.6, y: H - 0.55, w: 0.6, h: 0.3, fontFace: F.body, fontSize: 9, color: C.muted, align: "right" } });
  pres.defineSlideMaster({ title: "CAPA", background: { color: C.branco }, objects: [] });

  let reveal = 0; // contador de grupos de revelação
  const R = (g) => ({ objectName: `rv${String(g).padStart(2, "0")}_${++reveal}` });

  for (const s of L.slides) {
    const sl = pres.addSlide({ masterName: s.type === "capa" || s.type === "encerramento" ? "CAPA" : "CONTEUDO" });
    sl.addNotes(notesText(s.notes, s));
    // estimativa de linhas do título (Sora bold ≈ 0,55 em por caractere)
    const tLines = (t, w, size = 32) => Math.ceil((t || "").replace(/==|\*\*/g, "").length * 0.55 * size / 72 / w);
    const title = (t, y = 0.95, wTitle = W - 2 * M) => { if (t) sl.addText(runs(t), o(T.title, { x: M, y, w: wTitle, h: tLines(t, wTitle) > 1 ? 1.05 : 0.6 })); };
    const eyebrow = (t, y = 0.95) => { if (t) { sl.addShape(pres.shapes.RECTANGLE, { x: M, y: y + 0.055, w: 0.11, h: 0.11, fill: { color: C.laranja }, line: { type: "none" } }); sl.addText(t.toUpperCase(), o(T.eyebrow, { x: M + 0.22, y, w: 8, h: 0.22 })); } };
    const head = () => { eyebrow(s.eyebrow, 0.98); title(s.title, 1.28, s.titleW || W - 2 * M); };
    const fonte = (txt, x = M, y = H - 0.95, w = 8) => { if (txt) sl.addText(txt, o(T.small, { x, y, w, h: 0.3, fontSize: 10, italic: true })); };

    switch (s.type) {
      case "capa": {
        const tag = meta.tag || (meta.tipo === "bonus" ? "BÔNUS" : "AULA");
        sl.addImage({ path: wm.path, x: M, y: 0.5, w: 0.34 * wm.ratio, h: 0.34 });
        sl.addText(`CURSO STORYMAKER OFICIAL`, o(T.small, { x: W - M - 5, y: 0.5, w: 5, h: 0.34, align: "right", valign: "middle", fontSize: 10, bold: true, charSpacing: 2 }));
        sl.addText([{ text: tag + " ", options: { color: C.muted } }, { text: meta.numero, options: { color: C.laranja } }], o({}, { x: M, y: 1.55, w: 6, h: 0.6, fontFace: F.head, fontSize: 24, bold: true, margin: 0 }));
        sl.addText(runs(s.title), o({}, { x: M - 0.05, y: 2.2, w: W - 2 * M, h: 3.3, fontFace: F.head, fontSize: s.titleSize || 88, bold: true, color: C.grafite, margin: 0, valign: "middle", lineSpacingMultiple: 0.88 }));
        sl.addText(s.subtitle || "", o(T.body, { x: M, y: 5.65, w: 8.5, h: 0.7, fontSize: 18, color: C.muted }));
        sl.addText("Método desenvolvido pela DocMe Comunicação", o(T.small, { x: M, y: H - 0.65, w: 6, h: 0.3, fontSize: 10 }));
        sl.addText(duracao(L).texto, o(T.small, { x: W - M - 4, y: H - 0.65, w: 4, h: 0.3, fontSize: 10, align: "right" }));
        break;
      }
      case "declaracao": { // frase grande + imagem opcional (celular ou foto)
        const hasImg = !!s.image;
        eyebrow(s.eyebrow, 1.15);
        sl.addText(runs(s.text), o(T.title, { x: M, y: 1.55, w: hasImg ? 7.4 : W - 2 * M - 1, h: 3.2, fontSize: s.size || 36, valign: "top", lineSpacingMultiple: 1.05 }));
        if (s.sub) sl.addText(runs(s.sub), o(T.body, { x: M, y: 4.95, w: hasImg ? 7.2 : 10, h: 1.4, fontSize: 17, color: C.muted }));
        if (hasImg) {
          if (s.image.phone) { const pw = 2.35; const g = phoneGeom(W - M - pw - 0.4, 1.05, pw); sl.addImage({ path: await phone(s.image.src, pw, C.branco, s.image.pos), ...g.img }); }
          else { const iw = s.image.w || 3.6, ih = s.image.h || 4.8; sl.addImage({ path: await rounded(s.image.src, iw, ih, 0.2, C.branco, s.image.pos), x: W - M - iw, y: 1.15, w: iw, h: ih }); }
          if (s.image.caption) sl.addText(s.image.caption, o(T.small, { x: W - M - 4.2, y: 6.25, w: 4.2, h: 0.4, fontSize: 10, align: "right" }));
        }
        break;
      }
      case "objetivos": {
        head();
        const n = s.items.length, gap = 0.3, cw = (W - 2 * M - gap * (n - 1)) / n;
        for (const [i, it] of s.items.entries()) {
          const x = M + i * (cw + gap), y = 2.75;
          sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: cw, h: 3.4, rectRadius: 0.12, fill: { color: C.cinza }, line: { type: "none" }, ...R(i + 1) });
          sl.addText(String(i + 1).padStart(2, "0"), o({}, { x: x + 0.35, y: y + 0.35, w: 1.5, h: 0.8, fontFace: F.head, fontSize: 40, bold: true, color: C.laranja, margin: 0, ...R(i + 1) }));
          sl.addText(runs(it), o(T.body, { x: x + 0.35, y: y + 1.35, w: cw - 0.7, h: 1.85, fontSize: 16, ...R(i + 1) }));
        }
        break;
      }
      case "cards": { // 2 a 4 cartões com ícone
        head();
        const n = s.items.length, gap = 0.3, cw = (W - 2 * M - gap * (n - 1)) / n, y = s.y || 2.65, ch = s.h || 3.5;
        for (let i = 0; i < n; i++) {
          const it = s.items[i], x = M + i * (cw + gap);
          sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: cw, h: ch, rectRadius: 0.12, fill: { color: it.destaque ? C.creme : C.cinza }, line: { type: "none" }, ...R(i + 1) });
          sl.addShape(pres.shapes.OVAL, { x: x + 0.35, y: y + 0.35, w: 0.7, h: 0.7, fill: { color: C.branco }, line: { type: "none" }, ...R(i + 1) });
          sl.addImage({ path: await icon(it.icon || "FiCircle"), x: x + 0.5, y: y + 0.5, w: 0.4, h: 0.4, ...R(i + 1) });
          sl.addText(runs(it.titulo), o({}, { x: x + 0.35, y: y + 1.3, w: cw - 0.7, h: 0.6, fontFace: F.head, fontSize: 18, bold: true, color: C.grafite, margin: 0, valign: "top", ...R(i + 1) }));
          sl.addText(runs(it.texto || ""), o(T.body, { x: x + 0.35, y: y + 1.95, w: cw - 0.7, h: ch - 2.2, fontSize: 14, color: C.grafite, ...R(i + 1) }));
        }
        if (s.nota) fonte(s.nota, M, 6.5, W - 2 * M);
        break;
      }
      case "equacao": { // A + B + C = D
        head();
        const n = s.items.length, gap = 0.55, bw = (W - 2 * M - 3.0 - gap * n) / n, y = 3.1, bh = 1.7;
        for (const [i, it] of s.items.entries()) {
          const x = M + i * (bw + gap);
          sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: bw, h: bh, rectRadius: 0.12, fill: { color: C.cinza }, line: { type: "none" }, ...R(i + 1) });
          sl.addImage({ path: await icon(it.icon), x: x + bw / 2 - 0.22, y: y + 0.25, w: 0.44, h: 0.44, ...R(i + 1) });
          sl.addText(it.texto, o({}, { x: x + 0.15, y: y + 0.85, w: bw - 0.3, h: 0.65, fontFace: F.head, fontSize: 17, bold: true, color: C.grafite, align: "center", margin: 0, valign: "middle", ...R(i + 1) }));
          sl.addText(i < n - 1 ? "+" : "=", o({}, { x: x + bw, y, w: gap, h: bh, fontFace: F.head, fontSize: 30, bold: true, color: C.laranja, align: "center", valign: "middle", margin: 0, ...R(i + 1) }));
        }
        const rx = M + n * (bw + gap);
        sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: rx, y, w: W - M - rx, h: bh, rectRadius: 0.12, fill: { color: C.laranja }, line: { type: "none" }, ...R(n + 1) });
        sl.addText(s.resultado, o({}, { x: rx + 0.15, y, w: W - M - rx - 0.3, h: bh, fontFace: F.head, fontSize: 24, bold: true, color: C.branco, align: "center", valign: "middle", margin: 0, ...R(n + 1) }));
        if (s.legenda) sl.addText(runs(s.legenda), o(T.body, { x: M, y: 5.35, w: W - 2 * M, h: 1, fontSize: 16, color: C.muted }));
        break;
      }
      case "fluxo": { // etapas horizontais
        head();
        const n = s.items.length, gap = 0.18, bw = (W - 2 * M - gap * (n - 1)) / n, y = s.y || 2.85;
        for (const [i, it] of s.items.entries()) {
          const x = M + i * (bw + gap);
          const hl = s.destaque && s.destaque.includes(i);
          sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: bw, h: 2.9, rectRadius: 0.1, fill: { color: hl ? C.laranjaEsc : C.cinza }, line: { type: "none" }, ...R(i + 1) });
          sl.addText(String(i + 1).padStart(2, "0"), o({}, { x: x + 0.25, y: y + 0.25, w: 1, h: 0.5, fontFace: F.head, fontSize: 22, bold: true, color: hl ? C.branco : C.laranja, margin: 0, ...R(i + 1) }));
          if (it.icon) sl.addImage({ path: await icon(it.icon, hl ? C.branco : C.grafite), x: x + bw - 0.6, y: y + 0.28, w: 0.34, h: 0.34, ...R(i + 1) });
          sl.addText(it.titulo, o({}, { x: x + 0.25, y: y + 0.95, w: bw - 0.45, h: 0.75, fontFace: F.head, fontSize: n > 5 ? 14 : 16, bold: true, color: hl ? C.branco : C.grafite, margin: 0, valign: "top", ...R(i + 1) }));
          if (it.texto) sl.addText(runs(it.texto), o(T.body, { x: x + 0.25, y: y + 1.7, w: bw - 0.45, h: 1.05, fontSize: n > 5 ? 11.5 : 12.5, color: hl ? C.branco : C.grafite, ...R(i + 1) }));
        }
        if (s.legenda) sl.addText(runs(s.legenda), o(T.body, { x: M, y: y + 3.15, w: W - 2 * M, h: 0.7, fontSize: 15, color: C.muted, ...R(n + 1) }));
        break;
      }
      case "comparacao": { // duas colunas, opcionalmente com imagens
        head();
        const cw = (W - 2 * M - 0.4) / 2, y = 2.5;
        for (const [i, col] of [s.esquerda, s.direita].entries()) {
          const x = M + i * (cw + 0.4), good = col.tom === "certo", bad = col.tom === "errado";
          sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: cw, h: 3.95, rectRadius: 0.12, fill: { color: good ? C.creme : C.cinza }, line: { type: "none" }, ...R(i + 1) });
          const ic = good ? "FiCheck" : bad ? "FiX" : col.icon || "FiCircle";
          sl.addShape(pres.shapes.OVAL, { x: x + 0.3, y: y + 0.3, w: 0.5, h: 0.5, fill: { color: good ? C.laranja : bad ? C.grafite : C.branco }, line: { type: "none" }, ...R(i + 1) });
          sl.addImage({ path: await icon(ic, good || bad ? C.branco : C.laranja), x: x + 0.42, y: y + 0.42, w: 0.26, h: 0.26, ...R(i + 1) });
          sl.addText(col.titulo, o({}, { x: x + 0.95, y: y + 0.3, w: cw - 1.2, h: 0.5, fontFace: F.head, fontSize: 18, bold: true, color: C.grafite, margin: 0, valign: "middle", ...R(i + 1) }));
          if (col.imagens) {
            const k = col.imagens.length, iw = Math.min(1.25, (cw - 0.6 - 0.15 * (k - 1)) / k), ih = iw * 1.42;
            for (let j = 0; j < k; j++) {
              const im = col.imagens[j];
              sl.addImage({ path: await rounded(im.src, iw, ih, 0.12, good ? C.creme : C.cinza), x: x + 0.3 + j * (iw + 0.15), y: y + 1.0, w: iw, h: ih, ...R(i + 1) });
              if (im.label) sl.addText(im.label, o(T.small, { x: x + 0.3 + j * (iw + 0.15), y: y + 1.05 + ih, w: iw, h: 0.28, fontSize: 9.5, bold: true, align: "center", ...R(i + 1) }));
            }
            if (col.itens) sl.addText(lines(col.itens, { fontSize: 13, bullet: { indent: 12 } }, 4), o(T.body, { x: x + 0.3, y: y + 1.0 + ih + 0.42, w: cw - 0.6, h: 3.95 - (1.4 + ih) - 0.15, ...R(i + 1) }));
          } else if (col.itens) {
            sl.addText(lines(col.itens, { fontSize: 15, bullet: { indent: 14 } }, 10), o(T.body, { x: x + 0.3, y: y + 1.05, w: cw - 0.6, h: 2.7, ...R(i + 1) }));
          }
        }
        if (s.legenda) sl.addText(runs(s.legenda), o(T.body, { x: M, y: 6.55, w: W - 2 * M, h: 0.4, fontSize: 13, color: C.muted }));
        break;
      }
      case "exemplo": { // celular com vídeo ou frame + o que observar
        eyebrow(s.eyebrow || "Exemplo real", 0.98);
        title(s.title, 1.28, 7.6);
        const pw = 2.45, px = W - M - pw - 0.35, py = 0.95;
        const g = phoneGeom(px, py, pw);
        const poster = s.video ? `clips/${s.video}.jpg` : s.frame;
        sl.addImage({ path: await phone(poster, pw), ...g.img });
        if (s.video) {
          const clip = asset(`clips/${s.video}.mp4`);
          sl.addMedia({ type: "video", path: clip, cover: "image/jpeg;base64," + fs.readFileSync(asset(`clips/${s.video}.jpg`)).toString("base64"), ...g.screen });
        }
        let y = 2.4;
        if (s.observe) {
          sl.addText("O QUE OBSERVAR", o(T.eyebrow, { x: M, y, w: 6, h: 0.25, color: C.muted }));
          sl.addText(lines(s.observe, { fontSize: 15, bullet: { indent: 14 } }, 8), o(T.body, { x: M, y: y + 0.35, w: 7.4, h: 1.9 }));
          y += 2.4;
        }
        if (s.estrategia) {
          sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y, w: 7.4, h: 1.25, rectRadius: 0.1, fill: { color: C.creme }, line: { type: "none" } });
          sl.addText(runs(s.estrategia), o(T.body, { x: M + 0.25, y: y + 0.15, w: 6.9, h: 0.95, fontSize: 14, valign: "middle" }));
        }
        const src = s.fonte;
        if (src) {
          const qy = H - 1.5;
          if (src.link) sl.addImage({ path: await qr(src.link), x: px - 1.3, y: qy - 0.15, w: 0.95, h: 0.95 });
          sl.addText([{ text: src.titulo + "\n", options: { bold: true, color: C.grafite } }, { text: src.detalhe, options: { color: C.muted, ...(src.link ? { hyperlink: { url: src.link } } : {}) } }], o(T.small, { x: M, y: qy, w: px - M - 1.5, h: 0.75, fontSize: 10, valign: "middle" }));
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
          sl.addImage({ path: await rounded(f.src, fw, fh, 0.14, C.branco, f.pos), x, y, w: fw, h: fh, ...R(i + 1) });
          if (f.tag) {
            sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + 0.12, y: y + 0.12, w: Math.min(fw - 0.24, 0.18 + f.tag.length * 0.085), h: 0.3, rectRadius: 0.06, fill: { color: f.alerta ? C.grafite : C.laranjaEsc }, line: { type: "none" }, ...R(i + 1) });
            sl.addText(f.tag.toUpperCase(), o({}, { x: x + 0.12, y: y + 0.12, w: Math.min(fw - 0.24, 0.18 + f.tag.length * 0.085), h: 0.3, fontFace: F.body, fontSize: 8.5, bold: true, color: C.branco, align: "center", valign: "middle", margin: 0, charSpacing: 1, ...R(i + 1) }));
          }
          if (f.marca) { // círculo de destaque sobre o frame (coordenadas relativas)
            const [mx, my, mw, mh] = f.marca;
            sl.addShape(pres.shapes.OVAL, { x: x + mx * fw, y: y + my * fh, w: mw * fw, h: mh * fh, fill: { type: "none" }, line: { color: C.laranja, width: 2.5 }, ...R(i + 1) });
          }
          if (f.tc) sl.addText(f.tc, o(T.small, { x, y: y + fh + 0.08, w: fw, h: 0.22, fontSize: 9.5, bold: true, color: C.laranjaEsc, ...R(i + 1) }));
          sl.addText(f.label || "", o({}, { x, y: y + fh + 0.32, w: fw, h: 0.5, fontFace: F.head, fontSize: 11.5, bold: true, color: C.grafite, margin: 0, valign: "top", ...R(i + 1) }));
        }
        if (s.legenda) sl.addText(runs(s.legenda), o(T.body, { x: M, y: H - 1.25, w: W - 2 * M - 1, h: 0.55, fontSize: 14, color: C.muted }));
        if (s.fonte) fonte(s.fonte, M, H - 0.8, W - 2 * M - 1);
        break;
      }
      case "caso": { // estudo de caso
        eyebrow(s.eyebrow || "Estudo de caso", 0.98);
        title(s.title, 1.28, W - 2 * M);
        const hasImg = !!s.image, cw = hasImg ? 8.2 : W - 2 * M, bw = (cw - 0.25) / 2, bh = 1.95;
        const blocks = [["Contexto", s.contexto, "FiMapPin"], ["Desafio", s.desafio, "FiAlertTriangle"], ["Solução", s.solucao, "FiZap"], ["Resultado", s.resultado, "FiCheckCircle"]];
        for (let i = 0; i < 4; i++) {
          const [lab, txt, ic] = blocks[i]; const x = M + (i % 2) * (bw + 0.25), y = 2.3 + Math.floor(i / 2) * (bh + 0.22);
          sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: bw, h: bh, rectRadius: 0.1, fill: { color: i === 3 ? C.creme : C.cinza }, line: { type: "none" }, ...R(i + 1) });
          sl.addImage({ path: await icon(ic), x: x + 0.25, y: y + 0.25, w: 0.3, h: 0.3, ...R(i + 1) });
          sl.addText(lab.toUpperCase(), o(T.eyebrow, { x: x + 0.68, y: y + 0.27, w: 3, h: 0.26, color: C.grafite, ...R(i + 1) }));
          sl.addText(runs(txt || ""), o(T.body, { x: x + 0.25, y: y + 0.7, w: bw - 0.5, h: bh - 0.85, fontSize: 13.5, ...R(i + 1) }));
        }
        if (hasImg) {
          const iw = 3.45, ih = 4.12;
          if (s.image.phone) { const pw = 2.0; const g = phoneGeom(W - M - pw - 0.65, 2.25, pw); sl.addImage({ path: await phone(s.image.src, pw, C.branco, s.image.pos), ...g.img }); }
          else sl.addImage({ path: await rounded(s.image.src, iw, ih, 0.16, C.branco, s.image.pos), x: W - M - iw, y: 2.3, w: iw, h: ih });
          if (s.image.caption) sl.addText(s.image.caption, o(T.small, { x: W - M - iw, y: 6.5, w: iw, h: 0.3, fontSize: 9.5, align: "right" }));
        }
        break;
      }
      case "lista": { // erros comuns / boas práticas
        head();
        const n = s.items.length, ok = s.tom === "certo", y0 = 2.45, rh = Math.min(0.95, 4.2 / n);
        const two = n > 4; const cols = two ? 2 : 1, per = Math.ceil(n / cols), cw = (W - 2 * M - (cols - 1) * 0.4) / cols, rh2 = two ? Math.min(1.25, 4.2 / per) : rh;
        for (let i = 0; i < n; i++) {
          const it = s.items[i], c = Math.floor(i / per), r = i % per, x = M + c * (cw + 0.4), y = y0 + r * rh2;
          sl.addShape(pres.shapes.OVAL, { x, y: y + 0.05, w: 0.46, h: 0.46, fill: { color: ok ? C.laranja : C.grafite }, line: { type: "none" }, ...R(i + 1) });
          sl.addImage({ path: await icon(ok ? "FiCheck" : "FiX", C.branco), x: x + 0.11, y: y + 0.16, w: 0.24, h: 0.24, ...R(i + 1) });
          sl.addText([{ text: it.titulo + (it.texto ? "\n" : ""), options: { bold: true, fontFace: F.head, fontSize: 15.5, color: C.grafite } }, ...(it.texto ? runs(it.texto, { fontSize: 13, color: C.muted }) : [])], o(T.body, { x: x + 0.7, y, w: cw - 0.8, h: rh2 - 0.1, ...R(i + 1) }));
        }
        break;
      }
      case "material": { // aprofunde: capa + página + texto
        eyebrow(s.eyebrow || "Aprofunde seu conhecimento", 0.98);
        title(s.title, 1.28, 7.4);
        const dy = tLines(s.title, 7.4) > 1 ? 0.45 : 0, du = dy * 0.25;
        const cw = 2.3, ch = cw * 1.414;
        sl.addImage({ path: await doc(s.capa, cw, ch), ...docGeom(W - M - cw - (s.pagina ? 2.35 : 0.2), 2.25, cw, ch) });
        if (s.pagina) {
          const pw2 = 2.15, ph2 = pw2 * 1.414;
          sl.addImage({ path: await doc(s.pagina, pw2, ph2), ...docGeom(W - M - pw2, 2.75, pw2, ph2) });
          sl.addText(s.paginaRotulo || "", o(T.small, { x: W - M - pw2, y: 2.75 + ph2 + 0.15, w: pw2, h: 0.3, fontSize: 9.5, align: "center" }));
        }
        const badgeCol = { "INCLUSO NO CURSO": C.laranjaEsc, "BÔNUS DO CURSO": C.laranjaEsc, "GRATUITO": C.grafite, "VENDIDO À PARTE": C.muted, "EM DESENVOLVIMENTO": C.muted }[s.selo] || C.muted;
        if (s.selo) {
          sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: 2.35 + dy, w: 0.3 + s.selo.length * 0.105, h: 0.36, rectRadius: 0.08, fill: { color: badgeCol }, line: { type: "none" } });
          sl.addText(s.selo, o({}, { x: M, y: 2.35 + dy, w: 0.3 + s.selo.length * 0.105, h: 0.36, fontFace: F.body, fontSize: 9.5, bold: true, color: C.branco, align: "center", valign: "middle", margin: 0, charSpacing: 1 }));
        }
        sl.addText([{ text: s.nome + "\n", options: { fontFace: F.head, fontSize: 20, bold: true, color: C.grafite } }, { text: s.onde || "", options: { fontSize: 13, color: C.laranja, bold: true } }], o(T.body, { x: M, y: 2.9 + dy, w: 6.9, h: 0.95 }));
        sl.addText(runs(s.resumo || ""), o(T.body, { x: M, y: 3.95 + dy, w: 6.9, h: 1.3 - dy + du, fontSize: 15 }));
        if (s.uso) {
          sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: 5.35 + du, w: 6.9, h: 0.95, rectRadius: 0.1, fill: { color: C.cinza }, line: { type: "none" } });
          sl.addImage({ path: await icon("FiClock"), x: M + 0.22, y: 5.62 + du, w: 0.36, h: 0.36 });
          sl.addText(runs(s.uso), o(T.body, { x: M + 0.75, y: 5.43 + du, w: 6.0, h: 0.8, fontSize: 13, valign: "middle" }));
        }
        if (s.link) sl.addText([{ text: s.link.replace("https://", ""), options: { hyperlink: { url: s.link }, color: C.laranjaEsc } }], o(T.small, { x: M, y: 6.45 + du, w: 6.9, h: 0.3, fontSize: 10.5 }));
        break;
      }
      case "pagina": { // página real do PDF com ampliação
        eyebrow(s.eyebrow || "Da teoria à prática", 0.98);
        title(s.title, 1.28, W - 2 * M);
        const pw = 3.3, ph = pw * 1.414;
        sl.addImage({ path: await doc(s.pagina, pw, ph), ...docGeom(M + 0.1, 2.15, pw, ph * 0.98) });
        const [rx, ry, rw, rh] = s.zoom;
        sl.addShape(pres.shapes.RECTANGLE, { x: M + 0.1 + rx * pw, y: 2.15 + ry * ph, w: rw * pw, h: rh * ph, fill: { type: "none" }, line: { color: C.laranja, width: 2.25 } });
        const zw = 5.0, zh = zw * (rh * ph) / (rw * pw);
        const zh2 = Math.min(zh, 3.0), zw2 = zh2 < zh ? zw * zh2 / zh : zw;
        sl.addImage({ path: await crop(s.pagina, s.zoom, zw2, zh2), x: M + pw + 0.9, y: 2.15, w: zw2, h: zh2 });
        sl.addText(runs(s.texto || ""), o(T.body, { x: M + pw + 0.9, y: 2.3 + zh2, w: W - M - (M + pw + 0.9), h: 1.6, fontSize: 15 }));
        if (s.rodape) fonte(s.rodape, M + pw + 0.9, H - 1.0, 7);
        break;
      }
      case "artigos": {
        head();
        const n = s.items.length, gap = 0.3, cw = (W - 2 * M - gap * (n - 1)) / n;
        for (let i = 0; i < n; i++) {
          const a = s.items[i], x = M + i * (cw + gap), y = 2.55;
          sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: cw, h: 3.8, rectRadius: 0.12, fill: { color: C.cinza }, line: { type: "none" } });
          sl.addImage({ path: await icon("FiFileText"), x: x + 0.3, y: y + 0.3, w: 0.36, h: 0.36 });
          sl.addText("ARTIGO NO SITE", o(T.eyebrow, { x: x + 0.78, y: y + 0.36, w: 2.5, h: 0.25, color: C.muted }));
          sl.addText(a.titulo, o({}, { x: x + 0.3, y: y + 0.85, w: cw - 0.6, h: 1.0, fontFace: F.head, fontSize: 16, bold: true, color: C.grafite, margin: 0, valign: "top" }));
          sl.addText(runs(a.resumo || ""), o(T.body, { x: x + 0.3, y: y + 1.9, w: cw - 1.55, h: 1.55, fontSize: 12, color: C.muted }));
          sl.addImage({ path: await qr(a.url), x: x + cw - 1.15, y: y + 2.55, w: 0.9, h: 0.9, hyperlink: { url: a.url, tooltip: a.titulo } });
          sl.addText([{ text: "Abrir artigo", options: { hyperlink: { url: a.url }, color: C.laranjaEsc, bold: true } }], o(T.small, { x: x + 0.3, y: y + 3.2, w: 1.8, h: 0.3, fontSize: 11 }));
        }
        if (s.nota) fonte(s.nota, M, 6.5, W - 2 * M);
        break;
      }
      case "exercicio": {
        eyebrow(s.eyebrow || "Exercício prático", 0.98);
        title(s.title, 1.28, 8);
        sl.addText(lines(s.passos.map((p, i) => `**${String(i + 1).padStart(2, "0")}**   ${p}`), { fontSize: 16 }, 14), o(T.body, { x: M, y: 2.45, w: 7.6, h: 3.6 }));
        const bx = 9.05, bw = W - M - bx;
        sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: bx, y: 2.4, w: bw, h: 3.85, rectRadius: 0.12, fill: { color: C.terracota }, line: { type: "none" } });
        sl.addImage({ path: await icon(s.icon || "FiEdit3", C.branco), x: bx + 0.35, y: 2.75, w: 0.5, h: 0.5 });
        sl.addText([{ text: "ENTREGA\n", options: { fontSize: 10, bold: true, charSpacing: 2 } }, ...runs(s.entrega || "", { fontSize: 15 })], o(T.body, { x: bx + 0.35, y: 3.45, w: bw - 0.7, h: 1.55, color: C.branco }));
        if (s.material) sl.addText([{ text: "USE\n", options: { fontSize: 10, bold: true, charSpacing: 2 } }, { text: s.material, options: { fontSize: 13 } }], o(T.body, { x: bx + 0.35, y: 5.05, w: bw - 0.7, h: 1.05, color: C.branco }));
        break;
      }
      case "resumo": {
        head();
        const n = s.items.length, cols = n > 4 ? 3 : 2, rows = Math.ceil(n / cols), gap = 0.25, cw = (W - 2 * M - gap * (cols - 1)) / cols, rh = Math.min(1.85, (4.35 - gap * (rows - 1)) / rows);
        for (const [i, it] of s.items.entries()) {
          const x = M + (i % cols) * (cw + gap), y = 2.45 + Math.floor(i / cols) * (rh + gap);
          sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: cw, h: rh, rectRadius: 0.1, fill: { color: C.cinza }, line: { type: "none" } });
          sl.addText(String(i + 1).padStart(2, "0"), o({}, { x: x + 0.3, y: y + 0.25, w: 0.8, h: 0.45, fontFace: F.head, fontSize: 18, bold: true, color: C.laranja, margin: 0 }));
          sl.addText(runs(it), o(T.body, { x: x + 1.05, y: y + 0.22, w: cw - 1.3, h: rh - 0.4, fontSize: 15 }));
        }
        break;
      }
      case "numeros": { // destaques numéricos
        head();
        const n = s.items.length, gap = 0.3, cw = (W - 2 * M - gap * (n - 1)) / n;
        for (const [i, it] of s.items.entries()) {
          const x = M + i * (cw + gap), y = 2.8;
          sl.addText(it.valor, o({}, { x, y, w: cw, h: 1.3, fontFace: F.head, fontSize: it.valor.length > 6 ? 44 : 60, bold: true, color: C.laranja, margin: 0, valign: "bottom", ...R(i + 1) }));
          sl.addText(runs(it.texto), o(T.body, { x, y: y + 1.45, w: cw - 0.2, h: 1.5, fontSize: 15, ...R(i + 1) }));
        }
        if (s.nota) fonte(s.nota, M, 6.45, W - 2 * M);
        break;
      }
      case "tabela": {
        head();
        const rows = [s.cabecalho.map(c => ({ text: c, options: { bold: true, color: C.branco, fill: { color: C.laranjaEsc }, fontFace: F.body, fontSize: 13 } }))]
          .concat(s.linhas.map((l, i) => l.map((c, j) => ({ text: c, options: { color: C.grafite, fill: { color: i % 2 ? C.branco : C.cinza }, fontFace: F.body, fontSize: 13, bold: j === 0 } }))));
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
          sl.addShape(pres.shapes.OVAL, { x: x - 0.17, y: y - 0.17, w: 0.34, h: 0.34, fill: { color: hl ? C.laranja : C.branco }, line: { color: C.laranja, width: 2 }, ...R(i + 1) });
          const tw = Math.min(2.0, (x1 - x0) / (n - 1) - 0.05);
          // nas pontas a caixa encolhe até a margem (não invade a vizinha nem passa da borda)
          const lft = Math.max(M, x - tw / 2), rgt = Math.min(W - M, x + tw / 2), tx = lft, tww = rgt - lft;
          const al = lft > x - tw / 2 + 0.01 ? "left" : rgt < x + tw / 2 - 0.01 ? "right" : "center";
          sl.addText(it.titulo, o({}, { x: tx, y: y - 1.0, w: tww, h: 0.7, fontFace: F.head, fontSize: 13, bold: true, color: hl ? C.laranja : C.grafite, align: al, valign: "bottom", margin: 0, ...R(i + 1) }));
          if (it.texto) sl.addText(runs(it.texto), o(T.small, { x: tx, y: y + 0.35, w: tww, h: 1.0, fontSize: n > 6 ? 10 : 11, align: al, ...R(i + 1) }));
        }
        if (s.legenda) sl.addText(runs(s.legenda), o(T.body, { x: M, y: 5.35, w: W - 2 * M, h: 0.9, fontSize: 16 }));
        break;
      }
      case "citacao": {
        sl.addText("“", o({}, { x: M - 0.1, y: 0.95, w: 1.5, h: 1.5, fontFace: F.head, fontSize: 120, bold: true, color: C.laranja, margin: 0 }));
        sl.addText(runs(s.text), o(T.title, { x: M + 0.9, y: 2.0, w: W - 2 * M - 1.8, h: 2.9, fontSize: s.size || 38, valign: "middle" }));
        if (s.autor) sl.addText(s.autor, o(T.small, { x: M + 0.9, y: 5.1, w: 8, h: 0.4, fontSize: 13 }));
        break;
      }
      case "galeria": { // grade de fotos reais com legenda curta
        head();
        const n = s.items.length, gap = 0.2, fw = Math.min(1.9, (W - 2 * M - gap * (n - 1)) / n), fh = fw * 1.7;
        const total = n * fw + (n - 1) * gap, x0 = M + (W - 2 * M - total) / 2, y = 2.35;
        for (let i = 0; i < n; i++) {
          const it = s.items[i], x = x0 + i * (fw + gap);
          sl.addImage({ path: await rounded(it.src, fw, fh, 0.14, C.branco, it.pos), x, y, w: fw, h: fh, ...R(i + 1) });
          sl.addText(it.label, o({}, { x, y: y + fh + 0.1, w: fw, h: 0.55, fontFace: F.head, fontSize: 11.5, bold: true, color: C.grafite, margin: 0, valign: "top", ...R(i + 1) }));
        }
        if (s.legenda) sl.addText(runs(s.legenda), o(T.body, { x: M, y: H - 1.15, w: W - 2 * M, h: 0.5, fontSize: 14, color: C.muted }));
        break;
      }
      case "paleta": { // identidade: cores com código e uso
        head();
        const n = s.items.length, gap = 0.25, cw = (W - 2 * M - gap * (n - 1)) / n, y = 2.45;
        for (const [i, it] of s.items.entries()) {
          const x = M + i * (cw + gap);
          sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: cw, h: 2.0, rectRadius: 0.12, fill: { color: it.cor }, line: it.cor === C.branco ? { color: C.linha, width: 1 } : { type: "none" }, ...R(i + 1) });
          sl.addText(it.nome, o({}, { x, y: y + 2.2, w: cw, h: 0.4, fontFace: F.head, fontSize: 15, bold: true, color: C.grafite, margin: 0, ...R(i + 1) }));
          sl.addText("#" + it.cor, o(T.small, { x, y: y + 2.6, w: cw, h: 0.3, fontSize: 11, bold: true, ...R(i + 1) }));
          sl.addText(runs(it.uso), o(T.small, { x, y: y + 2.95, w: cw - 0.05, h: 1.1, fontSize: 11, color: C.grafite, ...R(i + 1) }));
        }
        if (s.nota) fonte(s.nota, M, 6.55, W - 2 * M);
        break;
      }
      case "tipografia": { // identidade: escala tipográfica
        head();
        let y = 2.4;
        for (const [i, it] of s.items.entries()) {
          sl.addText(it.rotulo, o(T.small, { x: M, y: y + 0.08, w: 2.6, h: 0.5, fontSize: 11, bold: true, ...R(i + 1) }));
          sl.addText(it.exemplo, o({}, { x: M + 2.8, y, w: W - 2 * M - 2.8, h: it.h || 0.75, fontFace: it.fonte === "body" ? F.body : F.head, fontSize: it.tamanho, bold: !!it.bold, color: it.laranja ? C.laranja : C.grafite, margin: 0, valign: "top", charSpacing: it.charSpacing || 0, ...R(i + 1) }));
          y += (it.h || 0.75) + 0.12;
        }
        break;
      }
      case "encerramento": {
        sl.addImage({ path: wm.path, x: M, y: 0.5, w: 0.34 * wm.ratio, h: 0.34 });
        sl.addText((s.eyebrow || "Próxima aula").toUpperCase(), o(T.eyebrow, { x: M, y: 2.0, w: 6, h: 0.3, fontSize: 12 }));
        sl.addText(runs(s.title), o({}, { x: M - 0.04, y: 2.45, w: 10.5, h: 2.2, fontFace: F.head, fontSize: s.size || 60, bold: true, color: C.grafite, margin: 0, valign: "top", lineSpacingMultiple: 0.92 }));
        if (s.sub) sl.addText(runs(s.sub), o(T.body, { x: M, y: 4.85, w: 9, h: 0.9, fontSize: 18, color: C.muted }));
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
module.exports = { build, duracao, segundos };
