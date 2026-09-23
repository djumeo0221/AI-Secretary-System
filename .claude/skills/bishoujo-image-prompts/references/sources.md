# 参考情報源と収集方法

## 参考にした情報源(2026年9月時点)

作成時の環境ではこれらのサイト本文を直接取得できなかったため、検索結果の要約と一般的な知識をもとに構成している。個別の数値やパラメータは各ツールの公式ドキュメントで確認すること。

### 日本語
- [「2万枚」画像生成してたどり着いた、美少女を召喚するテンプレ呪文(note)](https://note.com/chagoshi/n/nae9283db5cf3)
- [AI美少女イラストのプロンプト完全ガイド(note)](https://note.com/fire_house_free/n/n59c56f5d73b0)
- [AI美女・AI美少女の作り方(miralab)](https://miralab.co.jp/media/ai_beautiful_girls_prompt/)
- [可愛い女の子を画像生成AIで作る 美少女プロンプト設計ガイド(ai-nante)](https://ai-nante.com/cute-girl-ai-prompt/)
- [美少女&美女プロンプト 639選(METACAMP)](https://meta-camp.net/stable-diffusion-girl-prompts/)
- [Nano Bananaで美女を生成する方法(romptn)](https://romptn.com/article/80789)
- [Nano Banana用プロンプト完全ガイド(WEEL)](https://weel.co.jp/media/innovator/nano-banana-prompts/)
- [Nano Bananaで描く大人可愛い女の子のイラストプロンプト(note)](https://note.com/makari_5108010/n/n578ee086a1e6)
- [画像生成AI「Anima」の使い方(くろくまそふと)](https://kurokumasoft.com/2026/02/11/anima/)
- [Animaのプロンプトは「タグを並べる順番」で変わる(X記事)](https://x.com/mugi_AI_Art/article/2093224654328705411)
- [ちちぷい 美少女イラスト特集](https://grm.chichi-pui.com/features/7357c86d-2aff-64be-3582-36b2a6ba2f6a)
- [2026年AI画像生成モデル選定ガイド(Smoothie Studio)](https://smoothiestudio.co.jp/en/ai-video/column/ai-image-generator-guide)

### 英語
- [Nano Banana Prompt Guide(Leonardo.Ai)](https://leonardo.ai/news/nano-banana-prompt-guide)
- [Nano Banana Pro JSON Prompting Guide(Atlabs)](https://www.atlabs.ai/blog/nano-banana-pro-json-prompting-guide-master-structured-ai-image-generation)
- [awesome-nanobanana-pro(GitHub)](https://github.com/ZeroLu/awesome-nanobanana-pro)

### きっかけになった投稿
- まるる(@marurusns01) https://x.com/marurusns01/status/2101244173907296542 — 作成時は本文未確認。内容が分かったら分解して `templates.md` に追記する。

## 今後の収集方法

1. Xで見つけた投稿の **本文(プロンプト)をコピーして Claude に貼る**(Xは環境から直接開けないことが多い)
2. Claude がこのスキルに沿って部品に分解 → 各ツール向けに再構成
3. `templates.md` に以下の形式で追記:

```markdown
### R8(またはA7). [タイトル]
出典: @アカウント名 [投稿URL](取得日 YYYY-MM-DD) / 対象ツール: [元のツール]
ポイント: [この投稿の工夫(光の指定、構図、独自の言い回しなど)]

自然文:
（再構成したプロンプト）
Midjourney:
...
SD:
...
```

- 元の投稿の丸写しは避け、工夫点を部品として取り込む
- 実在人物名・未成年を示す表現・露骨な表現を含む投稿は取り込まない
