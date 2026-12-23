import fs from 'node:fs';
import path from 'node:path';
import MarkdownIt from 'markdown-it';

const root = path.resolve('Biomedical Resource Library');
const out = path.resolve('docs');
const pages = [];
function visit(dir) {
  for (const item of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, item.name);
    if (item.isDirectory()) visit(full);
    else if (item.name.endsWith('.md')) pages.push(full);
  }
}
visit(root);
const byName = new Map();
for (const p of pages) {
  const name = path.basename(p, '.md');
  if (byName.has(name)) throw new Error(`Ambiguous page: ${name}`);
  byName.set(name, p);
}
const md = new MarkdownIt({ html: false, linkify: true, typographer: true });
const esc = s => s.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');
const slug = s => s.toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9 -]/g, '').trim().replace(/\s+/g, '-');
md.renderer.rules.heading_open = (tokens, idx, options, env, self) => {
  const title = tokens[idx + 1].content;
  tokens[idx].attrSet('id', slug(title));
  return self.renderToken(tokens, idx, options);
};
const relPage = p => path.relative(root, p).replace(/\.md$/, '.html').split(path.sep).map(encodeURIComponent).join('/');
const hrefFor = (from, to, fragment = '') => {
  const src = relPage(from).split('/'); src.pop();
  const dst = relPage(to).split('/');
  let common = 0;
  while (common < src.length && common < dst.length && src[common] === dst[common]) common++;
  return '../'.repeat(src.length - common) + dst.slice(common).join('/') + fragment;
};
const missing = new Set();
function convertWiki(text, source) {
  return text.replace(/\[\[([^\]]+)\]\]/g, (_, inner) => {
    const [rawTarget, rawLabel] = inner.replaceAll('\\|', '|').split('|');
    const [name, rawFragment] = rawTarget.split('#');
    const destination = byName.get(name.replace(/\.md$/, ''));
    if (!destination) { missing.add(`${path.relative(root, source)} -> ${name}`); return esc(rawLabel || name); }
    const fragment = rawFragment ? '#' + (rawFragment.startsWith('^') ? encodeURIComponent(rawFragment.slice(1)) : encodeURIComponent(slug(rawFragment))) : '';
    const label = (rawLabel || name).replaceAll('[', '\\[').replaceAll(']', '\\]').replaceAll('|', '\\|');
    return `[${label}](${hrefFor(source, destination, fragment)})`;
  });
}
const index = pages.find(p => path.basename(p) === '00 - Master Index.md');
const ordered = [...pages].sort((a, b) => path.relative(root, a).localeCompare(path.relative(root, b)));
const sections = new Map();
for (const p of ordered) {
  const section = path.relative(root, p).split(path.sep)[0];
  if (!sections.has(section)) sections.set(section, []);
  sections.get(section).push(p);
}
const search = [];
for (const p of ordered) {
  const source = fs.readFileSync(p, 'utf8');
  const title = source.match(/^# (.+)$/m)?.[1] || path.basename(p, '.md');
  const currentDir = path.dirname(relPage(p));
  const prefix = currentDir === '.' ? '' : '../'.repeat(currentDir.split('/').length);
  const navigation = [...sections.entries()].map(([section, files]) => {
    const label = section === path.basename(index, '.md') ? 'Home' : section.replace(/^\d+ - /, '');
    return `<details ${files.includes(p) ? 'open' : ''}><summary>${esc(label)}</summary><ul>${files.map(f => `<li><a ${f === p ? 'aria-current="page"' : ''} href="${hrefFor(p, f)}">${esc(path.basename(f, '.md').replace(/^\d+ - /, ''))}</a></li>`).join('')}</ul></details>`;
  }).join('');
  let body = md.render(convertWiki(source, p));
  body = body.replace(/<p>\^([A-Za-z0-9_-]+)<\/p>/g, '<span class="block-anchor" id="$1"></span>');
  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Curated biomedical, medical and pharmacy learning resources"><title>${esc(title)} · Biomedical Resource Library</title><link rel="stylesheet" href="${prefix}assets/style.css"></head><body><a class="skip" href="#content">Skip to content</a><header><button id="menu" aria-label="Toggle navigation" aria-controls="sidebar" aria-expanded="false">☰</button><a class="brand" href="${prefix}index.html">Biomedical Resource Library</a><input id="search" type="search" placeholder="Search notes and resources" aria-label="Search library" autocomplete="off"></header><div class="layout"><aside id="sidebar"><nav aria-label="Library pages">${navigation}</nav></aside><main id="content"><div id="results" hidden></div><article>${body}</article><footer>Curated links to original resources · <a href="${prefix}index.html">Home</a></footer></main></div><script>window.SITE_PREFIX=${JSON.stringify(prefix)}</script><script src="${prefix}assets/search.js" defer></script></body></html>`;
  const target = path.join(out, path.relative(root, p).replace(/\.md$/, '.html'));
  fs.mkdirSync(path.dirname(target), { recursive: true });
  fs.writeFileSync(target, html);
  search.push({ title, url: relPage(p), section: path.relative(root, p).split(path.sep)[0].replace(/^\d+ - /, ''), text: source.replace(/\[\[[^\]]+\]\]/g, ' ').replace(/[#*|_>`]/g, ' ').slice(0, 20000) });
}
if (missing.size) throw new Error(`Missing wiki targets:\n${[...missing].join('\n')}`);
fs.mkdirSync(path.join(out, 'assets'), { recursive: true });
fs.copyFileSync('site/style.css', path.join(out, 'assets/style.css'));
fs.copyFileSync('site/search.js', path.join(out, 'assets/search.js'));
fs.writeFileSync(path.join(out, 'assets/search-index.json'), JSON.stringify(search));
fs.copyFileSync(path.join(out, path.relative(root, index).replace(/\.md$/, '.html')), path.join(out, 'index.html'));
fs.writeFileSync(path.join(out, '.nojekyll'), '');
console.log(`Built ${pages.length} pages, ${search.length} searchable notes.`);
