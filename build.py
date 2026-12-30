"""研究紹介サイトの生成。 python build.py で _site/ に出力する。本文は pages/、見た目は assets/ を直す。"""
import html, re, shutil
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / '_site'
URL = 'https://masumi-kawade-lab.github.io/'
LECTURE = 'https://masumi-kawade-lab.github.io/lecture-site/'   # 授業教材サイト
NOINDEX = True   # 旧サイトからの切り替えまでは検索結果に出さない。切り替え時に False にする
NAV = [('index', 'ホーム'), ('profile', '経歴と研究'), ('teaching', '教育活動'), ('graduate', '大学院指導'), ('contact', '連絡先'), ('en', 'English')]
PATHS = {k: f'{k}.html' for k, _ in NAV} | {'index': './', 'en': 'en/'}
esc = lambda s: html.escape(s, quote=True)

def main():
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(ROOT / 'assets', OUT / 'assets')
    shutil.copytree(ROOT / 'files', OUT / 'files')
    (OUT / '.nojekyll').touch()
    for key in PATHS:
        meta, body = (ROOT / 'pages' / f'{key}.html').read_text('utf-8').split('\n', 1)
        title, desc = re.fullmatch(r'<!-- title: (.*) \| desc: (.*) -->', meta).groups()
        en = key == 'en'
        top = '../' if en else ''
        def href(k):
            if k == 'lecture': return LECTURE
            if k.startswith(('assets/', 'files/')): return top + k
            return './' if k == key == 'en' else top + PATHS[k]
        name = 'Masumi Kawade' if en else '川出真清'
        menu = ''.join(f'<a href="{href(k)}"{" aria-current=page" if k == key else ""}{" lang=en hreflang=en" if k == "en" else ""}>{n}</a>'
                       for k, n in ([('index', '日本語'), ('en', 'English')] if en else NAV))
        robots = '<meta name="robots" content="noindex">' if NOINDEX else ''
        alt = f'<link rel="alternate" hreflang="ja" href="{URL}"><link rel="alternate" hreflang="en" href="{URL}en/">' if key in ('index', 'en') else ''
        full = title if key in ('index', 'en') else f'{title}｜川出真清'
        link = 'Course materials (in Japanese)' if en else '授業教材サイト'
        page = f'''<!DOCTYPE html>
<html lang="{'en' if en else 'ja'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{robots}
<title>{esc(full)}</title><meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(full)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{URL}{'' if key == 'index' else PATHS[key]}"><meta property="og:image" content="{URL}assets/portrait.jpg">{alt}
<link rel="icon" href="{top}assets/icon.png"><link rel="stylesheet" href="{top}assets/style.css"><link rel="stylesheet" href="{top}assets/home.css"></head>
<body><a class="skip" href="#main">{'Skip to content' if en else '本文へ'}</a>
<header class="site"><div class="wrap"><a class="name" href="{href('index')}">{name}</a><nav aria-label="{'Site' if en else 'サイト内'}">{menu}</nav></div></header>
<main id="main">{re.sub(r'{{([^{}]+)}}', lambda m: esc(href(m[1])), body)}</main>
<footer><div class="wrap"><p>{name}　<a href="{LECTURE}">{link}</a></p></div></footer></body></html>'''
        out = OUT / ('en/index.html' if en else f'{key}.html')
        out.parent.mkdir(exist_ok=True)
        out.write_text(re.sub(r'<a href="(https?://[^"]*)">', r'<a href="\1" target="_blank" rel="noopener">', page), 'utf-8')
    print(len(PATHS), 'ページを', OUT, 'に出力')

if __name__ == '__main__': main()
