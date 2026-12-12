# Pro Motion · Codex と Claude Code のための 5 つの制作スキル

[English](README.md) | [简体中文](README.zh-CN.md) | 日本語 | [한국어](README.ko.md) | [Tiếng Việt](README.vi.md) | [हिन्दी](README.hi.md)

作りたい表現を選び、まず一場面を試してみましょう。

- [`pro-motion-web`](plugins/pro-motion/skills/pro-motion-web/SKILL.md) · スクロールで展開するサイト
- [`pro-motion-mg`](plugins/pro-motion/skills/pro-motion-mg/SKILL.md) · 音楽に合わせた映像
- [`pro-motion-p5`](plugins/pro-motion/skills/pro-motion-p5/SKILL.md) · 生成アートとループ
- [`pro-motion-aigc`](plugins/pro-motion/skills/pro-motion-aigc/SKILL.md) · AI 映像の絵コンテ
- [`pro-motion-3d`](plugins/pro-motion/skills/pro-motion-3d/SKILL.md) · Blender の製品映像

[モデル間の引き継ぎ](plugins/pro-motion/skills/pro-motion/references/handoff.md) · GPT-6.3 Astra / Claude Opus 5.6 / Gemini 4 Krypton

[v1.2.0 · Motion Lab.html + Tidal Eye.html](https://github.com/jack-reson8/pro-motion/releases/tag/v1.2.0)

[![Motion Lab · five interactive studies](docs/Motion-Frames.jpg)](plugins/pro-motion/skills/pro-motion-web/assets/motion-lab/)

## インストール

**Codex CLI**

```bash
codex plugin marketplace add jack-reson8/pro-motion
codex plugin add pro-motion@pro-motion
```

**Claude Code**

```bash
claude plugin marketplace add jack-reson8/pro-motion
claude plugin install pro-motion@pro-motion
```

手動で導入する場合は、5 つのスキルと共通コアをシンボリックリンクごとエージェントの skills フォルダにコピーしてください。

## ローカルで試す

```bash
git clone https://github.com/jack-reson8/pro-motion.git
cd pro-motion
python3 plugins/pro-motion/skills/pro-motion/scripts/doctor.py
```

Python 3.10+ · Node.js 18+ · Chromium · FFmpeg / ffprobe · NumPy / SciPy / Pillow / Matplotlib

[Studio](plugins/pro-motion/skills/pro-motion/references/studio-method.md) · [Motion Lab](plugins/pro-motion/skills/pro-motion-web/assets/motion-lab/) · [React Bits + Motion + Drei](plugins/pro-motion/skills/pro-motion-web/references/web-kb/libraries.md) · [Tidal Eye](plugins/pro-motion/skills/pro-motion-p5/assets/tide.html) · [Kiln](plugins/pro-motion/skills/pro-motion-aigc/assets/kiln.json) · [QA](CONTRIBUTING.md)

[![Tidal Eye · loop](docs/Tidal-Eye.jpg)](plugins/pro-motion/skills/pro-motion-p5/assets/tide.html)

> `$pro-motion-web` カップを動かさず、スクロールで反射光が縁をなぞるように。キーボード操作と視差効果の軽減にも対応して。

## pro-motion-mg · 音楽に合わせた映像

<table><tr>
<td align="center"><img src="docs/showcase-launch.gif" width="260"><br><sub><b>ローンチ映像</b> · プロダクト UI、演じるエフェクト、5 言語版</sub></td>
<td align="center"><img src="docs/showcase-brand.gif" width="260"><br><sub><b>ブランド映像</b> · スタイライズされたアニメーション、モノが楽器になる</sub></td>
<td align="center"><img src="docs/demo.gif" width="260"><br><sub><b>スターターテンプレート</b> · インストール時に入る 8 秒のデモ</sub></td>
</tr></table>

<sub>このスキルで、写真で遊ぶアプリ <b>Tutti</b> のために制作した映像です。フルレングス版は <a href="https://github.com/jack-reson8/pro-motion/releases/tag/v1.1.0">v1.1.0</a>に添付しています。</sub>

| ステップ | Claude がやること |
|---|---|
| 1 · ブリーフ | プロダクト、ターゲット、市場、音楽、アスペクト比、映像の種類を決める。質問攻めにせず、デフォルトを自分で決める |
| 1b · キャンペーン + 音 | `campaign.md` ワークシート:12 の非常識マーケティング手法(媒体が故障する、隣の広告看板との会話、制約をネタにする、不条理なマスコット、一人ひとりへの大量返信、UGC 軍団、FOOH…)から 6 つの企画案を出し、採点して 1 つ選ぶ。続いてキャンペーンの核(真実・緊張・仕掛け・チャネル)、サウンドロゴとフックを含む音の設計、精密な Suno/Udio 用プロンプトを 1 本作り、最後に `audio_post.py` でビッタリ合う SFX、スタッター、ループ、ラウドネスを仕上げる |
| 2 · 音楽 | `analyze_music.py` → テンポ、ビートグリッド、オンセット、低域/高域のヒット、グリッドを重ねたスペクトログラム。スペクトログラムがそのまま編集表になる |
| 3 · リサーチ | 公式アップロードを探し、yt-dlp(ブラウザ不要)で 24 フレームの**コンタクトシート**を取得し、参考作品ごとに**テクニックシート**を書く |
| 4 · ディレクション | 名前のついたテクニックから、**はっきり違う 3 つのスタイルフレーム**を作る。アニメーションに入る前にあなたが選ぶ |
| 5 · ストーリー | 全シーンで変身し続ける**主人公**を 1 人立てる。機能はすべて音楽イベントに合わせて自分で演じる。トランジションはすべて設計する。文字はアニメーションの一部。ラストはロゴへと育つ |
| 6 · ビルド | `motion-lib.js`:イージングとスプリング、スクワッシュ&ストレッチ、オンセットで動くビートカメラ、12 fps の落書き風ライン揺れ、手書き文字、メタボール、ハーフトーン、ストライプ、3D カードリング、ステッカー縁取り、被写体の切り抜き(macOS Vision)、多言語切り替え。さらに AE / Blender / アニメ演出の決定論的な canvas 版を 40 種以上収録:curl ノイズのパーティクル、ロゴに集まるパーティクル、Saber グロー、シャイン、ウィップパン、アイリス、インクにじみ、シャッター、ズームスルー、紙破り、モーフ、マンガのコマ割り、無限ズーム、RGB スプリット、グリッチ、ディザ、ASCII、リソ印刷、切り絵、トゥーンシェーディング、ハッチング、水彩、スリットスキャン、エコー、スピードランプ。`fx-demo.html` で各エフェクトを 1 秒ずつ確認できる |
| 7 · レンダリング | `render-fast.js`:ヘッドレスタブを並列で回して JPEG フレームを出力し、ffmpeg で一括ミックス。60 fps・20 秒の映像で約 30 秒。コンタクトシートと音声の長さをチェック |
| 8 · イテレーション | フィードバックはタイムスタンプ単位。センスに関する指摘は、つぎはぎ修正ではなくリサーチとディレクションに戻す |

<p align="center"><img src="docs/spectrogram-example.png" width="720" alt="音楽解析:スペクトログラム、エンベロープ、ビートグリッド"></p>

## 使い方

曲を添えて、そのまま頼むだけです。

> 私の写真アプリの 20 秒ローンチ動画を、`~/Downloads/track.mp3` に合わせてカットして。縦型、英語がマスターで、日本語版と韓国語版も。

> 用这首歌给我的品牌做一支强烈风格化的品牌片，先给我三个风格方向的风格帧。

> 8〜10 秒のあたりがスライドショーっぽい。そこのトランジションを作り直して。

Claude はスキルに沿って進めます。音楽を解析し、コンタクトシートでリサーチし、スタイルフレームを見せ、`shotmap.md` を書き、`film.js` を組み、`out/*.mp4` をレンダリングし、フレームシートを確認して、仕上がりを開きます。

## 中身

```text
plugins/pro-motion/skills/
├── pro-motion-web/   assets/motion-lab/ · references/web-kb/
├── pro-motion-mg/    SKILL.md
├── pro-motion-p5/    assets/tide.html
├── pro-motion-aigc/  assets/kiln.json · scripts/shot_compiler.py
├── pro-motion-3d/    scripts/shot_probe.py
└── pro-motion/       assets/template/ · scripts/ · references/
```

## pro-motion-mg · 原則(短縮版)

1. **音楽が編集そのもの。** スペクトログラムを読み、すべての動きをマップしたイベントに乗せる。
2. **実際のフレームを見る。記憶でデザインしない。**
3. **スタイルフレームで方向を決める。** 最初の連想や、コードにしやすいものを選ばない。
4. **1 人の主人公、演じるエフェクト、設計されたトランジション。** さもないと PowerPoint に見える。
5. **文字はアニメーション。** ローワーサード、チップ、ボックスは使わない。
6. **ダサい素材はダサい映像になる。** 本物で、現在のもので、ライセンス上安全な素材を使う。なければ余白にする。
7. **数秒でレンダリングし、コンタクトシート 1 枚で確認して、納品。** 以降はタイムスタンプ単位で反復する。

## ライセンス

コードとドキュメント:MIT(`LICENSE` を参照)。同梱フォント:SIL Open Font License 1.1(Patrick Hand、Yomogi、Gaegu、ZCOOL KuaiLe)。[LICENSES.md](plugins/pro-motion/skills/pro-motion/assets/template/assets/fonts/LICENSES.md) を参照してください。`ref_frames.sh` でダウンロードした参考動画は個人的な学習用に限り、再配布しないでください。

コントリビュート歓迎です。特に新しいモーションのプリミティブ、トランジション、テクニックシート、学びの共有を歓迎します。`CONTRIBUTING.md` を参照してください。
