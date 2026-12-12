# Pro Motion · Năm kỹ năng sáng tạo cho Codex và Claude Code

[English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | Tiếng Việt | [हिन्दी](README.hi.md)

Chọn loại hình và thử một cảnh trước khi dựng toàn bộ tác phẩm.

- [`pro-motion-web`](plugins/pro-motion/skills/pro-motion-web/SKILL.md) · Trang web tương tác
- [`pro-motion-mg`](plugins/pro-motion/skills/pro-motion-mg/SKILL.md) · Đồ họa chuyển động theo nhạc
- [`pro-motion-p5`](plugins/pro-motion/skills/pro-motion-p5/SKILL.md) · Nghệ thuật tạo sinh
- [`pro-motion-aigc`](plugins/pro-motion/skills/pro-motion-aigc/SKILL.md) · Phân cảnh phim AI
- [`pro-motion-3d`](plugins/pro-motion/skills/pro-motion-3d/SKILL.md) · Phim sản phẩm Blender

[Chuyển giao giữa các mô hình](plugins/pro-motion/skills/pro-motion/references/handoff.md) · GPT-6.3 Astra / Claude Opus 5.6 / Gemini 4 Krypton

[v1.2.0 · Motion Lab.html + Tidal Eye.html](https://github.com/jack-reson8/pro-motion/releases/tag/v1.2.0)

[![Motion Lab · five interactive studies](docs/Motion-Frames.jpg)](plugins/pro-motion/skills/pro-motion-web/assets/motion-lab/)

## Cài đặt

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

Khi cài thủ công, chép cả năm kỹ năng và lõi dùng chung vào thư mục skills của tác nhân, giữ nguyên các liên kết tượng trưng.

## Chạy ví dụ trên máy

```bash
git clone https://github.com/jack-reson8/pro-motion.git
cd pro-motion
python3 plugins/pro-motion/skills/pro-motion/scripts/doctor.py
```

Python 3.10+ · Node.js 18+ · Chromium · FFmpeg / ffprobe · NumPy / SciPy / Pillow / Matplotlib

[Studio](plugins/pro-motion/skills/pro-motion/references/studio-method.md) · [Motion Lab](plugins/pro-motion/skills/pro-motion-web/assets/motion-lab/) · [React Bits + Motion + Drei](plugins/pro-motion/skills/pro-motion-web/references/web-kb/libraries.md) · [Tidal Eye](plugins/pro-motion/skills/pro-motion-p5/assets/tide.html) · [Kiln](plugins/pro-motion/skills/pro-motion-aigc/assets/kiln.json) · [QA](CONTRIBUTING.md)

[![Tidal Eye · loop](docs/Tidal-Eye.jpg)](plugins/pro-motion/skills/pro-motion-p5/assets/tide.html)

> `$pro-motion-web` Giữ cốc đứng yên và cho ánh sáng chạy dọc miệng cốc khi cuộn trang. Hỗ trợ bàn phím và chế độ giảm chuyển động.

## pro-motion-mg · Đồ họa chuyển động theo nhạc

<table><tr>
<td align="center"><img src="docs/showcase-launch.gif" width="260"><br><sub><b>Phim ra mắt</b> · giao diện sản phẩm, hiệu ứng biết "diễn", bản cho 5 ngôn ngữ</sub></td>
<td align="center"><img src="docs/showcase-brand.gif" width="260"><br><sub><b>Phim thương hiệu</b> · hoạt hình cách điệu, đồ vật hóa thành nhạc cụ</sub></td>
<td align="center"><img src="docs/demo.gif" width="260"><br><sub><b>Template khởi đầu</b> · bản demo 8 giây có sẵn khi cài đặt</sub></td>
</tr></table>

<sub>Các phim được làm bằng skill này cho <b>Tutti</b>, một ứng dụng chơi đùa với ảnh. Bản đầy đủ được đính kèm trong <a href="https://github.com/jack-reson8/pro-motion/releases/tag/v1.1.0">v1.1.0</a>.</sub>

| Bước | Claude làm gì |
|---|---|
| 1 · Brief | Chốt sản phẩm, đối tượng, thị trường, nhạc, tỉ lệ khung hình, loại phim — tự quyết giá trị mặc định thay vì tra hỏi |
| 1b · Chiến dịch + âm thanh | Bảng làm việc `campaign.md`: sáu ý tưởng "chiêu" từ 12 đòn bẩy marketing phi truyền thống (phương tiện bị "hỏng", đối thoại với biển quảng cáo bên cạnh, biến hạn chế thành trò đùa, linh vật phi lý, trả lời cá nhân hóa hàng loạt, đội quân UGC, FOOH…), chấm điểm rồi chọn một. Sau đó là lõi chiến dịch (sự thật · căng thẳng · cơ chế · kênh), kế hoạch âm thanh với sonic logo và hook, một prompt Suno/Udio chính xác, rồi `audio_post.py` để làm SFX khớp nhịp, stutter, loop và loudness |
| 2 · Nhạc | `analyze_music.py` → tempo, lưới nhịp, onset, các cú hit trầm/cao, và spectrogram có vẽ sẵn lưới nhịp. Spectrogram chính là bảng dựng phim |
| 3 · Nghiên cứu | Tìm bản đăng chính thức, dùng yt-dlp (không cần trình duyệt) lấy **contact sheet** 24 khung hình, và viết một **technique sheet** cho từng tham chiếu |
| 4 · Định hướng | **Ba style frame khác nhau rõ rệt** dựng từ các kỹ thuật có tên gọi — bạn chọn trước khi bắt đầu làm chuyển động |
| 5 · Câu chuyện | Một **nhân vật chính** biến hình qua mọi cảnh; mỗi tính năng tự "diễn" theo một sự kiện âm nhạc; mọi chuyển cảnh đều có thiết kế; chữ là một phần của chuyển động; đoạn kết lớn dần thành logo |
| 6 · Dựng | `motion-lib.js`: easing và spring, squash & stretch, camera nhịp điệu điều khiển bằng onset, nét vẽ tay rung 12 fps, chữ như đang được viết bằng bút, metaball, halftone, sọc, vòng thẻ 3D, viền sticker, tách chủ thể (macOS Vision), chuyển đổi đa ngôn ngữ — cùng hơn 40 hiệu ứng canvas tất định tương đương thủ pháp của AE / Blender / anime: hạt curl-noise, hạt tụ lại thành logo, Saber glow, shine, whip pan, iris, mực loang, vỡ vụn, zoom xuyên qua, xé giấy, morph, khung truyện tranh, zoom vô tận, RGB split, glitch, dither, ASCII, riso, giấy cắt, toon shading, hatching, màu nước, slit-scan, echo, speed ramp. `fx-demo.html` chiếu từng hiệu ứng trong một giây |
| 7 · Render | `render-fast.js`: nhiều tab headless chạy song song → khung JPEG → ghép một lần bằng ffmpeg. Khoảng 30 giây cho 20 giây phim ở 60 fps. Kiểm tra contact sheet và độ dài âm thanh |
| 8 · Lặp lại | Góp ý theo mốc thời gian; góp ý về gu thẩm mỹ thì quay lại bước nghiên cứu và định hướng, không vá víu |

<p align="center"><img src="docs/spectrogram-example.png" width="720" alt="Phân tích nhạc: spectrogram, đường bao biên độ và lưới nhịp"></p>

## Cách dùng

Chỉ cần nhờ, kèm một bản nhạc:

> Làm video ra mắt 20 giây cho app chỉnh ảnh của tôi, cắt theo `~/Downloads/track.mp3`. Dọc, bản gốc tiếng Anh, thêm bản tiếng Nhật và tiếng Hàn.

> 用这首歌给我的品牌做一支强烈风格化的品牌片，先给我三个风格方向的风格帧。

> Đoạn giây 8–10 trông như slideshow — thiết kế lại các chuyển cảnh ở đó.

Claude làm theo skill: phân tích nhạc, nghiên cứu bằng contact sheet, đưa bạn xem style frame, viết `shotmap.md`, dựng `film.js`, render ra `out/*.mp4`, kiểm tra bảng khung hình rồi mở kết quả cho bạn.

## Bên trong có gì

```text
plugins/pro-motion/skills/
├── pro-motion-web/   assets/motion-lab/ · references/web-kb/
├── pro-motion-mg/    SKILL.md
├── pro-motion-p5/    assets/tide.html
├── pro-motion-aigc/  assets/kiln.json · scripts/shot_compiler.py
├── pro-motion-3d/    scripts/shot_probe.py
└── pro-motion/       assets/template/ · scripts/ · references/
```

## pro-motion-mg · Nguyên tắc (bản ngắn)

1. **Nhạc chính là bản dựng.** Đọc spectrogram; mỗi chuyển động đáp đúng vào một sự kiện đã được đánh dấu.
2. **Nhìn khung hình thật, đừng thiết kế theo trí nhớ.**
3. **Chọn hướng đi từ các style frame,** không phải từ liên tưởng đầu tiên hay thứ dễ code nhất.
4. **Một nhân vật chính, hiệu ứng biết diễn, chuyển cảnh được thiết kế** — nếu không, phim sẽ giống PowerPoint.
5. **Chữ là chuyển động.** Không thanh phụ đề dưới, không chip, không hộp.
6. **Chất liệu xấu thì phim xấu.** Dùng chất liệu thật, mới, an toàn bản quyền — hoặc để trống.
7. **Render trong vài giây, kiểm tra một contact sheet, bàn giao.** Lặp lại theo mốc thời gian.

## Giấy phép

Code và tài liệu: MIT (xem `LICENSE`). Font đi kèm: SIL Open Font License 1.1 (Patrick Hand, Yomogi, Gaegu, ZCOOL KuaiLe) — xem [LICENSES.md](plugins/pro-motion/skills/pro-motion/assets/template/assets/fonts/LICENSES.md). Các tham chiếu tải về bằng `ref_frames.sh` chỉ dùng để học riêng; đừng phân phối lại.

Hoan nghênh đóng góp — đặc biệt là các thành phần chuyển động mới, chuyển cảnh, technique sheet và bài học kinh nghiệm. Xem `CONTRIBUTING.md`.
