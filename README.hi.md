# Pro Motion · Codex और Claude Code के लिए पाँच रचनात्मक स्किल

[English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Tiếng Việt](README.vi.md) | हिन्दी

अपना माध्यम चुनें और पहले एक छोटा दृश्य आज़माएँ।

- [`pro-motion-web`](plugins/pro-motion/skills/pro-motion-web/SKILL.md) · इंटरैक्टिव वेबसाइट
- [`pro-motion-mg`](plugins/pro-motion/skills/pro-motion-mg/SKILL.md) · संगीत पर आधारित मोशन ग्राफ़िक्स
- [`pro-motion-p5`](plugins/pro-motion/skills/pro-motion-p5/SKILL.md) · जनरेटिव आर्ट और लूप
- [`pro-motion-aigc`](plugins/pro-motion/skills/pro-motion-aigc/SKILL.md) · AI फ़िल्म का स्टोरीबोर्ड
- [`pro-motion-3d`](plugins/pro-motion/skills/pro-motion-3d/SKILL.md) · Blender में उत्पाद की फ़िल्म

[मॉडल बदलते समय काम जारी रखें](plugins/pro-motion/skills/pro-motion/references/handoff.md) · GPT-6.3 Astra / Claude Opus 5.6 / Gemini 4 Krypton

