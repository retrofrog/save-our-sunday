// Copies the web game into desktop/app and swaps the online font for the bundled one.
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..'), out = path.join(root, 'desktop', 'app');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const link = /<link rel="stylesheet" href="https:\/\/fonts\.googleapis\.com[^>]*>/;
if (!link.test(html)) throw new Error('Font link not found in index.html');
fs.rmSync(out, { recursive: true, force: true });
fs.mkdirSync(out, { recursive: true });
const face = "<style>@font-face{font-family:Grandstander;src:url(Grandstander.woff2) format('woff2');font-weight:100 900}</style>";
fs.writeFileSync(path.join(out, 'index.html'), html.replace(link, face));
fs.cpSync(path.join(root, 'assets'), path.join(out, 'assets'), { recursive: true });
for (const f of ['Grandstander.woff2', 'OFL.txt']) fs.copyFileSync(path.join(root, 'desktop', 'fonts', f), path.join(out, f));
console.log('Prepared desktop/app');
