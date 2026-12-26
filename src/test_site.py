"""Local QA: serves ../site and checks every page in Chromium (desktop + mobile, light + dark)."""
import asyncio, http.server, threading, functools, sys, re
from pathlib import Path
from urllib.parse import urljoin, urlparse
from playwright.async_api import async_playwright
SITE = Path(__file__).resolve().parent.parent / 'site'
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('/tmp/shots')
OUT.mkdir(parents=True, exist_ok=True)
PORT = 8765
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(SITE))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', PORT), functools.partial(Q, directory=str(SITE)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{PORT}/'
pages = [str(p.relative_to(SITE)) for p in SITE.rglob('*.html')]
problems = []
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        seen_links = set()
        for vw, vh, tag in ((1440, 900, 'd'), (390, 844, 'm')):
            for theme in ('light', 'dark'):
                ctx = await b.new_context(viewport={'width': vw, 'height': vh}, color_scheme=theme, device_scale_factor=1)
                pg = await ctx.new_page()
                errs = []
                pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                pg.on('pageerror', lambda ex: errs.append(str(ex)))
                failed = []
                pg.on('requestfailed', lambda r: failed.append(r.url))
                pg.on('response', lambda r: failed.append(f'{r.status} {r.url}') if r.status >= 400 else None)
                for p in pages:
                    await pg.goto(BASE + p, wait_until='networkidle')
                    await pg.evaluate('document.fonts.ready')
                    over = await pg.evaluate('document.documentElement.scrollWidth - window.innerWidth')
                    if over > 1: problems.append(f'{tag}/{theme} {p}: horizontal overflow {over}px')
                    t = await pg.evaluate('document.documentElement.getAttribute("data-theme")')
                    if t != theme: problems.append(f'{p}: theme {t} != {theme}')
                    broken = await pg.evaluate('[...document.images].filter(i=>i.loading!=="lazy"&&!i.complete||i.complete&&i.naturalWidth===0&&i.loading!=="lazy").map(i=>i.src)')
                    if broken: problems.append(f'{p}: broken images {broken}')
                    if theme == 'light' and tag == 'd':
                        for href in await pg.evaluate('[...document.querySelectorAll("a[href]")].map(a=>a.href)'):
                            u = urlparse(href)
                            if u.scheme in ('http', 'https') and u.netloc.startswith('127.0.0.1'):
                                seen_links.add(href.split('#')[0])
                                frag = href.split('#')[1] if '#' in href else None
                                if frag:
                                    seen_links.add(('frag', href.split('#')[0], frag))
                    name = p.replace('/', '_').replace('.html', '')
                    if p in ('index.html', 'ar/index.html', 'work/tarabut.html', 'ar/work/retail-sales.html', 'work/data-quality.html', 'ar/work/nartaqi.html'):
                        await pg.screenshot(path=str(OUT / f'{name}_{tag}_{theme}.png'), full_page=True)
                if errs: problems.append(f'{tag}/{theme} console errors: {errs[:5]}')
                if failed: problems.append(f'{tag}/{theme} failed requests: {sorted(set(failed))[:8]}')
                await ctx.close()
        # link check
        ctx = await b.new_context(); pg = await ctx.new_page()
        for l in sorted(x for x in seen_links if isinstance(x, str)):
            r = await pg.goto(l)
            if not r or r.status != 200: problems.append(f'link {l} -> {r.status if r else None}')
        for _, page, frag in [x for x in seen_links if isinstance(x, tuple)]:
            await pg.goto(page)
            if not await pg.evaluate(f'!!document.getElementById({frag!r})'): problems.append(f'missing anchor #{frag} on {page}')
        # interactions
        for p in ('index.html', 'ar/index.html'):
            await pg.goto(BASE + p)
            await pg.click('.v-run')
            await pg.wait_for_timeout(2600)
            log = await pg.inner_text('.v-log')
            states = await pg.evaluate('[...document.querySelectorAll(".v-state")].map(s=>s.textContent)')
            print(p, 'validator:', log, states)
            await pg.screenshot(path=str(OUT / f'{p.replace("/","_")}_validator_done.png'), clip={'x':0,'y':0,'width':1280,'height':720})
            await pg.click('.v-run'); await pg.wait_for_timeout(200)
            if 'R-' not in await pg.inner_text('.v-table'): problems.append('validator reset failed')
            before = await pg.evaluate('document.documentElement.dataset.theme')
            await pg.click('#theme')
            after = await pg.evaluate('document.documentElement.dataset.theme')
            if before == after: problems.append('theme toggle failed')
            await pg.reload()
            if await pg.evaluate('document.documentElement.dataset.theme') != after: problems.append('theme not persisted')
        # mobile menu + keyboard
        ctx2 = await b.new_context(viewport={'width': 390, 'height': 844}); m = await ctx2.new_page()
        await m.goto(BASE + 'ar/index.html'); await m.click('#menu')
        if not await m.is_visible('#navlinks a'): problems.append('mobile menu did not open')
        await m.click('#navlinks a >> nth=2'); await m.wait_for_timeout(300)
        if await m.is_visible('#navlinks a'): problems.append('mobile menu did not close after link')
        await m.goto(BASE + 'index.html'); await m.keyboard.press('Tab')
        if await m.evaluate('document.activeElement.className') != 'skip': problems.append('skip link not first focus')
        r = await m.goto(BASE + 'nope.html'); 
        await b.close()
    print('pages', len(pages), 'links checked', len([x for x in seen_links if isinstance(x, str)]))
    print('PROBLEMS' if problems else 'ALL CHECKS PASSED'); [print(' -', x) for x in problems]
asyncio.run(main())
srv.shutdown()
