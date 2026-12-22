// Скриншот одной страницы демо-админки lead-platform для презентации.
// Запуск (из папки с npm i playwright@1 && npx playwright install chromium):
//   for w in d_schedule d_clients d_inbox d_stats 'm_schedule=/schedule' 'm_book=/book/demo'; do
//     timeout 70 node shoot_admin.js '<raw_token>:<slug>' "$w"; done
// d_<page> = desktop 1440x900 @1.5 (страницы админки в корне: /schedule, /clients ...),
// m_<name>=<path> = mobile 400x860 @2.5. raw_token — из _issue_session (см. references/client-deck.md).
const { chromium } = require('playwright');
const [tok, slug] = process.argv[2].split(':');
const which = process.argv[3];
const BASE = process.env.LP_BASE || 'https://lead-platform.online';
const HOST = new URL(BASE).hostname;
const OUT = (process.env.OUT || __dirname + '/png') + '/';

async function ctx(browser, opts) {
  const c = await browser.newContext({ locale: 'ru-RU', ...opts });
  await c.addCookies([
    { name: 'lp_session', value: tok, domain: HOST, path: '/', httpOnly: true, secure: true, sameSite: 'Lax' },
    { name: 'lp_tenant', value: slug, domain: HOST, path: '/', secure: true, sameSite: 'Lax' }]);
  // внешние SDK (Max, Telegram, Метрика) с сервера виснут и блокируют рендер
  await c.route(/max\.ru|telegram\.org\/js|mc\.yandex/, r => r.abort());
  await c.addInitScript(() => { try { localStorage.setItem('admin_lang', 'ru'); } catch (e) {} });
  return c;
}

(async () => {
  require('fs').mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  const mobile = which.startsWith('m_');
  const [name, url] = mobile ? which.slice(2).split('=') : [which.slice(2), '/' + which.slice(2)];
  const c = await ctx(browser, mobile
    ? { viewport: { width: 400, height: 860 }, deviceScaleFactor: 2.5 }
    : { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1.5 });
  const page = await c.newPage();
  try {
    await page.goto(BASE + url, { waitUntil: 'commit', timeout: 25000 });
    await page.waitForTimeout(9000);
    const hide = page.getByText('Больше не показывать', { exact: false });
    if (await hide.count()) { await hide.first().click().catch(() => {}); await page.waitForTimeout(1200); }
    const path = `${OUT}${mobile ? 'm' : 'd'}_${name}.png`;
    await page.screenshot({ path });
    console.log('ok', path);
  } catch (e) { console.log('fail', url, e.message.slice(0, 80)); }
  await browser.close();
})();
