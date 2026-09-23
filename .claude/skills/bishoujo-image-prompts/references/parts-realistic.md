# リアル写真風 部品辞書

自然文ツール(Nano Banana / GPT Image / Grok / Seedream / FLUX)では、下の英語フレーズを文章でつなぐ。SD系ではカンマ区切りで並べる。

## 1. 被写体(必須・成人指定)

| 日本語 | English |
|---|---|
| 20代前半の日本人女性 | a Japanese woman in her early 20s |
| 20代のハーフ顔の女性 | a mixed Japanese-European woman in her mid 20s |
| 韓国風の雰囲気の女性 | a young adult Korean woman |
| 大学生くらいの雰囲気 | a college-age adult woman (20 years old) |

雰囲気: `innocent and pure (清楚)`, `cool and elegant (クール)`, `cheerful and friendly (元気)`, `mysterious (ミステリアス)`, `soft and gentle (ふんわり)`

## 2. 顔・肌・メイク

- 顔立ち: `small face`, `large clear eyes`, `double eyelids`, `soft features`, `natural smile`, `gentle gaze at the camera`
- 肌: `natural skin texture with visible pores`, `dewy skin`, `subtle freckles`, `light blush on cheeks`
  - リアルさの鍵: 「毛穴・産毛・肌のムラ」を入れると"AIっぽいツルツル肌"が減る
- メイク: `natural makeup`, `Korean glass-skin makeup`, `soft pink lips`, `light brown eyeshadow`, `tear-bag makeup (涙袋)`

## 3. 髪

- 長さ・型: `long straight black hair`, `shoulder-length bob`, `wavy medium hair`, `high ponytail`, `half-up hairstyle`, `see-through bangs (シースルーバング)`, `side-swept bangs`
- 色: `dark brown`, `milk-tea beige`, `ash gray`, `honey blonde`, `pink-brown`
- 質感: `glossy hair`, `loose strands blowing in the wind`, `slightly messy hair`

## 4. 服装(非露出〜カジュアル中心)

- 私服: `oversized knit sweater`, `white blouse and pleated long skirt`, `denim jacket over a t-shirt`, `beige trench coat`, `cardigan and one-piece dress`
- きれいめ: `off-shoulder satin dress`, `tailored blazer`, `elegant evening dress`
- 季節: `yukata with floral pattern (浴衣)`, `summer sundress and straw hat`, `winter coat and knitted scarf`
- 職業風: `café barista apron`, `office casual`, `idol stage costume`

## 5. ポーズ・表情

- `looking at the camera`, `looking back over her shoulder`, `hand touching her hair`, `sitting by the window`, `leaning on a railing`, `holding a coffee cup with both hands`, `walking toward the camera`
- 表情: `soft smile`, `shy smile`, `laughing naturally`, `calm expression`, `slightly pouting`

## 6. 背景・場所

- `Tokyo street at night with neon lights`, `quiet café with wooden interior`, `cherry blossom park in spring`, `beach at sunset`, `rooftop at golden hour`, `rainy street with reflections`, `train platform`, `library`, `sunflower field`, `snowy street`

## 7. 光(写真らしさの最重要要素)

| 効果 | English |
|---|---|
| 夕方の柔らかい光 | golden hour sunlight, warm backlight |
| 窓からの自然光 | soft natural window light from the side |
| 曇りの均一な光 | overcast diffused light |
| 逆光で髪が光る | rim light, backlit hair glow |
| 夜の街の光 | neon lights, cinematic night lighting, bokeh lights |
| スタジオ | softbox studio lighting, beauty dish, clean white background |
| フラッシュ(Y2K/スナップ風) | direct on-camera flash, candid snapshot |

## 8. カメラ・レンズ・構図

- レンズ: `85mm lens (ポートレート定番)`, `50mm lens (自然な画角)`, `35mm lens (背景込み)`, `135mm (圧縮効果)`
- 絞り: `f/1.4` `f/1.8` → 背景ボケ強 / `f/4` → 背景も見える
- カメラ: `shot on Sony α7 IV`, `shot on Canon EOS R5`, `shot on Fujifilm X-T5`, `shot on iPhone (スマホ感)`
- フィルム: `Kodak Portra 400 film look`, `Fujifilm Pro 400H tones`, `film grain`
- 構図: `close-up portrait`, `bust shot`, `upper body`, `full body`, `rule of thirds`, `shallow depth of field`, `eye-level shot`, `slightly low angle`

## 9. 仕上げ・品質

- 自然文: `photorealistic`, `ultra-detailed`, `high resolution`, `editorial magazine style`, `candid street snap`
- 避けたい要素(自然文ツールでは文章で): `no text, no watermark, natural hands with five fingers, no plastic-looking skin`

## SD系(リアル)ネガティブプロンプト例

```
(worst quality, low quality:1.4), lowres, blurry, cartoon, anime, 3d render, doll, plastic skin, airbrushed, oversaturated, bad anatomy, bad hands, extra fingers, missing fingers, deformed, text, watermark, logo, nsfw, child, loli
```
