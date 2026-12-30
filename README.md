# 研究紹介サイト

川出真清の研究紹介ページ（https://masumi-kawade-lab.github.io/ ）の元です。編集はこのリポジトリだけで行います。

- `pages/` 日本語の各ページの本文、`pages/en/` 対になる英語のページ（同じ名前。片方を直したらもう片方も直す）、`assets/` 見た目と画像、`files/` 配布ファイル
- `python build.py` で `_site/` に出力（追加のライブラリは不要）
- `assets/style.css` は [授業教材サイト](https://github.com/Masumi-Kawade-Lab/lecture-site) と同じもの。このサイトだけの見た目は `assets/home.css`
- 画像は、撮影位置などの情報を除いてから置く
- 公開は GitHub Actions（`.github/workflows/pages.yml`）。push すると動く
