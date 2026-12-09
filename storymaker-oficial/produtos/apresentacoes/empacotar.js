// Monta a pasta "STORYMAKER OFICIAL — APRESENTAÇÕES DO CURSO" a partir dos módulos de aula.
// Uso: NODE_PATH=<node_modules> SM_ASSETS=<assets> node empacotar.js [ids...]
//   sem ids: template-mestre, aula-01..06, bonus-01 (os que existirem)
// Para cada aula: PPTX (com transições e revelação progressiva), PDF, roteiro de gravação (MD + PDF), texto da aula (MD + PDF),
// vídeos e frames usados, lista de materiais e links. Gera também matriz.json para a planilha.
const fs = require("fs");
const path = require("path");
const { execFileSync } = require("child_process");
const { build, duracao, videoDe } = require("./build.js");

const HERE = __dirname;
const ASSETS = process.env.SM_ASSETS || path.join(HERE, "assets");
const ROOT = path.resolve(HERE, "../../STORYMAKER OFICIAL — APRESENTAÇÕES DO CURSO");
const SKILL = process.env.PPTX_SKILL || (() => { try { return execFileSync("bash", ["-c", "ls -d /root/.claude/skills/synced/*/pptx | head -1"]).toString().trim(); } catch { return ""; } })();
const DIRS = {
  "00": "00 — Identidade visual e template mestre", bonus: "BÔNUS", demais: "07 — Demais aulas",
  materiais: "Materiais complementares", exemplos: "Exemplos audiovisuais", roteiros: "Roteiros de gravação", pdfs: "Apresentações em PDF", tp: "Textos para o teleprompter (aula por aula)",
};
// nomes genéricos para as cópias das fotos (o nome do arquivo original pode trazer cliente ou evento)
const GENERICO = {
  "palestra-lilian-geraldini": "palestra-evento-corporativo", "casamento-carol-sampaio": "casamento", "corrida-esg-chelso": "corrida-de-rua",
  "cide-2026": "congresso-de-dois-dias", "workshop-karla-corrente": "workshop-2", "apex-brasil": "evento-nacional", "pedalapira-2026": "passeio-ciclistico",
  "ct-piraolimpica-2025": "evento-esportivo", "best-seller": "bastidores-de-cobertura", "artesa-flor-cachepo": "pequeno-negocio-kokedama",
  "lancamento-livro": "lancamento-de-livro", "case-salao": "salao-de-beleza", "comida-na-rua": "circuito-gastronomico", "workshop-construcao-civil": "workshop",
  "clinica-sp": "clinica", "expo-esg": "feira", "dia-das-criancas": "evento-infantil-2", "hotel-fazenda": "hotel-fazenda", "cruzeiro": "cruzeiro", "fundador": "fundador-docme",
};
const nomeCopia = (base) => { const [n, e] = [base.replace(/\.[^.]+$/, ""), path.extname(base)]; return (GENERICO[n] || n) + e; };
const limpa = (t) => String(t || "").replace(/==|\*\*/g, "").replace(/\n/g, " ").trim();
const mk = (p) => (fs.mkdirSync(p, { recursive: true }), p);
const seg = (t) => { // "40 s", "1 min", "1 min 30 s", "2 min 30"
  if (!t) return 0; let s = 0; const m = /(\d+)\s*min/.exec(t), k = /(\d+)\s*s\b/.exec(t), r = /min\s*(\d+)(?!\s*s)/.exec(t);
  if (m) s += 60 * +m[1]; if (k) s += +k[1]; else if (r) s += +r[1]; return s;
};
const fmt = (s) => `${Math.floor(s / 60)} min ${String(s % 60).padStart(2, "0")} s`;
const esc = (t) => String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const LAB = [["tempo", "Tempo"], ["introduzir", "Como introduzir"], ["explicar", "O que explicar"], ["exemplos", "Exemplos"], ["experiencia", "Experiência real"], ["reforcar", "Reforce"], ["acao", "Ação na gravação"], ["pergunta", "Pergunta ao aluno"], ["transicao", "Transição"], ["cuidado", "Cuidado"]];