[v1.2.0 · Motion Lab.html + Tidal Eye.html](https://github.com/jack-reson8/pro-motion/releases/tag/v1.2.0)

[![Motion Lab · five interactive studies](docs/Motion-Frames.jpg)](plugins/pro-motion/skills/pro-motion-web/assets/motion-lab/)

## इंस्टॉल करें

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

मैन्युअल इंस्टॉल के लिए पाँचों स्किल और साझा कोर को एजेंट के skills फ़ोल्डर में कॉपी करें। सिंबॉलिक लिंक बनाए रखें।

## अपने कंप्यूटर पर उदाहरण आज़माएँ

```bash
git clone https://github.com/jack-reson8/pro-motion.git
cd pro-motion
python3 plugins/pro-motion/skills/pro-motion/scripts/doctor.py
```

Python 3.10+ · Node.js 18+ · Chromium · FFmpeg / ffprobe · NumPy / SciPy / Pillow / Matplotlib

[Studio](plugins/pro-motion/skills/pro-motion/references/studio-method.md) · [Motion Lab](plugins/pro-motion/skills/pro-motion-web/assets/motion-lab/) · [React Bits + Motion + Drei](plugins/pro-motion/skills/pro-motion-web/references/web-kb/libraries.md) · [Tidal Eye](plugins/pro-motion/skills/pro-motion-p5/assets/tide.html) · [Kiln](plugins/pro-motion/skills/pro-motion-aigc/assets/kiln.json) · [QA](CONTRIBUTING.md)

[![Tidal Eye · loop](docs/Tidal-Eye.jpg)](plugins/pro-motion/skills/pro-motion-p5/assets/tide.html)

> `$pro-motion-web` कप को स्थिर रखें। स्क्रॉल करने पर रोशनी उसके किनारे पर चले। कीबोर्ड और कम गति वाले विकल्प भी दें।

## pro-motion-mg · संगीत पर आधारित मोशन ग्राफ़िक्स

<table><tr>
<td align="center"><img src="docs/showcase-launch.gif" width="260"><br><sub><b>लॉन्च फ़िल्म</b> · प्रोडक्ट UI, अभिनय करते इफ़ेक्ट, 5 भाषाओं के वर्शन</sub></td>
<td align="center"><img src="docs/showcase-brand.gif" width="260"><br><sub><b>ब्रांड फ़िल्म</b> · स्टाइलाइज़्ड एनिमेशन, चीज़ें बनीं वाद्य यंत्र</sub></td>
<td align="center"><img src="docs/demo.gif" width="260"><br><sub><b>स्टार्टर टेम्पलेट</b> · इंस्टॉल करते ही मिलने वाला 8 सेकंड का डेमो</sub></td>
</tr></table>

<sub>ये फ़िल्में इस स्किल से <b>Tutti</b> के लिए बनाई गईं, जो फ़ोटो के साथ खेलने वाला ऐप है। पूरी लंबाई के वर्शन <a href="https://github.com/jack-reson8/pro-motion/releases/tag/v1.1.0">v1.1.0</a> के साथ संलग्न हैं।</sub>

| चरण | Claude क्या करता है |
|---|---|
| 1 · ब्रीफ़ | प्रोडक्ट, ऑडियंस, बाज़ार, संगीत, रेशियो और फ़िल्म का प्रकार तय करता है — सवालों की झड़ी लगाने के बजाय डिफ़ॉल्ट खुद चुनता है |
| 1b · कैंपेन + ऑडियो | `campaign.md` वर्कशीट: 12 अपरंपरागत मार्केटिंग लीवर (माध्यम का "ख़राब" हो जाना, पड़ोसी बिलबोर्ड से संवाद, पाबंदी को ही मज़ाक बना देना, बेतुका मैस्कॉट, बड़े पैमाने पर निजी जवाब, UGC सेना, FOOH…) से छह स्टंट आइडिया, स्कोर करके एक का चुनाव। फिर कैंपेन का केंद्र (सच · तनाव · मैकेनिक · चैनल), सोनिक लोगो और हुक वाला ऑडियो प्लान, एक सटीक Suno/Udio प्रॉम्प्ट, और अंत में `audio_post.py` से बीट पर बैठने वाले SFX, स्टटर, लूप और लाउडनेस |
| 2 · संगीत | `analyze_music.py` → टेम्पो, बीट ग्रिड, ऑनसेट, लो/हाई हिट, और ग्रिड खिंचा हुआ स्पेक्ट्रोग्राम। स्पेक्ट्रोग्राम ही एडिट है |
| 3 · रिसर्च | आधिकारिक अपलोड ढूँढता है, yt-dlp (बिना ब्राउज़र) से 24 फ़्रेम की **कॉन्टैक्ट शीट** निकालता है, और हर रेफ़रेंस के लिए एक **टेक्नीक शीट** लिखता है |
| 4 · दिशा | नाम वाली तकनीकों से **तीन साफ़-साफ़ अलग स्टाइल फ़्रेम** — कुछ भी एनिमेट होने से पहले आप चुनते हैं |
| 5 · कहानी | एक **नायक** जो हर दृश्य में रूप बदलता है; हर फ़ीचर संगीत की किसी घटना पर खुद अभिनय करता है; हर ट्रांज़िशन डिज़ाइन किया हुआ; टेक्स्ट खुद एनिमेशन है; अंत में सब कुछ लोगो में बदल जाता है |
| 6 · बिल्ड | `motion-lib.js`: ईज़िंग और स्प्रिंग, स्क्वैश और स्ट्रेच, ऑनसेट से चलने वाला बीट कैमरा, 12-fps डूडल लाइन बॉइल, कलम से लिखा जाता टेक्स्ट, मेटाबॉल, हाफ़टोन, स्ट्राइप, 3D कार्ड रिंग, स्टिकर आउटलाइन, सब्जेक्ट कटआउट (macOS Vision), बहुभाषी स्विच — साथ में AE / Blender / एनिमे तकनीकों के 40+ डिटरमिनिस्टिक canvas रूप: कर्ल-नॉइज़ पार्टिकल, लोगो में जुड़ते पार्टिकल, Saber ग्लो, शाइन, व्हिप पैन, आइरिस, स्याही का फैलाव, बिखराव, ज़ूम-थ्रू, कागज़ फाड़ना, मॉर्फ़, मांगा पैनल, अनंत ज़ूम, RGB स्प्लिट, ग्लिच, डिदर, ASCII, रिसो, कट पेपर, टून शेडिंग, हैचिंग, वॉटरकलर, स्लिट-स्कैन, इको, स्पीड रैंप। `fx-demo.html` हर इफ़ेक्ट को एक सेकंड के लिए दिखाता है |
| 7 · रेंडर | `render-fast.js`: समानांतर हेडलेस टैब → JPEG फ़्रेम → एक बार में ffmpeg mux। 60 fps पर 20 सेकंड के लिए लगभग 30 सेकंड। कॉन्टैक्ट शीट और ऑडियो की लंबाई की जाँच |
| 8 · दोहराव | फ़ीडबैक टाइमस्टैम्प के हिसाब से; पसंद-नापसंद वाला फ़ीडबैक पैचिंग में नहीं, वापस रिसर्च और दिशा में जाता है |

<p align="center"><img src="docs/spectrogram-example.png" width="720" alt="संगीत विश्लेषण: स्पेक्ट्रोग्राम, एनवेलप और बीट ग्रिड"></p>

## इस्तेमाल कैसे करें

बस ट्रैक के साथ माँगिए:

> मेरे फ़ोटो ऐप के लिए 20 सेकंड का लॉन्च वीडियो बनाओ, `~/Downloads/track.mp3` पर कटा हुआ। वर्टिकल, अंग्रेज़ी मास्टर और जापानी व कोरियाई कट भी।

> 用这首歌给我的品牌做一支强烈风格化的品牌片，先给我三个风格方向的风格帧。

> 8–10 सेकंड वाला हिस्सा स्लाइडशो जैसा लग रहा है — वहाँ के ट्रांज़िशन दोबारा डिज़ाइन करो।

Claude स्किल की प्रक्रिया पर चलता है: संगीत का विश्लेषण, कॉन्टैक्ट शीट से रिसर्च, स्टाइल फ़्रेम दिखाना, `shotmap.md` लिखना, `film.js` बनाना, `out/*.mp4` रेंडर करना, फ़्रेम शीट जाँचना और नतीजा खोलकर दिखाना।

## अंदर क्या है

```text
plugins/pro-motion/skills/
├── pro-motion-web/   assets/motion-lab/ · references/web-kb/
├── pro-motion-mg/    SKILL.md
├── pro-motion-p5/    assets/tide.html
├── pro-motion-aigc/  assets/kiln.json · scripts/shot_compiler.py
├── pro-motion-3d/    scripts/shot_probe.py
└── pro-motion/       assets/template/ · scripts/ · references/
```

## pro-motion-mg · सिद्धांत (संक्षेप में)

1. **संगीत ही एडिट है।** स्पेक्ट्रोग्राम पढ़िए; हर मूवमेंट को मैप किए गए इवेंट पर उतारिए।
2. **असली फ़्रेम देखिए, याददाश्त से डिज़ाइन मत कीजिए।**
3. **स्टाइल फ़्रेम से दिशा चुनिए,** पहले ख़याल या कोड करने में सबसे आसान चीज़ से नहीं।
4. **एक नायक, अभिनय करते इफ़ेक्ट, डिज़ाइन किए हुए ट्रांज़िशन** — वरना वह PowerPoint जैसा लगेगा।
5. **टेक्स्ट एनिमेशन है।** न लोअर-थर्ड, न चिप, न बॉक्स।
6. **भद्दा मटीरियल, भद्दी फ़िल्म।** असली, ताज़ा, लाइसेंस-सुरक्षित मटीरियल लीजिए — या खाली जगह छोड़ दीजिए।
7. **सेकंडों में रेंडर, एक कॉन्टैक्ट शीट से जाँच, डिलीवरी।** आगे टाइमस्टैम्प के हिसाब से सुधार कीजिए।

## लाइसेंस

कोड और दस्तावेज़: MIT (देखें `LICENSE`)। साथ में दिए गए फ़ॉन्ट: SIL Open Font License 1.1 (Patrick Hand, Yomogi, Gaegu, ZCOOL KuaiLe) — देखें [LICENSES.md](plugins/pro-motion/skills/pro-motion/assets/template/assets/fonts/LICENSES.md)। `ref_frames.sh` से डाउनलोड किए गए रेफ़रेंस केवल निजी अध्ययन के लिए हैं; उन्हें दोबारा वितरित न करें।

योगदान का स्वागत है — ख़ासकर नए मोशन प्रिमिटिव, ट्रांज़िशन, टेक्नीक शीट और सीख। देखें `CONTRIBUTING.md`।
