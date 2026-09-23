# アニメ風 部品辞書

SD系(Illustrious / NoobAI / Anima / Pony)は **Danbooruタグ** をカンマ区切りで並べる。自然文ツールでは右列の説明文を使う。

## 0. 品質タグ・安全タグ(SD系、先頭に置く)

| モデル系統 | 先頭に置くタグ |
|---|---|
| Illustrious / NoobAI | `masterpiece, best quality, amazing quality, very aesthetic, absurdres, newest, safe` |
| Anima | `masterpiece, best quality, safe` (盛りすぎない。必要に応じて `newest`, `anime screenshot`) |
| Pony | `score_9, score_8_up, score_7_up, source_anime, rating_safe` |
| SD1.5系 | `masterpiece, best quality, ultra-detailed` |

- タグは「品質 → 人数 → キャラ外見 → 服 → ポーズ/表情 → 背景 → 光・構図 → 画風」の順に並べると効きやすい(Animaは順番の影響が大きい)
- 強調: `(tag:1.2)` / 弱める: `(tag:0.8)`
- 成人指定: `1girl, solo, mature female` または `adult` を入れ、`young` 系は入れない

## 1. キャラ外見

| 部位 | Danbooruタグ | 自然文 |
|---|---|---|
| 目 | `blue eyes`, `purple eyes`, `heterochromia`, `sparkling eyes`, `tsurime`(つり目), `tareme`(たれ目) | large sparkling blue eyes |
| 髪型 | `long hair`, `very long hair`, `bob cut`, `twintails`, `ponytail`, `side ponytail`, `hime cut`, `wavy hair`, `ahoge`, `blunt bangs`, `hair between eyes` | long wavy hair with blunt bangs |
| 髪色 | `black hair`, `silver hair`, `pink hair`, `blonde hair`, `gradient hair`, `streaked hair`, `multicolored hair` | silver hair with pink gradient tips |
| 髪飾り | `hair ribbon`, `hairclip`, `hair flower`, `beret`, `animal ears` | a red ribbon in her hair |

## 2. 服装

- `hoodie`, `oversized sweater`, `off-shoulder sweater`, `jacket`, `turtleneck`, `blazer`, `office lady`
- `maid`, `idol`, `kimono`, `yukata`, `gothic fashion`, `frilled dress`, `witch hat`, `armor`, `techwear`, `china dress`, `military uniform`
- 小物: `headphones`, `holding umbrella`, `holding book`, `choker`, `glasses`

## 3. ポーズ・表情

- 表情: `smile`, `light smile`, `open mouth`, `blush`, `closed eyes`, `wink`, `pout`, `embarrassed`, `expressionless`
- ポーズ: `looking at viewer`, `looking back`, `hand on own cheek`, `peace sign`, `arms behind back`, `sitting`, `leaning forward`, `reaching towards viewer`, `wind`, `floating hair`

## 4. 背景

- `simple background`, `white background`, `gradient background`
- `cityscape`, `night`, `neon lights`, `classroom`, `cafe`, `cherry blossoms`, `falling petals`, `starry sky`, `sunset`, `rain`, `underwater`, `fantasy`, `flower field`

## 5. 光・構図

- 光: `backlighting`, `rim light`, `sunlight`, `dappled sunlight`, `light particles`, `lens flare`, `dramatic lighting`, `glowing`
- 構図: `portrait`, `upper body`, `cowboy shot`, `full body`, `from above`, `from below`, `dutch angle`, `close-up`, `depth of field`

## 6. 画風(言葉で指定)

| 画風 | タグ / 自然文 |
|---|---|
| 今風アニメ塗り | `anime coloring`, `cel shading`, `clean lineart` / modern anime cel-shaded illustration |
| 厚塗り | `thick painting`, `painterly` / semi-realistic painterly style |
| 水彩 | `watercolor (medium)`, `pastel colors` / soft watercolor illustration |
| ギャルゲ/ラノベ表紙 | `light novel illustration`, `detailed eyes` / light-novel cover art |
| アニメのワンシーン | `anime screenshot` / a frame from a high-budget anime film |
| ちびキャラ | `chibi` |
| 2.5Dセミリアル | `semi-realistic`, `2.5D` / semi-realistic anime style with realistic lighting |

## SD系(アニメ)ネガティブプロンプト例

```
worst quality, low quality, lowres, bad anatomy, bad hands, extra digits, fewer digits, jpeg artifacts, signature, watermark, username, blurry, text, nsfw, loli, child, aged down
```
Pony系は先頭に `score_4, score_5, score_6, source_pony, source_furry` を加える。