function slideTitulo(s) {
  return limpa(s.title || s.text || s.nome || (s.type === "capa" ? "Capa" : s.type));
}
function midia(s) { // o que aparece na tela, para o roteiro
  const out = [];
  if (s.video) out.push(`Vídeo embutido: ${s.video}.mp4${s.fonte ? ` — ${s.fonte.titulo} (${s.fonte.detalhe})` : ""}`);
  else if (s.frame) out.push(`Imagem: frames/${nomeCopia(path.basename(s.frame))}${s.fonte ? ` — ${s.fonte.titulo} (${s.fonte.detalhe})` : ""}`);
  if (s.frames) out.push("Frames: " + s.frames.map(f => `${f.label || ""} ${f.tc ? "(" + f.tc + ")" : ""}`.trim()).join(" · ") + (s.fonte ? ` — ${s.fonte}` : ""));
  if (s.type === "material") out.push(`Material: ${s.nome} — ${s.onde} [${s.selo}]`);
  if (s.type === "pagina") out.push(`Página na tela: ${s.rodape || s.pagina}`);
  if (s.type === "artigos") out.push("Artigos: " + s.items.map(a => a.titulo).join(" · "));
  return out;
}
function usados(L) { // arquivos de assets usados na aula
  const set = new Set();
  const add = (p) => { if (p && typeof p === "string" && /^(img|frames|clips|covers|pages)\//.test(p)) set.add(p); };
  for (const s of L.slides) {
    add(s.frame); add(s.capa); add(s.pagina); if (s.image) add(s.image.src);
    if (s.video) { add(`clips/${s.video}.mp4`); add(`clips/${s.video}.jpg`); }
    for (const f of s.frames || []) add(f.src);
    for (const it of s.items || []) if (it && it.src) add(it.src);
    for (const col of [s.esquerda, s.direita]) for (const im of (col && col.imagens) || []) add(im.src);
  }
  return [...set].sort();
}

async function htmlParaPdf(html, out) {
  const { chromium } = require("playwright");
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.setContent(html, { waitUntil: "load" });
  await p.pdf({ path: out, format: "A4", margin: { top: "16mm", bottom: "16mm", left: "16mm", right: "16mm" }, printBackground: true });
  await b.close();
}

function roteiro(L, nome) {
  const m = L.meta; let total = 0;
  const md = [`# Roteiro de gravação — ${m.rotulo}: ${m.titulo}`, "", `Apresentação: \`${nome}.pptx\` · ${L.slides.length} slides · ${duracao(L).texto}`, "", "Método desenvolvido pela DocMe Comunicação.", ""];
  const html = [];
  L.slides.forEach((s, i) => {
    const n = s.notes || {}; total += seg(n.tempo);
    md.push(`## Slide ${i + 1} — ${slideTitulo(s)}`, "");
    const tela = midia(s); if (tela.length) md.push(...tela.map(t => `- **Na tela:** ${t}`));
    for (const [k, l] of LAB) if (n[k]) md.push(`- **${l}:** ${Array.isArray(n[k]) ? n[k].join(" · ") : n[k]}`);
    md.push("");
    html.push(`<section><h2><span>${String(i + 1).padStart(2, "0")}</span>${esc(slideTitulo(s))}</h2>${tela.map(t => `<p class="tela">Na tela: ${esc(t)}</p>`).join("")}<dl>${LAB.filter(([k]) => n[k]).map(([k, l]) => `<dt>${l}</dt><dd>${esc(Array.isArray(n[k]) ? n[k].join(" · ") : n[k])}</dd>`).join("")}</dl></section>`);
  });
  md.splice(4, 0, `Tempo somado das notas: **${fmt(total)}**`, "");
  const doc = `<!doctype html><html lang="pt-BR"><meta charset="utf-8"><style>
    body{font-family:"Public Sans",sans-serif;color:#2b2a30;font-size:10.5pt;line-height:1.45}
    h1{font-family:Poppins,sans-serif;font-size:20pt;margin:0 0 4pt}h1 b{color:#e7570c}
    .meta{color:#6e6d73;margin:0 0 14pt}
    section{break-inside:avoid;border-top:1px solid #e7e5e1;padding:8pt 0}
    h2{font-family:Poppins,sans-serif;font-size:12.5pt;margin:0 0 4pt}h2 span{color:#e7570c;margin-right:8pt}
    .tela{background:#fdf1ea;padding:4pt 8pt;border-radius:4pt;margin:4pt 0}
    dl{display:grid;grid-template-columns:120pt 1fr;gap:3pt 10pt;margin:4pt 0}dt{font-weight:700;color:#6e6d73}dd{margin:0}
    footer{color:#6e6d73;font-size:9pt;margin-top:14pt}</style>
    <h1>Roteiro de gravação · <b>${esc(m.rotulo)}</b></h1><p class="meta">${esc(m.titulo)} · ${L.slides.length} slides · ${esc(duracao(L).texto)} · tempo somado das notas: ${fmt(total)}</p>
    ${html.join("")}<footer>Método desenvolvido pela DocMe Comunicação.</footer></html>`;
  return { md: md.join("\n"), html: doc, total };
}

function materiais(L, nome) {
  const m = L.meta, lin = [`# Materiais, vídeos e links — ${m.rotulo}: ${m.titulo}`, ""];
  const mats = L.slides.filter(s => s.type === "material"), pags = L.slides.filter(s => s.type === "pagina");
  const arts = L.slides.filter(s => s.type === "artigos").flatMap(s => s.items);
  const vids = L.slides.filter(s => s.video || s.frame || s.frames);
  lin.push("## Materiais citados", "", "| Slide | Material | Onde | Situação | Link |", "|---|---|---|---|---|");
  for (const s of mats) lin.push(`| ${L.slides.indexOf(s) + 1} | ${s.nome} | ${s.onde} | ${s.selo} | ${s.link || "—"} |`);
  for (const s of pags) lin.push(`| ${L.slides.indexOf(s) + 1} | Página mostrada na tela | ${s.rodape || s.pagina} | — | — |`);
  if ((m.anexos || []).length) {
    lin.push("", "## Arquivos que vão junto com esta aula", "", "| Arquivo | Situação |", "|---|---|");
    for (const a of m.anexos) lin.push(`| \`${a.nome}\` (nesta pasta) | ${a.selo} |`);
  }
  lin.push("", "## Vídeos e frames", "", "| Slide | O que é | Arquivo e minutagem | Link do vídeo completo |", "|---|---|---|---|");
  for (const s of vids) {
    const i = L.slides.indexOf(s) + 1;
    if (s.video || s.frame) lin.push(`| ${i} | ${s.fonte ? s.fonte.titulo : limpa(s.title)} | ${s.video ? `videos/${s.video}.mp4 · ` : ""}${s.fonte ? s.fonte.detalhe : "frames/" + nomeCopia(path.basename(s.frame))} | ${(videoDe(s) || {}).url || "—"} |`);
    if (s.frames) lin.push(`| ${i} | ${limpa(s.title)} | ${s.frames.map(f => `${path.basename(f.src)} (${f.tc || "—"})`).join(", ")}${s.fonte ? " · " + s.fonte : ""} | ${(videoDe(s) || {}).url || "—"} |`);
  }
  for (const s of L.slides) if (s.image && /^frames\//.test(s.image.src)) lin.push(`| ${L.slides.indexOf(s) + 1} | ${limpa(s.title || s.text)} | ${s.image.caption || s.image.src} | ${(videoDe(s) || {}).url || "—"} |`);
  lin.push("", "## Artigos do site", "");
  for (const a of arts) lin.push(`- [${a.titulo}](${a.url})`);
  lin.push("", "## No PPTX e no PDF", "", `- \`${nome}.pptx\`: vídeos tocam dentro do slide (pasta \`videos/\` tem as cópias).`, `- \`${nome}.pdf\`: no lugar do vídeo, clique no link \"► Assistir ao vídeo\" do slide (ou use o QR code, quando houver).`, "");
  return { md: lin.join("\n"), mats, arts, vids };
}

async function empacota(id) {
  const file = path.join(HERE, "aulas", id + ".js");
  if (!fs.existsSync(file)) return null;
  delete require.cache[require.resolve(file)];
  const L = require(file), m = L.meta;
  const nome = id === "template-mestre" ? "Template mestre — Storymaker Oficial" : `${m.rotulo} — ${m.curto}`;
  const dir = mk(path.join(ROOT, id === "template-mestre" ? DIRS["00"] : m.tipo === "bonus" ? path.join(DIRS.bonus, nome) : `${m.numero} — ${m.rotulo}`));
  const pptx = path.join(dir, nome + ".pptx");
  await build(file, pptx);
  execFileSync("python3", [path.join(HERE, "animar.py"), pptx], { stdio: "inherit" });
  if (SKILL) {
    const v = execFileSync("python3", [path.join(SKILL, "scripts/office/validate.py"), pptx]).toString();
    if (!/PASSED/.test(v)) throw new Error("validação falhou: " + v);
    execFileSync("python3", [path.join(SKILL, "scripts/office/soffice.py"), "--headless", "--convert-to", "pdf", "--outdir", dir, pptx], { stdio: "ignore", timeout: 300000 });
  }
  const pdf = path.join(dir, nome + ".pdf");
  mk(path.join(ROOT, DIRS.pdfs)); if (fs.existsSync(pdf)) fs.copyFileSync(pdf, path.join(ROOT, DIRS.pdfs, nome + ".pdf"));
  const r = roteiro(L, nome);
  if (id === "template-mestre") return null; // o template não tem roteiro nem entra na matriz
  // roteiro de gravação
  const rot = path.join(dir, `Roteiro de gravação — ${nome}`);
  fs.writeFileSync(rot + ".md", r.md);
  await htmlParaPdf(r.html, rot + ".pdf");
  mk(path.join(ROOT, DIRS.roteiros));
  for (const ext of [".md", ".pdf"]) fs.copyFileSync(rot + ext, path.join(ROOT, DIRS.roteiros, path.basename(rot) + ext));
  // texto da aula: a fala completa, separada de docs/mini-curso/roteiro-das-6-aulas.md
  const tx = JSON.parse(execFileSync("python3", [path.join(HERE, "texto_aula.py"), m.tipo === "bonus" ? "bonus" : String(+m.numero)]).toString());
  const txt = path.join(dir, `Texto da aula para gravação — ${nome}`);
  fs.writeFileSync(txt + ".md", tx.md);
  await htmlParaPdf(tx.html, txt + ".pdf");
  for (const ext of [".md", ".pdf"]) fs.copyFileSync(txt + ext, path.join(ROOT, DIRS.roteiros, path.basename(txt) + ext));
  // só a fala, em texto simples, para o teleprompter (TP)
  const tpNome = `Teleprompter — ${nome}.txt`;
  fs.writeFileSync(path.join(dir, tpNome), tx.tp);
  fs.copyFileSync(path.join(dir, tpNome), path.join(mk(path.join(ROOT, DIRS.tp)), tpNome));
  // vídeos, frames e imagens usados
  const files = usados(L); // (o template também recebe as imagens que usa)
  for (const f of files) {
    const [kind, base] = f.split("/");
    const sub = kind === "clips" ? (base.endsWith(".mp4") ? "videos" : "frames") : kind === "frames" || kind === "img" ? "frames" : null;
    if (!sub) continue;
    if (kind === "img" && !GENERICO[base.replace(/\.[^.]+$/, "")]) throw new Error("imagem sem nome genérico definido: " + base);
    fs.copyFileSync(path.join(ASSETS, f), path.join(mk(path.join(dir, sub)), nomeCopia(base)));
    if (id === "template-mestre") continue;
    const ex = mk(path.join(ROOT, DIRS.exemplos, sub === "videos" ? "videos" : "frames"));
    fs.copyFileSync(path.join(ASSETS, f), path.join(ex, nomeCopia(base)));
  }
  // arquivos que acompanham a aula (ex.: a planilha da aula bônus)
  for (const a of m.anexos || []) {
    const src = path.resolve(HERE, a.arquivo);
    fs.copyFileSync(src, path.join(dir, a.nome));
    const inc = mk(path.join(ROOT, "Materiais complementares", "Incluídos no curso"));
    fs.copyFileSync(src, path.join(inc, a.nome.replace(/(\.[^.]+)$/, ` (${a.selo.toLowerCase()})$1`)));
  }
  const mt = materiais(L, nome);
  fs.writeFileSync(path.join(dir, "Materiais, vídeos e links.md"), mt.md);
  // dados para a matriz
  const obj = L.slides.find(s => s.type === "objetivos"), ex = L.slides.find(s => s.type === "exercicio");
  const ebook = mt.mats.filter(s => /e-book/i.test(s.nome));
  const check = mt.mats.filter(s => /checklist|seu evento é amanhã/i.test(s.nome));
  const outros = mt.mats.filter(s => !/e-book/i.test(s.nome) && !check.includes(s));
  return {
    id, numero: m.numero, rotulo: m.rotulo, tipo: m.tipo, titulo: m.titulo,
    objetivo: obj ? obj.items.map(limpa).join("; ") : "",
    conteudo: L.slides.filter(s => !["capa", "objetivos", "resumo", "encerramento", "artigos", "material", "exercicio"].includes(s.type)).map(slideTitulo).join(" · "),
    video: mt.vids.map(s => s.fonte ? (typeof s.fonte === "string" ? s.fonte : s.fonte.titulo) : slideTitulo(s)).join(" · "),
    minutagem: mt.vids.map(s => s.fonte && s.fonte.detalhe ? s.fonte.detalhe : (s.frames || []).map(f => f.tc).filter(Boolean).join(", ")).filter(Boolean).join(" · "),
    ebook: ebook.map(s => s.nome).filter((v, i, a) => a.indexOf(v) === i).join(" · "),
    ebookOnde: ebook.map(s => s.onde).join(" · "),
    pdf: outros.map(s => `${s.nome} [${s.selo}]`).join(" · "),
    pdfAula: `${DIRS.pdfs}/${nome}.pdf`,
    checklist: check.map(s => `${s.nome} [${s.selo}]`).join(" · "),
    artigo: mt.arts.map(a => a.titulo).join(" · "),
    exercicio: ex ? `${limpa(ex.title)} — entrega: ${limpa(ex.entrega)}` : "",
    slides: L.slides.length, duracao: fmt(r.total), duracaoMeta: m.duracao || "",
    pendencias: L.slides.flatMap((s, i) => JSON.stringify(s).match(/\[PREENCHER[^\]]*\]|a definir[^"·]*/gi) ? [`slide ${i + 1}`] : []).join(", "),
  };
}

(async () => {
  const ids = process.argv.slice(2).length ? process.argv.slice(2) : ["template-mestre", "aula-01", "aula-02", "aula-03", "aula-04", "aula-05", "aula-06", "bonus-01"];
  const res = [];
  for (const id of ids) { const r = await empacota(id); if (r) { res.push(r); console.log("ok", id, r.slides, "slides", r.duracao); } else console.log("ok (sem matriz):", id); }
  const mj = path.join(HERE, "matriz.json");
  const prev = fs.existsSync(mj) ? JSON.parse(fs.readFileSync(mj, "utf8")) : [];
  const all = prev.filter(p => !res.find(r => r.id === p.id)).concat(res).sort((a, b) => a.id.localeCompare(b.id));
  fs.writeFileSync(mj, JSON.stringify(all, null, 2));
})().catch(e => { console.error(e); process.exit(1); });
