# NMT · Nova Machine Technology

Thương hiệu robotics fullstack: phần cứng, firmware, ROS 2 và ứng dụng cho một robot hiện đại.
NMT hiện là thương hiệu cá nhân của Vũ Đức Nguyện, chưa phải pháp nhân.

Repo này chứa web của NMT (Cloudflare Pages) và file nhận diện.

| | |
|---|---|
| `site/` | web tĩnh: `/` trang chủ, `/du-an/`, `/series/`, `/links/` (link-in-bio; `/bio`, `/l` chuyển về đây), 404 |
| `site/data/site.json` | link mạng xã hội, series và tập; thêm tập mới chỉ sửa file này |
| `tools/gen_pages.py` | sinh các trang HTML từ khung chung: `python tools/gen_pages.py`, rồi commit cả `site/` |
| `brand/` | logo gốc: avatar 1080², banner YouTube, bìa Facebook |

Triển khai: `npx wrangler pages deploy site --project-name nmt-robotics`.

Kênh: [TikTok](https://www.tiktok.com/@nmtrobotics) · [YouTube](https://www.youtube.com/@nmtrobotics) ·
[Facebook](https://www.facebook.com/profile.php?id=61586561933402)
