# ツール別の書き方と変換ルール

同じキャラ設計を、各ツールの「得意な書式」に変換する。(2026年9月時点の主要ツール)

## 早見表

| ツール | 書式 | 言語 | アスペクト比の指定 | ネガティブ |
|---|---|---|---|---|
| Nano Banana 2 / Pro (Gemini) | 自然文 or JSON | 日本語OK・英語推奨 | 文中で「縦長 4:5」等 | 文中で「〜は入れない」 |
| GPT Image (ChatGPT) | 自然文 | 日本語OK | 文中で「縦長(1024x1536)」 | 文中で指示 |
| Grok Imagine | 自然文 | 英語推奨 | 文中 | 文中 |
| Seedream | 自然文 | 英語・中国語・日本語 | UIで選択 | 文中 |
| FLUX.2 | 自然文(長文OK) | 英語 | UI/パラメータ | 基本なし(文中で) |
| Midjourney V8.x | 短めの英文 + パラメータ | 英語 | `--ar 4:5` | `--no text, watermark` |
| Stable Diffusion系 (Illustrious/NoobAI/Anima/Pony/SDXL) | タグ列 | 英語 | 解像度で指定 (832x1216 等) | ネガティブ欄 |

## 1. 自然文型(Nano Banana / GPT Image / Grok / Seedream / FLUX)

**型:** 用途 → 被写体 → 外見 → 服 → ポーズ・表情 → 場所 → 光 → カメラ → 画風 → 除外

```
A photorealistic portrait for a social media post. A Japanese woman in her early 20s with long glossy dark-brown hair and see-through bangs, natural makeup, and a soft smile, wearing an oversized cream knit sweater. She is sitting by a café window holding a coffee cup with both hands. Soft natural window light from the side, shallow depth of field, shot on an 85mm lens at f/1.8, Kodak Portra 400 film look, natural skin texture. Vertical 4:5. No text, no watermark.
```

- 「写真家がカメラで撮った」ことを具体的に書く(レンズ・光・フィルム)とリアルさが上がる
- Nano Banana は画像編集が得意: 「この画像の服だけ浴衣に変えて、顔と髪型は同じまま」など、同じキャラで連作できる
- GPT Image は日本語の指示がよく通る。長い日本語文でもOK

### JSON型(Nano Banana で再現性を上げたいとき)

```json
{
  "purpose": "vertical portrait for X (Twitter) post",
  "subject": {
    "description": "Japanese woman, early 20s, adult",
    "face": "large clear eyes, natural makeup, soft smile",
    "hair": "long glossy dark-brown hair, see-through bangs",
    "outfit": "oversized cream knit sweater"
  },
  "pose": "sitting by a café window, holding a coffee cup with both hands, looking at the camera",
  "environment": "cozy wooden café, rainy street outside",
  "lighting": "soft natural window light from the left, warm tones",
  "camera": { "lens": "85mm", "aperture": "f/1.8", "angle": "eye level", "framing": "upper body" },
  "style": "photorealistic, Kodak Portra 400 film look, natural skin texture",
  "aspect_ratio": "4:5",
  "avoid": ["text", "watermark", "plastic skin", "extra fingers"]
}
```

## 2. Midjourney 型

**型:** `[被写体と外見], [服], [ポーズ], [場所], [光], [カメラ/画風] --ar 比率 --style raw --v 8 --no 除外`

```
portrait of a Japanese woman in her early 20s, long glossy dark-brown hair with see-through bangs, oversized cream knit sweater, sitting by a café window holding a coffee cup, soft window light, 85mm f/1.8, Kodak Portra 400, natural skin texture --ar 4:5 --style raw --v 8 --no text, watermark
```

- `--style raw` はリアル寄り。アニメは `--niji 7`(Niji モデル)を使う
- `--s`(stylize)を下げるとプロンプトに忠実、上げるとMJらしい美しさ
- 同じキャラで連作: `--cref <画像URL>` / `--oref`(バージョンにより名称が異なるので公式ドキュメントで確認)

## 3. Stable Diffusion系(タグ型)

**型:** 品質タグ → `1girl, solo` → 外見 → 服 → ポーズ・表情 → 背景 → 光・構図 → 画風

```
Positive:
masterpiece, best quality, amazing quality, very aesthetic, absurdres, newest, safe, 1girl, solo, adult, long hair, brown hair, see-through bangs, brown eyes, light smile, oversized sweater, white sweater, sitting, holding cup, coffee, cafe, window, rain, soft lighting, depth of field, upper body, looking at viewer

Negative:
worst quality, low quality, lowres, bad anatomy, bad hands, extra digits, watermark, text, blurry, nsfw, loli, child
```

- 推奨解像度(SDXL系): 縦 832x1216 / 横 1216x832 / 正方形 1024x1024
- リアル系モデル(SDXLのリアル系チェックポイント等)では品質タグより `photo, RAW photo, 85mm, film grain` の方が効く

## 変換ルール(どれか → どれか)

| 元 → 先 | やること |
|---|---|
| タグ → 自然文 | 品質タグ・重み `( :1.2)` を削除 → タグを意味でグループ化 → 文章化。`1girl` → "a woman" |
| 自然文 → タグ | 名詞・形容詞をDanbooruタグに置換(`parts-anime.md` 参照)、品質タグを先頭に追加、除外指示はネガティブ欄へ |
| 何でも → Midjourney | 60語程度まで要約、除外は `--no`、比率は `--ar` |
| 何でも → Nano Banana JSON | 9項目(被写体/顔/髪/服/ポーズ/場所/光/カメラ/画風)を各キーに割り当て |
| リアル ↔ アニメ | 光・構図・服・場所はそのまま流用。カメラ機材とフィルム名はアニメでは削除し、代わりに画風タグ(`anime coloring` 等)を入れる |
