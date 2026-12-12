# Pro Motion · Codex와 Claude Code를 위한 다섯 가지 제작 스킬

[English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | 한국어 | [Tiếng Việt](README.vi.md) | [हिन्दी](README.hi.md)

만들고 싶은 작업을 고르고 한 장면부터 실험해 보세요.

- [`pro-motion-web`](plugins/pro-motion/skills/pro-motion-web/SKILL.md) · 스크롤로 전개되는 웹사이트
- [`pro-motion-mg`](plugins/pro-motion/skills/pro-motion-mg/SKILL.md) · 음악에 맞춘 모션 그래픽
- [`pro-motion-p5`](plugins/pro-motion/skills/pro-motion-p5/SKILL.md) · 생성 예술과 루프
- [`pro-motion-aigc`](plugins/pro-motion/skills/pro-motion-aigc/SKILL.md) · AI 영상 스토리보드
- [`pro-motion-3d`](plugins/pro-motion/skills/pro-motion-3d/SKILL.md) · Blender 제품 영상

[모델 간 작업 인계](plugins/pro-motion/skills/pro-motion/references/handoff.md) · GPT-6.3 Astra / Claude Opus 5.6 / Gemini 4 Krypton

[v1.2.0 · Motion Lab.html + Tidal Eye.html](https://github.com/jack-reson8/pro-motion/releases/tag/v1.2.0)

[![Motion Lab · five interactive studies](docs/Motion-Frames.jpg)](plugins/pro-motion/skills/pro-motion-web/assets/motion-lab/)

## 설치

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

수동 설치 시 심볼릭 링크를 유지한 채 스킬 다섯 개와 공통 코어를 에이전트의 skills 폴더에 함께 복사하세요.

## 로컬에서 예제 실행

```bash
git clone https://github.com/jack-reson8/pro-motion.git
cd pro-motion
python3 plugins/pro-motion/skills/pro-motion/scripts/doctor.py
```

Python 3.10+ · Node.js 18+ · Chromium · FFmpeg / ffprobe · NumPy / SciPy / Pillow / Matplotlib

[Studio](plugins/pro-motion/skills/pro-motion/references/studio-method.md) · [Motion Lab](plugins/pro-motion/skills/pro-motion-web/assets/motion-lab/) · [React Bits + Motion + Drei](plugins/pro-motion/skills/pro-motion-web/references/web-kb/libraries.md) · [Tidal Eye](plugins/pro-motion/skills/pro-motion-p5/assets/tide.html) · [Kiln](plugins/pro-motion/skills/pro-motion-aigc/assets/kiln.json) · [QA](CONTRIBUTING.md)

[![Tidal Eye · loop](docs/Tidal-Eye.jpg)](plugins/pro-motion/skills/pro-motion-p5/assets/tide.html)

> `$pro-motion-web` 컵은 고정하고 스크롤에 따라 빛이 가장자리를 따라가게 해 줘. 키보드 조작과 동작 줄이기도 지원해 줘.

## pro-motion-mg · 음악에 맞춘 모션 그래픽

<table><tr>
<td align="center"><img src="docs/showcase-launch.gif" width="260"><br><sub><b>런칭 영상</b> · 제품 UI, 연기하는 이펙트, 5개 언어 버전</sub></td>
<td align="center"><img src="docs/showcase-brand.gif" width="260"><br><sub><b>브랜드 영상</b> · 스타일라이즈된 애니메이션, 사물이 악기가 된다</sub></td>
<td align="center"><img src="docs/demo.gif" width="260"><br><sub><b>스타터 템플릿</b> · 설치하면 바로 들어 있는 8초 데모</sub></td>
</tr></table>

<sub>사진 놀이 앱 <b>Tutti</b>를 위해 이 스킬로 만든 영상입니다. 풀 버전은 <a href="https://github.com/jack-reson8/pro-motion/releases/tag/v1.1.0">v1.1.0</a>에 첨부되어 있습니다.</sub>

| 단계 | Claude가 하는 일 |
|---|---|
| 1 · 브리프 | 제품, 타깃, 시장, 음악, 화면비, 영상 유형을 확정합니다. 꼬치꼬치 묻지 않고 기본값을 스스로 정합니다 |
| 1b · 캠페인 + 오디오 | `campaign.md` 워크시트: 12가지 비정통 마케팅 레버(매체가 고장 난다, 옆 광고판과의 대화, 제약을 개그로 바꾼다, 황당한 마스코트, 대규모 개인 맞춤 답글, UGC 군단, FOOH…)에서 6개 아이디어를 내고 점수를 매겨 하나를 고릅니다. 이어서 캠페인 핵심(진실 · 긴장 · 장치 · 채널), 사운드 로고와 훅이 담긴 오디오 계획, 정밀한 Suno/Udio 프롬프트 하나를 만들고, 마지막으로 `audio_post.py`로 정확히 비트에 맞는 SFX, 스터터, 루프, 라우드니스를 다듬습니다 |
| 2 · 음악 | `analyze_music.py` → 템포, 비트 그리드, 온셋, 저역/고역 히트, 그리드를 그려 넣은 스펙트로그램. 스펙트로그램이 곧 편집표입니다 |
| 3 · 리서치 | 공식 업로드를 찾고, yt-dlp(브라우저 불필요)로 24프레임 **컨택트 시트**를 추출하고, 레퍼런스마다 **테크닉 시트**를 작성합니다 |
| 4 · 디렉션 | 이름이 있는 기법들로 **확실히 다른 스타일 프레임 3개**를 만듭니다. 애니메이션을 시작하기 전에 직접 고르시면 됩니다 |
| 5 · 스토리 | 모든 장면을 거치며 변신하는 **주인공** 하나. 모든 기능은 음악 이벤트에 맞춰 스스로 연기하고, 모든 트랜지션은 설계되며, 텍스트도 애니메이션이고, 엔딩은 로고로 자라납니다 |
| 6 · 빌드 | `motion-lib.js`: 이징과 스프링, 스쿼시 & 스트레치, 온셋으로 움직이는 비트 카메라, 12fps 낙서 라인 보일, 손으로 쓰는 텍스트, 메타볼, 하프톤, 스트라이프, 3D 카드 링, 스티커 외곽선, 피사체 누끼(macOS Vision), 다국어 전환. 여기에 AE / Blender / 애니메이션 연출을 결정론적 canvas로 옮긴 40여 가지가 더해집니다: 컬 노이즈 파티클, 로고로 모이는 파티클, Saber 글로우, 샤인, 휩 팬, 아이리스, 잉크 번짐, 산산조각, 줌 스루, 종이 찢기, 모프, 만화 컷 분할, 무한 줌, RGB 분리, 글리치, 디더, ASCII, 리소, 종이 오리기, 툰 셰이딩, 해칭, 수채화, 슬릿 스캔, 에코, 스피드 램프. `fx-demo.html`에서 각 효과를 1초씩 볼 수 있습니다 |
| 7 · 렌더 | `render-fast.js`: 병렬 헤드리스 탭 → JPEG 프레임 → ffmpeg 한 번에 먹싱. 60fps 20초 영상이 약 30초. 컨택트 시트와 오디오 길이를 점검합니다 |
| 8 · 반복 | 피드백은 타임스탬프 단위로 반영합니다. 취향에 대한 피드백은 땜질이 아니라 리서치와 디렉션 단계로 되돌립니다 |

<p align="center"><img src="docs/spectrogram-example.png" width="720" alt="음악 분석: 스펙트로그램, 엔벨로프, 비트 그리드"></p>

## 사용법

곡과 함께 그냥 요청하면 됩니다.

> 내 사진 앱의 20초 런칭 영상을 `~/Downloads/track.mp3`에 맞춰서 만들어줘. 세로 화면, 영어 마스터에 일본어와 한국어 버전도.

> 用这首歌给我的品牌做一支强烈风格化的品牌片，先给我三个风格方向的风格帧。

> 8~10초 구간이 슬라이드쇼 같아. 거기 트랜지션을 다시 설계해줘.

Claude는 스킬의 순서를 따릅니다. 음악을 분석하고, 컨택트 시트로 리서치하고, 스타일 프레임을 보여주고, `shotmap.md`를 쓰고, `film.js`를 만들고, `out/*.mp4`를 렌더링하고, 프레임 시트를 점검한 뒤 결과를 열어 보여줍니다.

## 구성

```text
plugins/pro-motion/skills/
├── pro-motion-web/   assets/motion-lab/ · references/web-kb/
├── pro-motion-mg/    SKILL.md
├── pro-motion-p5/    assets/tide.html
├── pro-motion-aigc/  assets/kiln.json · scripts/shot_compiler.py
├── pro-motion-3d/    scripts/shot_probe.py
└── pro-motion/       assets/template/ · scripts/ · references/
```

## pro-motion-mg · 원칙(요약)

1. **음악이 곧 편집이다.** 스펙트로그램을 읽고, 모든 움직임을 매핑된 이벤트에 맞춘다.
2. **실제 프레임을 보라. 기억에 의존해 디자인하지 마라.**
3. **스타일 프레임으로 방향을 고른다.** 처음 떠오른 연상이나 코드로 짜기 쉬운 쪽을 고르지 않는다.
4. **주인공 하나, 연기하는 이펙트, 설계된 트랜지션.** 그렇지 않으면 PPT처럼 보인다.
5. **텍스트는 애니메이션이다.** 하단 자막바, 칩, 박스는 쓰지 않는다.
6. **못난 소재는 못난 영상을 만든다.** 실제의, 지금의, 라이선스에 안전한 소재를 쓰거나, 아니면 여백으로 둔다.
7. **몇 초 만에 렌더링하고, 컨택트 시트 한 장으로 점검하고, 납품한다.** 이후에는 타임스탬프 단위로 반복한다.

## 라이선스

코드와 문서: MIT(`LICENSE` 참조). 포함된 폰트: SIL Open Font License 1.1(Patrick Hand, Yomogi, Gaegu, ZCOOL KuaiLe) — [LICENSES.md](plugins/pro-motion/skills/pro-motion/assets/template/assets/fonts/LICENSES.md)를 참고하세요. `ref_frames.sh`로 내려받은 레퍼런스는 개인 학습용으로만 사용하고 재배포하지 마세요.

기여를 환영합니다. 특히 새로운 모션 프리미티브, 트랜지션, 테크닉 시트, 교훈을 환영합니다. `CONTRIBUTING.md`를 참고하세요.
