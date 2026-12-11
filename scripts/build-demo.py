"""Bundle the built Astro site (dist/) into one self-contained HTML page with
in-page navigation, for a shareable live preview. Run after `npm run build`."""
import base64, json, pathlib, re, sys

dist = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'dist')
out = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else 'demo/index.html')

def route_of(p):
    rel = p.relative_to(dist).as_posix()
    if rel == 'index.html': return '/'
    if rel == '404.html': return None
    return '/' + rel[:-len('index.html')]

css, routes, chrome = [], {}, None
IMGS = {}
for f in sorted(dist.glob('_astro/*.css')):
    css.append(f.read_text())
for p in sorted(dist.rglob('index.html')):
    r = route_of(p)
    if r is None or r.startswith('/prototypes/'): continue
    html = p.read_text()
    for s in re.findall(r'<style[^>]*>(.*?)</style>', html, re.S):
        if s not in css: css.append(s)
    title = re.search(r'<title>(.*?)</title>', html, re.S).group(1)
    main = re.search(r'<main id="main"[^>]*>(.*?)</main>', html, re.S).group(1)
    # Inline local images (the demo runs where only data: URIs are allowed).
    def inline(m):
        f = dist / m.group(2).lstrip('/')
        if not f.exists(): return m.group(0)
        mime = {'.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml'}[f.suffix]
        key = m.group(2)
        if key not in IMGS:
            IMGS[key] = f'data:{mime};base64,{base64.b64encode(f.read_bytes()).decode()}'
        return f'data-img="{key}"'
    main = re.sub(r'<a href="/projects/[^"]+"', '<a', main).replace(' loading="lazy"', '')
    # The demo viewer blocks third party frames, so YouTube iframes become a thumbnail card that opens the video.
    def yt_card(m):
        vid = m.group(1)
        return (f'<a class="video-card" href="https://youtu.be/{vid}" target="_blank" rel="noopener">'
                f'<img src="/video/{vid}.webp" alt="" /><span class="video-icon" aria-hidden="true"></span>'
                f'<span class="video-badge">YouTube ↗</span></a>')
    main = re.sub(r'<iframe src="https://www\.youtube\.com/embed/([\w-]+)"[^>]*></iframe>', yt_card, main)
    main = re.sub(r'(src)="(/(?:projects|images|visual|video)/[^"]+|/joan-marti-diez[^"]*\.webp)"', inline, main)
    header = re.search(r'(<header class="site-header.*?</header>)', html, re.S).group(1)
    footer = re.search(r'(<footer id="contact".*?</footer>)', html, re.S).group(1)
    lang = re.search(r'<html lang="([a-z]+)"', html).group(1)
    routes[r] = {'title': title, 'html': main, 'header': header, 'footer': footer, 'lang': lang}
    if r == '/':
        chrome = (header, footer)
        gscript = ''.join(re.findall(r'<script data-global>(.*?)</script>', html, re.S))

def token(r):  # bare hash token for each view
    return 'home' if r == '/' else r.strip('/').replace('/', '-')

# The demo viewer runs inside a sandboxed frame: a mailto link there replaces the page with a blank frame.
# Opening it in a new window hands it to the mail app instead and keeps the demo on screen.
def mail_new_window(h):
    return re.sub(r'<a ([^>]*?)href="mailto:', r'<a target="_blank" rel="noopener" \1href="mailto:', h)
for r in routes.values():
    for f in ('html', 'header', 'footer'):
        r[f] = mail_new_window(r[f])
