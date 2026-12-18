// Abre a página publicada em três telas e mede o que importa.
// Uso:  node verificar.mjs https://lp.exemplo.com.br/slug/
//
// Precisa do playwright. Se não estiver instalado no projeto, usa o da skill
// swipe-page, que já vem com o navegador baixado.
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);

const ALVO = process.argv[2];
if (!ALVO) { console.error('uso: node verificar.mjs <url-da-pagina>'); process.exit(1); }

let chromium;
for (const p of ['playwright', `${process.env.HOME}/.claude/skills/swipe-page/node_modules/playwright`]) {
  try { ({ chromium } = require(p)); break; } catch {}
}
if (!chromium) {
  console.error('playwright não encontrado. Instale uma vez:');
  console.error('  npm i playwright && npx playwright install chromium');
  console.error('Sem ele, use apenas o verificar.sh (não precisa de navegador).');
  process.exit(1);
}

const TELAS = [
  { n: 'mobile 360',  w: 360,  h: 800, m: true  },
  { n: 'mobile 414',  w: 414,  h: 896, m: true  },
  { n: 'desktop 1440', w: 1440, h: 900, m: false },
];

const b = await chromium.launch();
let reprovou = false;

for (const t of TELAS) {
  const p = await b.newPage({ viewport: { width: t.w, height: t.h }, isMobile: t.m, hasTouch: t.m });
  const falhas = [], erros = [], rastreio = new Set();
  p.on('response', r => { if (r.status() >= 400) falhas.push(`${r.status()} ${r.url().slice(0, 90)}`); });
  p.on('pageerror', e => erros.push(String(e).slice(0, 110)));
  p.on('request', r => {
    const u = r.url();
    if (/gtm|googletagmanager|analytics|facebook|pixel|tiktok/i.test(u)) { try { rastreio.add(new URL(u).host); } catch {} }
  });

  const t0 = Date.now();
  await p.goto(ALVO, { waitUntil: 'load', timeout: 60000 });
  const carga = Date.now() - t0;

  // rola a página inteira: sem isso as imagens lazy nem foram pedidas
  await p.evaluate(async () => {
    for (let y = 0; y < document.body.scrollHeight; y += 600) {
      window.scrollTo(0, y); await new Promise(r => setTimeout(r, 80));
    }
  });
  await p.waitForTimeout(3000);

  const d = await p.evaluate(() => ({
    titulo: document.title,
    altura: document.body.scrollHeight,
    imgs: document.images.length,
    quebradas: [...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.getAttribute('src')),
    ctas: [...new Set([...document.querySelectorAll('a[href]')].map(a => a.href).filter(h => /hotmart|kiwify|monetizze|checkout/i.test(h)))],
    nCtas: [...document.querySelectorAll('a[href]')].filter(a => /hotmart|kiwify|monetizze|checkout/i.test(a.href)).length,
    tags: Object.keys(window.google_tag_manager || {}).filter(k => k.includes('-')),
    lateral: document.documentElement.scrollWidth > window.innerWidth + 1,
    fixos: [...document.querySelectorAll('*')].filter(e => ['fixed', 'sticky'].includes(getComputedStyle(e).position)).map(e => e.tagName + '.' + String(e.className)).slice(0, 5),
    pequenos: [...document.querySelectorAll('a,button')].filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && (r.height < 44 || r.width < 44); }).length,
  }));

  const mal = d.quebradas.length || d.lateral || d.pequenos || falhas.length || erros.length || d.nCtas !== 2;
  if (mal) reprovou = true;

  console.log(`\n########## ${t.n} ##########`);
  console.log(`título           ${d.titulo}`);
  console.log(`carga            ${carga} ms   |   altura ${d.altura}px`);
  console.log(`imagens          ${d.imgs}, quebradas ${d.quebradas.length} ${d.quebradas.length ? JSON.stringify(d.quebradas) : ''}`);
  console.log(`botões de compra ${d.nCtas} ${d.nCtas === 2 ? '' : '<- esperado 2'}  ${d.ctas.join(' ')}`);
  console.log(`tags ativas      ${JSON.stringify(d.tags)}`);
  console.log(`hosts de rastreio ${JSON.stringify([...rastreio])}`);
  console.log(`rolagem lateral  ${d.lateral ? 'SIM, PROBLEMA' : 'não'}`);
  console.log(`fixos/sticky     ${d.fixos.length ? JSON.stringify(d.fixos) : 'nenhum'}`);
  console.log(`alvos < 44px     ${d.pequenos}`);
  console.log(`4xx              ${falhas.length ? JSON.stringify(falhas) : 'nenhum'}`);
  console.log(`erros de JS      ${erros.length ? JSON.stringify(erros) : 'nenhum'}`);
  await p.close();
}

await b.close();
console.log(reprovou ? '\nRESULTADO: reprovou, veja os itens marcados acima' : '\nRESULTADO: passou em tudo');
process.exit(reprovou ? 1 : 0);
