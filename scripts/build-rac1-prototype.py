"""Build the RAC1 concept prototype from the design source files.

Usage: python3 scripts/build-rac1-prototype.py <folder with *.dc.html> public/prototypes/rac1
Each page carries its desktop and mobile design; a small runtime (rac1.js) renders the
right one for the screen width and keeps the interactions of the design files.
"""
import json, re, sys, pathlib

src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
PAGES = {  # output file: (desktop source, mobile source, title)
    'index.html': ('Main', 'M-Portada', 'Portada'),
    'directe.html': ('Directe', 'M-Directe', 'Directe'),
    'noticia.html': ('Noticia', 'M-Noticia', 'Notícia'),
    'perfil.html': ('Perfil', 'M-Perfil', 'El meu RAC1'),
}
LINKS = {}
for page, (d, m, _) in PAGES.items():
    LINKS[d + '.dc.html'] = page
    LINKS[m + '.dc.html'] = page

def part(name):
    s = (src / f'{name}.dc.html').read_text()
    helmet = re.search(r'<helmet>(.*?)</helmet>', s, re.S).group(1)
    body = re.search(r'</helmet>(.*?)</x-dc>', s, re.S).group(1)
    for k, v in LINKS.items():
        body = body.replace(f'href="{k}"', f'href="{v}"')
    # Accessibility fixes on top of the design files: the mobile scroller takes keyboard focus,
    # and faded future moments keep readable contrast.
    # The original RAC1 logo, on the black header
    body = body.replace('aria-label="RAC1, portada">RAC1</a>', 'aria-label="RAC1, portada"><img src="logo-rac1.png" alt="" width="48" height="48"></a>')
    body = body.replace('<div class="cov">', '<div class="cov" tabindex="0">')
    body = body.replace('<span class="num" style="display:block;padding-top:8px">fins a les 12</span></span>', '<span class="num" style="display:block;padding-top:8px;opacity:1">fins a les 12</span></span>')
    body = re.sub(r'<span style="flex:([\d.]+) 1 0;opacity:\.3">(<svg)', r'<span style="flex:\1 1 0"><svg style="opacity:.3"', body)
    logic = re.search(r'<script type="text/x-dc" data-dc-script[^>]*>(.*?)</script>', s, re.S).group(1)
    logic = logic.replace("{ pick: go(n), o: n === i ? '1' : '.6' }", "{ pick: go(n), o: '1' }").replace("n === i ? '1' : '.55'", "n === i ? '1' : '.75'").replace("n === i ? '1' : '.6'", "n === i ? '1' : '.75'")
    return helmet, body, logic

FONTS = """<style>
@font-face{font-family:Archivo;src:url(fonts/archivo.woff2) format('woff2');font-weight:100 900;font-stretch:62% 125%;font-display:swap}
@font-face{font-family:'Source Serif 4';src:url(fonts/source-serif-4.woff2) format('woff2');font-weight:200 900;font-display:swap}
</style>"""

NOTE = """<aside class="proto-note" aria-label="About this prototype">
  <p><b>Concept prototype by Joan Martí Díez,</b> not commissioned or reviewed by RAC1 or Grupo Godó. It plays a weekday morning at 9.50 with invented stories and voices; the schedule is the real one.</p>
  <p class="proto-now" data-now hidden></p>
  <a href="/work/rac1/">Back to the case study</a>
</aside>"""

NOTE_CSS = """<style>
.proto-note{display:flex;flex-wrap:wrap;align-items:center;gap:4px 20px;padding:16px 24px 96px;background:#151417;color:#c9c6cc;font:13px/1.45 Archivo,Arial,sans-serif}
.proto-note p{margin:0;flex:1 1 420px}
.proto-note .proto-now{flex:0 1 auto;font-weight:600}
.proto-note .proto-now i{display:inline-block;width:8px;height:8px;margin-right:8px;border-radius:50%;background:#ff4d55;vertical-align:1px}
.proto-note a{color:#fff;font-weight:600;text-decoration:underline;text-underline-offset:3px;min-height:44px;display:inline-flex;align-items:center}
.proto-note a:focus-visible{outline:3px solid #fff;outline-offset:2px}
.proto-note b{color:#fff}
@media (max-width:899px){.proto-note{padding:16px 16px 120px}}
:root .top{background:#000;color:#fff;border-bottom-color:#000}
:root .top nav a{color:#fff}
:root .top .logo{display:flex;align-items:center;line-height:0}
:root .top .logo img{display:block;width:48px;height:48px}
@media (max-width:899px){:root .top .logo img{width:40px;height:40px}}
:root .top nav a:hover{color:#fff;text-decoration:underline;text-underline-offset:6px}
:root .top .ico{background:#26252a;color:#fff}
:root .top .pill{color:#fff;border-color:#fff}
:root .top .pill:hover{background:#fff;color:#000;border-color:#fff}
:root .top a:focus-visible,:root .top button:focus-visible{outline:3px solid #fff;outline-offset:2px}
.visually-hidden{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
</style>"""

for page, (d, m, title) in PAGES.items():
    dh, db, dl = part(d)
    mh, mb, ml = part(m)
    html = f"""<!doctype html>
<html lang="ca">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{title} · RAC1, concept prototype</title>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..125,400..900&family=Source+Serif+4:opsz,wght@8..60,400..700&display=swap">
{NOTE_CSS}
</head>
<body>
<div id="app"></div>
{NOTE}
<template id="d-helmet">{dh}</template>
<template id="d-body">{db}</template>
<template id="m-helmet">{mh}</template>
<template id="m-body">{mb}</template>
<script src="rac1.js"></script>
<script>
RAC1.mount({{
  d: function (DCLogic) {{ {dl}
    return Component; }},
  m: function (DCLogic) {{ {ml}
    return Component; }}
}});
</script>
</body>
</html>
"""
    (out / page).write_text(html)
    print(page, len(html) // 1024, 'KB')
