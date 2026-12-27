// node run.js <chromium-phone|webkit-phone|webkit-desktop|safari|ios> [download save studio canvas ...]
const fs = require('fs'), path = require('path');
(async () => {
  const [name, ...parts] = process.argv.slice(2), out = path.resolve(process.env.OUT || 'out', name + (parts.length ? '-' + parts.join('-') : '')); fs.mkdirSync(path.join(out, 'files'), { recursive: true });
  const d = await require('./drivers')(name, out);
  try { if (parts[0] === 'diag') await require('./diag')(d, out); else await require('./scenario')(d, parts, out); } finally { try { await d.close(); } catch (e) {} }
  process.exit(0);
})().catch(e => { console.error(e); process.exit(1); });
