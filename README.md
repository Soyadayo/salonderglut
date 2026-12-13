# salonderglut

the website of Salon der Glut

Haus Tacorari の事業サイト。サイト名は Salon der Glut(YouTube のチャンネル名は Haus Tacorari)。日本語 `/`、英語 `/en/`、ドイツ語 `/de/`。https://soyadayo.github.io/salonderglut/

- ページは `build.py` が書き出す(`python build.py`)。文言はそこにある。承認済みの原稿は `CONTENT.md`
- 見た目の決まりは `DESIGN.md`、前提は `PRODUCT.md`
- 画像の元は `images/`、Web 用の縮小版は `images/web/`(`build.py` が作る)
- ビルドの仕組みは使わず、そのまま GitHub Pages で配信する(`.nojekyll`)

NRW美術館マップは `/web/nrw-museums/` と英独版に組み込んでいます。実装内容・テスト結果・再実行方法・公開前の未完了事項は [実装記録](docs/nrw-museums/IMPLEMENTATION.md) を参照してください。132件の情報を掲載していますが、確認済み座標と英独紹介文は未登録です。