chrome = [mail_new_window(c) for c in chrome]
routes_json = json.dumps(routes, ensure_ascii=False).replace('</', '<\\/')  # keep "</script>" inside route data from closing the tag
page = f'''<title>Joan Martí Díez Portfolio</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:ital,wght@0,400..900;1,400..900&display=swap" rel="stylesheet">
<style>{"".join(css)}
html {{ scroll-behavior: smooth; }}
@media (prefers-reduced-motion: no-preference) {{
  #main.enter {{ animation: viewIn 420ms cubic-bezier(.2,.7,.1,1) both; }}
  @keyframes viewIn {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
}}
</style>
<a class="skip" href="#main">Skip to content</a>
{chrome[0]}
<main id="main"></main>
{chrome[1]}
<script>{gscript}</script>
<script>
const ROUTES = {routes_json};
const IMGS = {json.dumps(IMGS)};
const TOKENS = {json.dumps({token(r): r for r in routes})};
const tokenOf = r => r === '/' ? 'home' : r.replace(/^\\/|\\/$/g, '').replace(/\\//g, '-');
const main = document.getElementById('main');
let current = null;

// Page scripts from the site, run again each time a view is shown: the statement that lights up
// word by word on scroll, and the light layers that lean toward the pointer.
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
function lit() {{
  const st = main.querySelector('.lit');
  if (!st || calm) return;
  const ws = st.querySelectorAll('.w'), r = st.getBoundingClientRect(), vh = innerHeight;
  const p = Math.min(1, Math.max(0, (vh * 0.85 - r.top) / (r.height + vh * 0.35)));
  const n = Math.round(p * ws.length);
  ws.forEach((w, i) => w.classList.toggle('on', i < n));
}}
addEventListener('scroll', lit, {{ passive: true }});
// Copy email works after the footer is swapped on each view.
document.addEventListener('click', (e) => {{
  const b = e.target.closest && e.target.closest('.copy-email');
  if (!b || b.dataset.bound) return;
  e.stopImmediatePropagation();
  const label = b.textContent;
  const done = () => {{ b.textContent = b.dataset.done; setTimeout(() => (b.textContent = label), 2400); }};
  if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(b.dataset.email).then(done, () => (b.textContent = b.dataset.email));
  else b.textContent = b.dataset.email;
}}, true);
let obs = [];
function caseTools() {{
  obs.forEach(o => o.disconnect()); obs = [];
  const folds = [...main.querySelectorAll('.prose details.fold')];
  const all = main.querySelector('.fold-all');
  if (all && folds.length) {{
    all.hidden = false;
    const sync = () => {{ const open = folds.every(d => d.open); all.textContent = open ? all.dataset.close : all.dataset.open; all.setAttribute('aria-pressed', String(open)); }};
    all.addEventListener('click', () => {{ const open = !folds.every(d => d.open); folds.forEach(d => (d.open = open)); sync(); }});
    folds.forEach(d => d.addEventListener('toggle', sync));
  }}
  const toc = main.querySelector('.toc'), pill = main.querySelector('.to-index'), end = main.querySelector('.next');
  if (toc && pill && 'IntersectionObserver' in window) {{
    let past = false, atEnd = false;
    const showPill = () => {{ pill.hidden = !(past && !atEnd); }};
    const a = new IntersectionObserver(([e]) => {{ past = !e.isIntersecting && e.boundingClientRect.top < 0; showPill(); }}); a.observe(toc); obs.push(a);
    if (end) {{ const b = new IntersectionObserver(([e]) => {{ atEnd = e.isIntersecting; showPill(); }}); b.observe(end); obs.push(b); }}
  }}
}}
function initView() {{
  caseTools();
  if (!calm && matchMedia('(pointer: fine)').matches) {{
    main.querySelectorAll('.tilt').forEach((c) => {{
      c.addEventListener('pointermove', (e) => {{
        const r = c.getBoundingClientRect(), px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
        c.style.setProperty('--ry', `${{(px - 0.5) * 12}}deg`); c.style.setProperty('--rx', `${{(0.5 - py) * 10}}deg`); c.style.setProperty('--ty', '-6px');
        c.style.setProperty('--gx', `${{px * 100}}%`); c.style.setProperty('--gy', `${{py * 100}}%`);
      }});
      c.addEventListener('pointerleave', () => {{ c.style.setProperty('--rx', '0deg'); c.style.setProperty('--ry', '0deg'); c.style.setProperty('--ty', '0px'); }});
    }});
  }}
  const st = main.querySelector('.lit');
  if (st && !calm) {{ st.classList.add('dim'); lit(); }}
  const hero = main.querySelector('.hero');
  const ls = [...main.querySelectorAll('.light i')];
  if (hero && !calm && matchMedia('(pointer: fine)').matches) {{
    hero.addEventListener('pointermove', (e) => {{
      const x = e.clientX / innerWidth - 0.5, y = e.clientY / innerHeight - 0.5;
      ls.forEach((l, i) => (l.style.translate = `${{x * (i + 1) * 30}}px ${{y * (i + 1) * 14}}px`));
    }});
  }}
}}

function show(path, anchor, push) {{
  if (!ROUTES[path]) path = '/';
  if (path !== current) {{
    current = path;
    main.innerHTML = ROUTES[path].html;
    document.querySelector('header.site-header').outerHTML = ROUTES[path].header;
    document.getElementById('contact').outerHTML = ROUTES[path].footer;
    document.documentElement.lang = ROUTES[path].lang;
    main.querySelectorAll('img[data-img]').forEach(i => {{ i.src = IMGS[i.dataset.img]; }});
    document.title = ROUTES[path].title.replace(/&amp;/g, '&');
    main.classList.remove('enter'); void main.offsetWidth; main.classList.add('enter');
    initView();
    document.querySelectorAll('.site-header nav a').forEach(a => {{
      const key = a.getAttribute('href');
      const bare = path.replace(/^\\/(de|es)\\//, '/');
      const k = key.replace(/^\\/(de|es)\\//, '/');
      a.toggleAttribute('aria-current', (k === '/about/' && bare === '/about/') || (k === '/writing/' && bare === '/writing/') || (k.endsWith('#work') && bare.startsWith('/work/')));
    }});
  }}
  const target = anchor && document.getElementById(anchor);
  if (target) {{ const d = target.closest('details'); if (d) d.open = true; target.scrollIntoView({{ block: 'start' }}); }}
  else if (!anchor) window.scrollTo(0, 0);
  if (push) {{ try {{ history.replaceState(null, '', '#' + tokenOf(path)); }} catch (e) {{}} }}
}}

document.addEventListener('click', e => {{
  const a = e.target.closest('a[href]');
  if (!a) return;
  const href = a.getAttribute('href');
  if (href.startsWith('#')) {{
    const el = document.getElementById(href.slice(1));
    if (el) {{ e.preventDefault(); const d = el.closest('details'); if (d) d.open = true; el.scrollIntoView({{ block: 'start' }}); }}
    return;
  }}
  if (!href.startsWith('/') || href.startsWith('//')) return;
  e.preventDefault();
  const [path, anchor] = href.split('#');
  show(path.endsWith('/') ? path : path + '/', anchor, true);
}});

const start = (location.hash || '').slice(1);
if (TOKENS[start]) show(TOKENS[start], null, false);
else if (start === 'work') show('/', 'work', false);
else if (start === 'de' || start === 'es') show('/' + start + '/', null, false);
else show('/', null, false);
</script>
'''
out.parent.mkdir(parents=True, exist_ok=True)
# Files the demo cannot host (the CV) are served from the live site.
page = page.replace("/joan-marti-diez-cv.pdf", "https://campecha.com/joan-marti-diez-cv.pdf")
page = page.replace('cv.pdf\\" download', 'cv.pdf\\" target=\\"_blank\\" rel=\\"noopener\\"').replace('cv.pdf" download', 'cv.pdf" target="_blank" rel="noopener"')
out.write_text(page)
print(out, len(page)//1024, 'KB', list(routes))
