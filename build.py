"""研究紹介サイトの生成。 python build.py で _site/ に出力する。本文は pages/、見た目は assets/ を直す。"""
import hashlib, html, re, shutil
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / '_site'
URL = 'https://masumi-kawade-lab.github.io/'
LECTURE = 'https://masumi-kawade-lab.github.io/lecture-site/'   # 授業教材サイト
NOINDEX = False   # True にすると検索結果に出さない（2026-12-30 に本人の了承で検索に出す設定にした）
# ページ名: (日本語のメニュー, 英語のメニュー)。日本語は pages/、英語は pages/en/ に同じ名前で置く
NAV = {'index': ('ホーム', 'Home'), 'profile': ('経歴と研究', 'Career'), 'teaching': ('教育活動', 'Teaching'),
       'graduate': ('大学院指導', 'Graduate'), 'contact': ('連絡先', 'Contact')}
esc = lambda s: html.escape(s, quote=True)

def main():
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(ROOT / 'assets', OUT / 'assets')
    shutil.copytree(ROOT / 'files', OUT / 'files')
    (OUT / '.nojekyll').touch()
    # 見た目のファイルに版の番号を付け、直した直後に古い見た目が残らないようにする
    ver = {n: hashlib.sha256((ROOT / 'assets' / n).read_bytes().replace(b'\r\n', b'\n')).hexdigest()[:8] for n in ('style.css', 'home.css')}
    for key, en in [(k, e) for e in (False, True) for k in NAV]:
        folder = 'en/' if en else ''
        meta, body = (ROOT / 'pages' / folder / f'{key}.html').read_text('utf-8').split('\n', 1)
        title, desc = re.fullmatch(r'<!-- title: (.*) \| desc: (.*) -->', meta).groups()
        top = '../' if en else ''
        def href(k):
            if k == 'lecture': return LECTURE
            if k.startswith(('assets/', 'files/')): return top + k
            return './' if k == 'index' else f'{k}.html'
        name = "Masumi Kawade's Website" if en else '川出真清 ホームページ'
        path = '' if key == 'index' else f'{key}.html'
        menu = ''.join(f'<a href="{href(k)}"{" aria-current=page" if k == key else ""}>{n[en]}</a>' for k, n in NAV.items())
        menu += f'<a href="../{path}" lang="ja" hreflang="ja">日本語</a>' if en else f'<a href="en/{path}" lang="en" hreflang="en">English</a>'
        robots = '<meta name="robots" content="noindex">' if NOINDEX else ''
        alt = f'<link rel="alternate" hreflang="ja" href="{URL}{path}"><link rel="alternate" hreflang="en" href="{URL}en/{path}">'
        full = title if key == 'index' else f'{title} | {name}' if en else f'{title}｜{name}'
        link = 'Course materials (in Japanese)' if en else '授業教材サイト'
        page = f'''<!DOCTYPE html>
<html lang="{'en' if en else 'ja'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{robots}
<title>{esc(full)}</title><meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(full)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{URL}{folder}{path}"><meta property="og:image" content="{URL}assets/portrait.jpg">{alt}
<link rel="icon" href="{top}assets/icon.png"><link rel="stylesheet" href="{top}assets/style.css?{ver["style.css"]}"><link rel="stylesheet" href="{top}assets/home.css?{ver["home.css"]}"></head>
<body><a class="skip" href="#main">{'Skip to content' if en else '本文へ'}</a>
<header class="site"><div class="wrap"><a class="name" href="{href('index')}">{name}</a><nav aria-label="{'Site' if en else 'サイト内'}">{menu}</nav></div></header>
<main id="main">{re.sub(r'{{([^{}]+)}}', lambda m: esc(href(m[1])), body)}</main>
<footer><div class="wrap"><p>{name}　<a href="{LECTURE}">{link}</a></p></div></footer></body></html>'''
        out = OUT / folder / f'{key}.html'
        out.parent.mkdir(exist_ok=True)
        out.write_text(re.sub(r'<a href="(https?://[^"]*)">', r'<a href="\1" target="_blank" rel="noopener">', page), 'utf-8')
    print(len(NAV) * 2, 'ページを', OUT, 'に出力')

if __name__ == '__main__': main()
