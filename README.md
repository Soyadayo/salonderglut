# salonderglut

the website of Salon der Glut

Haus Tacorari の事業サイト。サイト名は Salon der Glut(YouTube のチャンネル名は Haus Tacorari)。日本語 `/`、英語 `/en/`、ドイツ語 `/de/`。https://soyadayo.github.io/salonderglut/

- ページは `build.py` が書き出す(`python build.py`)。文言はそこにある。承認済みの原稿は `CONTENT.md`
- 見た目の決まりは `DESIGN.md`、前提は `PRODUCT.md`
- 画像の元は `images/`、Web 用の縮小版は `images/web/`(`build.py` が作る)
- ビルドの仕組みは使わず、そのまま GitHub Pages で配信する(`.nojekyll`)

NRW美術館マップは `/web/nrw-museums/` と英独版に組み込んでいます。132件の情報を掲載しています(英独の紹介文あり、確認済み座標は未登録)。
