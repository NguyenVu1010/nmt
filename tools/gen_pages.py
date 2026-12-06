"""Writes the static pages of site/ (shared head, header, footer in one place).

  python tools/gen_pages.py

The output is committed, so Cloudflare Pages serves site/ as is (no build step there).
Links and series are data: edit site/data/site.json, not this file.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "site"
SITE = "https://nmt-robotics.pages.dev"
# Social icons in the header come from site.json, so a changed link needs only a re-run.
SOCIAL_IDS = ("tiktok", "youtube", "facebook")
SOCIAL_SVG = {
    "tiktok": 'M14 3h3a4 4 0 0 0 4 4v3a7 7 0 0 1-4-1.3V15a6 6 0 1 1-6-6v3.2A2.8 2.8 0 1 0 14 15z',
    "youtube": 'M3 7.5A3.5 3.5 0 0 1 6.5 4h11A3.5 3.5 0 0 1 21 7.5v9a3.5 3.5 0 0 1-3.5 3.5h-11A3.5 3.5 0 0 1 3 16.5zM10 8.5v7l6-3.5z',
    "facebook": 'M12 3C7 3 3 6.6 3 11.1c0 2.5 1.2 4.7 3.2 6.2V21l3-1.7c.9.3 1.8.4 2.8.4 5 0 9-3.6 9-8.1S17 3 12 3zm1 10.6-2.3-2.4-4.4 2.4 4.9-5.2 2.3 2.4 4.4-2.4z',
}
SOCIAL = {l["id"]: l for l in json.loads((ROOT / "data" / "site.json").read_text(encoding="utf-8"))["links"]}
SLAM_SRC = "Graph_Slam eval/baselines.json, kịch bản E-01 mô phỏng Gazebo"


def head(title, desc, path):
    return f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/assets/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1f3a5f">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@400;600;700&family=Reddit+Mono:wght@400;600&family=Tektur:wght@600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/site.css">
<script defer src="/assets/js/site.js"></script>
</head>
<body>
'''


def top(cur):
    items = [("/", "Trang chủ"), ("/du-an/", "Dự án"), ("/series/", "Series"), ("/links/", "Links")]
    cur_attr = ' aria-current="page"'
    nav = "".join(f'<a href="{h}"{cur_attr if h == cur else ""}>{t}</a>' for h, t in items)
    social = "".join(
        f'<a href="{SOCIAL[i]["url"]}" target="_blank" rel="noopener" aria-label="{SOCIAL[i]["label"]} {SOCIAL[i]["handle"]}" title="{SOCIAL[i]["label"]}">'
        f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{SOCIAL_SVG[i]}"/></svg></a>'
        for i in SOCIAL_IDS)
    return f'''<header class="top"><div class="wrap">
  <a class="brand" href="/" aria-label="NMT Robotics, trang chủ"><img src="/assets/img/mark.svg" alt=""><span class="words"><b>NMT</b><span>ROBOTICS</span></span></a>
  <nav>{nav}</nav>
  <div class="social">{social}</div>
</div></header>
'''


FOOT = '''<footer><div class="wrap">
  <span>© 2026 NMT · Nova Machine Technology. Thương hiệu cá nhân của Vũ Đức Nguyện, chưa phải pháp nhân.</span>
  <span><a href="/links/">Mọi link</a> · <a href="https://github.com/NguyenVu1010" target="_blank" rel="noopener">GitHub</a></span>
</div></footer>
</body>
</html>
'''

OUTLINE_BTN = 'style="background:transparent;color:#fff;border-color:#fff"'

INDEX = head("NMT Robotics · Nova Machine Technology",
             "Robotics fullstack: phần cứng, firmware, ROS 2 và ứng dụng cho một robot hiện đại. Code thật, số đo thật, giảng bằng tiếng Việt.", "/") + top("/") + f'''
<main>
<section class="hero"><div class="wrap">
  <img class="lockup" src="/assets/img/mark.svg" alt="Logo NMT">
  <div class="eyebrow">Nova Machine Technology</div>
  <h1>Làm robot từ đầu đến cuối.<br>Và dạy lại cách làm.</h1>
  <p class="lead">NMT là robotics fullstack: từ phần cứng, firmware, ROS 2 đến ứng dụng. Mọi nội dung dựa trên hệ thống thật, có code công khai và số đo.</p>
  <div class="row"><a class="btn primary" href="/series/">Xem series SLAM từ A–Z</a><a class="btn" href="/du-an/">Dự án đã làm</a></div>
</div></section>

<section class="alt"><div class="wrap">
  <div class="eyebrow">Robotics fullstack</div>
  <h2>Bốn tầng của một robot hiện đại</h2>
  <p class="muted">NMT làm và giảng cả bốn tầng, không chỉ một.</p>
  <div class="grid">
    <div class="card"><div class="n">01 · PHẦN CỨNG</div><h3>Cảm biến, động cơ, mạch</h3><p class="muted">Chọn LiDAR, IMU, driver, nguồn; Raspberry Pi 5, Jetson, STM32.</p></div>
    <div class="card"><div class="n">02 · FIRMWARE</div><h3>Thời gian thực</h3><p class="muted">STM32 + FreeRTOS, CAN, SPI, I2C, Modbus; SLAM 2D trên vi điều khiển.</p></div>
    <div class="card"><div class="n">03 · PHẦN MỀM ROBOT</div><h3>ROS 2, SLAM, điều khiển</h3><p class="muted">Factor graph, iSAM2, ros2_control, mô phỏng Gazebo và Isaac.</p></div>
    <div class="card"><div class="n">04 · ỨNG DỤNG</div><h3>Robot vào việc thật</h3><p class="muted">AMR, tay máy công nghiệp, tích hợp PLC và robot hãng.</p></div>
  </div>
</div></section>

<section class="dark"><div class="wrap">
  <div class="eyebrow">Bằng chứng</div>
  <h2>Hệ SLAM đa cảm biến, viết từ đầu</h2>
  <div class="project">
    <video src="/assets/video/slam.mp4" poster="/assets/img/slam-poster.jpg" autoplay muted loop playsinline preload="metadata"></video>
    <div>
      <p>LiDAR-inertial trên factor graph, thêm GNSS và odometry bánh xe. Lõi C++17 không phụ thuộc ROS, adapter ROS 2, chạy được trên Raspberry Pi 5.</p>
      <div class="stats">
        <div class="stat"><b>2,16 mm</b><span>ATE, mô phỏng E-01</span></div>
        <div class="stat"><b>8,0 ms</b><span>p95 xử lý mỗi scan (máy CI)</span></div>
      </div>
      <p class="src">Nguồn: {SLAM_SRC}</p>
      <a class="btn primary" href="/du-an/">Xem các dự án</a>
    </div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="eyebrow">Định hướng dịch vụ</div>
  <h2>NMT sẽ làm gì cho bạn</h2>
  <p class="muted">NMT đang ở giai đoạn thương hiệu cá nhân; các dịch vụ dưới đây là định hướng, nhận trao đổi qua fanpage.</p>
  <div class="grid">
    <div class="card"><div class="n">01</div><h3>Phát triển robot trọn gói</h3><p class="muted">Từ yêu cầu đến robot chạy được: phần cứng, firmware, ROS 2, định vị, điều khiển, kiểm thử mô phỏng.</p></div>
    <div class="card"><div class="n">02</div><h3>Firmware, ROS 2, ứng dụng</h3><p class="muted">Theo phần việc: driver cảm biến, node ROS 2, tích hợp PLC và robot công nghiệp, tối ưu trên Pi/Jetson.</p></div>
    <div class="card"><div class="n">03</div><h3>Khóa học robotics từ A–Z</h3><p class="muted">Học theo series video, có code thật; workshop cho trường và doanh nghiệp.</p></div>
  </div>
  <p style="margin-top:24px"><a class="btn primary" data-contact href="https://m.me/61586561933402" target="_blank" rel="noopener">Nhắn fanpage NMT</a></p>
</div></section>

<section class="alt"><div class="wrap">
  <div class="eyebrow">Người sáng lập</div>
  <h2>Vũ Đức Nguyện</h2>
  <p class="muted" style="max-width:680px">Kỹ sư phần mềm robot: ROS 2, SLAM và ước lượng trạng thái, điều khiển tay máy, mô phỏng và triển khai trên robot thật. Người viết hệ SLAM và lõi điều khiển 7-DOF trong phần Dự án.</p>
  <a class="btn" href="https://nguyenvu1010.github.io" target="_blank" rel="noopener">Portfolio cá nhân ↗</a>
</div></section>
</main>
''' + FOOT

PROJECTS = head("Dự án · NMT Robotics",
                "Hệ SLAM LiDAR-IMU-GNSS trên factor graph và lõi động lực học, điều khiển 1 kHz cho tay máy 7 bậc: code công khai, số đo kèm nguồn.", "/du-an/") + top("/du-an/") + f'''
<main>
<section class="hero"><div class="wrap">
  <div class="eyebrow">Dự án</div>
  <h1>Code thật, số đo thật</h1>
  <p class="lead">Hai hệ thống viết từ đầu bằng C++17, có test tự động và CI. Mỗi số đo ghi kèm điều kiện và nguồn.</p>
</div></section>
<section class="dark"><div class="wrap">
  <div class="project">
    <video src="/assets/video/slam.mp4" poster="/assets/img/slam-poster.jpg" controls muted loop playsinline preload="metadata"></video>
    <div>
      <div class="eyebrow">SLAM · định vị và lập bản đồ</div>
      <h2>SLAM LiDAR–IMU–GNSS trên factor graph</h2>
      <p>Khớp scan với map bằng point-to-plane và Gauss-Newton, tiền tích phân IMU, cổng χ² cho GNSS, loop closure, tối ưu tăng dần iSAM2. Replay tất định bit-for-bit để kiểm thử hồi quy.</p>
      <div class="stats">
        <div class="stat"><b>2,16 mm</b><span>ATE, mô phỏng E-01</span></div>
        <div class="stat"><b>8,0 ms</b><span>p95 mỗi scan (máy CI)</span></div>
        <div class="stat"><b>4</b><span>cảm biến: LiDAR, IMU, GNSS, bánh xe</span></div>
        <div class="stat"><b>&gt; 20 %</b><span>ATE xấu đi là CI chặn</span></div>
      </div>
      <div class="chips"><span>C++17</span><span>GTSAM iSAM2</span><span>ROS 2 Jazzy</span><span>Gazebo Harmonic</span><span>Docker</span></div>
      <p class="src" style="margin-top:12px">Nguồn: {SLAM_SRC}</p>
      <div class="row"><a class="btn primary" href="https://github.com/NguyenVu1010/Graph_Slam" target="_blank" rel="noopener">Code trên GitHub ↗</a><a class="btn" {OUTLINE_BTN} href="/series/#slam-a-z">Series giảng hệ này</a></div>
    </div>
  </div>
  <div class="project">
    <video src="/assets/video/arm.mp4" poster="/assets/img/arm-poster.jpg" controls muted loop playsinline preload="metadata"></video>
    <div>
      <div class="eyebrow">Điều khiển · tay máy</div>
      <h2>Động lực học và điều khiển tay máy 7-DOF</h2>
      <p>Lõi động lực học tự viết (FK, Jacobian, RNEA, CRBA) và bộ điều khiển computed-torque 1 kHz đọc mô hình từ URDF. Chạy trong Gazebo qua ros2_control; lớp "không hoàn hảo" (nhiễu encoder, trễ, ma sát, sai lệch mô hình) để đánh giá sim-to-real.</p>
      <div class="stats">
        <div class="stat"><b>0,06 mm</b><span>sai số đầu tay, có nhiễu và ma sát</span></div>
        <div class="stat"><b>1 kHz</b><span>vòng điều khiển</span></div>
        <div class="stat"><b>5,3 µs</b><span>p95 mỗi bước (desktop)</span></div>
        <div class="stat"><b>100 %</b><span>đạt, Monte Carlo 50 seed</span></div>
      </div>
      <div class="chips"><span>C++17</span><span>RNEA / CRBA</span><span>ros2_control</span><span>Gazebo Harmonic</span></div>
      <p class="src" style="margin-top:12px">Nguồn: portfolio nguyenvu1010.github.io</p>
      <a class="btn primary" href="https://github.com/NguyenVu1010/Dynamics_Modeling_and_Control_of_7DOF_Robotic-Arm" target="_blank" rel="noopener">Code trên GitHub ↗</a>
    </div>
  </div>
</div></section>
</main>
''' + FOOT

SERIES = head("Series · NMT Robotics", "SLAM từ A–Z, Bài học SLAM, Robotics cơ bản: lộ trình các tập và link xem.", "/series/") + top("/series/") + '''
<main>
<section class="hero"><div class="wrap">
  <div class="eyebrow">Series</div>
  <h1>Học robotics theo lộ trình</h1>
  <p class="lead">Mỗi tập có bản đầy đủ trên YouTube và bản ngắn trên TikTok, Shorts, Reels.</p>
</div></section>
<section class="alt"><div class="wrap"><div data-series>Đang tải…</div></div></section>
</main>
''' + FOOT

LINKS = head("NMT Robotics · mọi link", "TikTok, YouTube, fanpage, GitHub và tập mới nhất của NMT Robotics.", "/links/") + '''
<main class="links">
  <img class="avatar" src="/assets/img/avatar-512.png" alt="Logo NMT Robotics">
  <h1>NMT Robotics</h1>
  <p class="muted">Robotics fullstack: phần cứng, firmware, ROS 2, ứng dụng.<br>Code thật, số đo thật, tiếng Việt.</p>
  <div class="stack">
    <div data-latest></div>
    <div class="stack" style="margin:0" data-links></div>
  </div>
  <p><a href="/">Giới thiệu NMT</a> · <a href="/series/">Tất cả series</a> · <a href="/du-an/">Dự án</a></p>
  <p class="muted" style="font-size:13px">© 2026 NMT · Nova Machine Technology</p>
</main>
</body>
</html>
'''

NOT_FOUND = head("Không tìm thấy · NMT Robotics", "Trang không tồn tại.", "/404") + top("") + '''
<main><section class="hero"><div class="wrap">
  <img class="lockup" src="/assets/img/mark.svg" alt="">
  <h1>404 · Không tìm thấy trang</h1>
  <p class="lead">Link có thể đã đổi. Mọi link của NMT nằm ở một chỗ.</p>
  <div class="row"><a class="btn primary" href="/links/">Mọi link</a><a class="btn" href="/">Trang chủ</a></div>
</div></section></main>
''' + FOOT

PAGES = {"index.html": INDEX, "du-an/index.html": PROJECTS, "series/index.html": SERIES, "links/index.html": LINKS, "404.html": NOT_FOUND}

if __name__ == "__main__":
    for rel, html in PAGES.items():
        f = ROOT / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(html, encoding="utf-8", newline="\n")
    (ROOT / "_headers").write_text("/assets/*\n  Cache-Control: public, max-age=604800\n/data/*\n  Cache-Control: public, max-age=300\n", encoding="utf-8", newline="\n")
    (ROOT / "_redirects").write_text("/bio /links/ 301\n/l /links/ 301\n", encoding="utf-8", newline="\n")
    print("wrote", ", ".join(PAGES))
