# 断捨離大会 ストーリー動画（撮影：VIVE Eagle）

部屋一周の動画に、テロップを重ねてインスタのストーリー用（9:16・約25秒）に仕上げるための一式。

- `layout-preview.png`：テロップ配置の見本（背景は仮）
- `make_overlays.js`：テロップ画像（透過PNG）を作る（Playwright）
- `render.py`：元動画＋テロップ → 完成動画（ffmpeg）

## テロップ
- 常時：👓 撮影：VIVE Eagle
- 前半：さっき部屋を 一周してみた
- 中盤：なかなか 家に帰れなくて…
- 後半：とんでもない ことに。。。😱
- ラスト3.5秒（静止＋暗転）：これから 断捨離 大会 開始します！🔥

## 作り方
```bash
# フォント（M PLUS Rounded 1c ExtraBold）を取得
curl -sSL -o MPLUSRounded1c-ExtraBold.ttf \
  https://raw.githubusercontent.com/google/fonts/main/ofl/mplusrounded1c/MPLUSRounded1c-ExtraBold.ttf
mkdir -p overlays
node make_overlays.js "$PWD/overlays" "$PWD/MPLUSRounded1c-ExtraBold.ttf"
python3 -I render.py 元動画.mp4 overlays 完成.mp4
```
- 元動画が22秒より長い場合は早送りして22秒に収める（その場合は無音。BGMはインスタの音楽スタンプで）。
- 横向き動画は、ぼかした映像を背景にして縦長に収める。
