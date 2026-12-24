// Render src/v9/<scene>.js frame by frame. usage: node render9.cjs <scene> <outdir> <start> <end> [--times a,b,c]
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const root = path.resolve(__dirname, '..');
const SC = process.argv[2];
require('esbuild').buildSync({ entryPoints: [root + '/src/v9/' + SC + '.js'], bundle: true, minify: true, format: 'iife', outfile: root + '/.v7/' + SC + '.bundle.js' });
(async () => {
  const [out, a, b, flag, list] = process.argv.slice(3); fs.mkdirSync(out, { recursive: true });
  const T = { '.html': 'text/html', '.js': 'text/javascript', '.png': 'image/png' };
  const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': T[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); }).listen(0, '127.0.0.1');
  await new Promise(r => srv.once('listening', r));
  const br = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  pg.on('console', m => { if (m.type() === 'error') console.log(m.text().slice(0, 1500)); }); pg.on('pageerror', e => console.log('ERR', e.message));
  await pg.goto(`http://127.0.0.1:${srv.address().port}/src/v9/${SC}.html`); await pg.waitForFunction('window.ready===true', null, { timeout: 60000 });
  console.log(JSON.stringify(await pg.evaluate('dbg()')));
  const jobs = flag === '--times' ? list.split(',').map(t => [+t, `t_${t}`]) : Array.from({ length: b - a }, (_, i) => [(+a + i) / 30, 'f_' + String(+a + i).padStart(4, '0')]);
  for (const [t, n] of jobs) { const f = `${out}/${n}.jpg`; if (flag !== '--times' && fs.existsSync(f)) continue; const s = Date.now();
    const u = await pg.evaluate(t => { renderAt(t); return grab(); }, t);
    fs.writeFileSync(f + '.tmp', Buffer.from(u.split(',')[1], 'base64')); fs.renameSync(f + '.tmp', f); if (flag) console.log(n, Date.now() - s, 'ms'); }
  await br.close(); srv.close();
})();
