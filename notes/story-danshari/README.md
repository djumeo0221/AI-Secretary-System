# 断捨離大会 ストーリー動画（撮影：VIVE Eagle）

部屋一周の動画に、テロップを重ねてインスタのストーリー用（9:16）に仕上げるための一式。

2026-11-28 作成分：元動画 10.3秒（VIVE Eagle、縦3:4・120fps）→ 0.75倍スロー＋ラスト3.5秒の静止画で 17.2秒。音はなし（インスタの音楽スタンプで付ける前提）。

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
python3 -I render.py 元動画.mp4 overlays 完成.mp4 0.75   # 最後の数字は再生速度（1.0=等倍、0.75=少しスロー）
# 音を消す場合
ffmpeg -i 完成.mp4 -f lavfi -t <長さ> -i anullsrc=r=44100:cl=stereo -map 0:v -map 1:a -c:v copy -c:a aac -shortest 完成_無音.mp4
```
- 縦長（3:4 など）の動画は左右を少し切って画面いっぱいに表示する。
- 横向き動画は、ぼかした映像を背景にして縦長に収める。
- テロップの切り替えは、動画の長さの 34% と 64% の位置。
