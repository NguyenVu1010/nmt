"""Writes the static pages of site/ from site/data/*.json (shared head, header, footer in one place).

  python tools/gen_pages.py

The output is committed, so Cloudflare Pages serves site/ as is (no build step there).
Content is data, edit site/data/*.json, not this file:
  company.json   name, mission, domains, values, process, team, contact; legal entity (registered: false until registration)
  services.json  service lines
  projects.json  projects; each gets a card on /du-an/ and its own page /du-an/<slug>/
  series.json    series and episodes (/kien-thuc/, newest episode on /links/)
  links.json     social channels (header icons, /links/, footer)
Pages are plain HTML (no client-side rendering), so search engines read every word.
"""
import json
import shutil
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "site"
SITE = "https://nmt-robotics.pages.dev"


def load(name):
    return json.loads((ROOT / "data" / f"{name}.json").read_text(encoding="utf-8"))


CO = load("company")
SERVICES = load("services")["services"]
PROJECTS = load("projects")["projects"]
SERIES = load("series")["series"]
LINKS = load("links")["links"]
SOCIAL = {l["id"]: l for l in LINKS}
DOMAINS = {d["id"]: d for d in CO["domains"]}

ICON = {
    "tiktok": 'M14 3h3a4 4 0 0 0 4 4v3a7 7 0 0 1-4-1.3V15a6 6 0 1 1-6-6v3.2A2.8 2.8 0 1 0 14 15z',
    "youtube": 'M3 7.5A3.5 3.5 0 0 1 6.5 4h11A3.5 3.5 0 0 1 21 7.5v9a3.5 3.5 0 0 1-3.5 3.5h-11A3.5 3.5 0 0 1 3 16.5zM10 8.5v7l6-3.5z',
    "facebook": 'M12 3C7 3 3 6.6 3 11.1c0 2.5 1.2 4.7 3.2 6.2V21l3-1.7c.9.3 1.8.4 2.8.4 5 0 9-3.6 9-8.1S17 3 12 3zm1 10.6-2.3-2.4-4.4 2.4 4.9-5.2 2.3 2.4 4.4-2.4z',
    "github": 'M8.6 7 3.6 12l5 5 1.5-1.5L6.6 12l3.5-3.5zm6.8 0-1.5 1.5 3.5 3.5-3.5 3.5 1.5 1.5 5-5z',
    "play": 'M7 4v16l13-8z',
    "user": 'M12 12a4.5 4.5 0 1 0 0-9 4.5 4.5 0 0 0 0 9zm0 2c-4.4 0-8 2.2-8 5v2h16v-2c0-2.8-3.6-5-8-5z',
    "chat": 'M4 4h16v12H8l-4 4z',
    "chip": 'M8 3v2H6a1 1 0 0 0-1 1v2H3v2h2v4H3v2h2v2a1 1 0 0 0 1 1h2v2h2v-2h4v2h2v-2h2a1 1 0 0 0 1-1v-2h2v-2h-2v-4h2V8h-2V6a1 1 0 0 0-1-1h-2V3h-2v2h-4V3zm1 6h6v6H9z',
}
HEADER_SOCIAL = ("tiktok", "youtube", "facebook")
NAV = [("/dich-vu/", "Dịch vụ"), ("/du-an/", "Dự án"), ("/kien-thuc/", "Kiến thức"), ("/gioi-thieu/", "Giới thiệu"), ("/lien-he/", "Liên hệ")]
EXT = 'target="_blank" rel="noopener"'


def svg(name, cls=""):
    return f'<svg{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} viewBox="0 0 24 24" aria-hidden="true"><path d="{ICON[name]}"/></svg>'


def legal_line():
    if CO["registered"]:
        L = CO["legal"]
        parts = [L["name"]] + ([f'MST {L["taxId"]}'] if L["taxId"] else []) + ([L["address"]] if L["address"] else [])
        return e(" · ".join(parts))
    return e(CO["unregisteredShort"])


def head(title, desc, path):
    return f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(CO["lockup"])}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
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
    nav = "".join(f'<a href="{h}"{" aria-current=page" if cur.startswith(h) else ""}>{t}</a>' for h, t in NAV)
    social = "".join(f'<a href="{e(SOCIAL[i]["url"])}" {EXT} aria-label="{e(SOCIAL[i]["label"])}" title="{e(SOCIAL[i]["label"])}">{svg(i)}</a>'
                     for i in HEADER_SOCIAL if i in SOCIAL)
    return f'''<header class="top"><div class="wrap">
  <a class="brand" href="/" aria-label="{e(CO["lockup"])}, trang chủ"><img src="/assets/img/mark.svg" alt=""><span class="words"><b>NMT</b><span>ROBOTICS</span></span></a>
  <nav>{nav}</nav>
  <div class="social">{social}</div>
</div></header>
'''


def foot():
    menu = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV) + '<a href="/links/">Mọi link</a>'
    chans = "".join(f'<a href="{e(l["url"])}" {EXT}>{e(l["label"])}</a>' for l in LINKS)
    return f'''<footer><div class="wrap">
  <div class="fgrid">
    <div><a class="brand" href="/"><img src="/assets/img/mark.svg" alt=""><span class="words"><b>NMT</b><span>ROBOTICS</span></span></a>
      <p class="muted" style="margin-top:12px">{e(CO["tagline"])}</p></div>
    <div><h4>NMT</h4>{menu}</div>
    <div><h4>Kênh</h4>{chans}</div>
    <div><h4>Liên hệ</h4><a href="{e(CO["contact"]["messenger"])}" {EXT}>{e(CO["contact"]["messengerLabel"])}</a>
      {f'<a href="mailto:{e(CO["contact"]["email"])}">{e(CO["contact"]["email"])}</a>' if CO["contact"]["email"] else ''}
      {f'<span>{e(CO["contact"]["phone"])}</span>' if CO["contact"]["phone"] else ''}</div>
  </div>
  <div class="legal">© 2026 {e(CO["short"])} · {e(CO["name"])}. {legal_line()}</div>
</div></footer>
</body>
</html>
'''


def page(path, title, desc, body):
    return head(title, desc, path) + top(path) + "<main>\n" + body + "\n</main>\n" + foot()


def hero(eyebrow, h1, lead, buttons=""):
    return f'''<section class="hero"><div class="wrap">
  <div class="eyebrow">{e(eyebrow)}</div>
  <h1>{h1}</h1>
  <p class="lead">{e(lead)}</p>
  {f'<div class="row">{buttons}</div>' if buttons else ''}
</div></section>'''


def contact_btn(label=None, cls="btn primary"):
    return f'<a class="{cls}" href="{e(CO["contact"]["messenger"])}" {EXT}>{e(label or CO["contact"]["messengerLabel"])}</a>'


def status_tag(s):
    return '<span class="tag">định hướng</span>' if s.get("status") == "dinh-huong" else ""


def cta_band(title="Có bài toán robot cần giải?", text="Kể cho NMT nghe bài toán, môi trường vận hành và thời hạn. Trao đổi ban đầu không mất phí."):
    return f'''<section class="dark cta"><div class="wrap">
  <h2>{e(title)}</h2>
  <p class="muted">{e(text)}</p>
  <div class="row">{contact_btn()}<a class="btn ghost" href="/lien-he/">Cách làm việc với NMT</a></div>
</div></section>'''


def domain_cards():
    return '<div class="grid">' + "".join(
        f'<a class="card link" href="/du-an/#{d["id"]}"><div class="n">{d["n"]} · {e(d["name"]).upper()}</div><h3>{e(d["title"])}</h3><p class="muted">{e(d["text"])}</p></a>'
        for d in CO["domains"]) + '</div>'


def service_cards(link=True):
    return '<div class="grid">' + "".join(
        f'<a class="card link" href="/dich-vu/#{s["id"]}"><div class="n">{s["n"]}</div><h3>{e(s["title"])} {status_tag(s)}</h3><p class="muted">{e(s["summary"])}</p></a>'
        for s in SERVICES) + '</div>'


def process_steps():
    return '<ol class="steps">' + "".join(
        f'<li><span class="sn">{i:02d}</span><h3>{e(p["title"])}</h3><p class="muted">{e(p["text"])}</p></li>'
        for i, p in enumerate(CO["process"], 1)) + '</ol>'


def project_card(p):
    media = (f'<img src="{e(p["poster"])}" alt="" loading="lazy">' if p["poster"]
             else f'<div class="ph">{svg("chip")}<span>{e(p["kind"])}</span></div>')
    doms = " ".join(p["domains"])
    tags = "".join(f'<span>{e(DOMAINS[d]["name"])}</span>' for d in p["domains"])
    return f'''<a class="pcard" href="/du-an/{p["slug"]}/" data-domains="{doms}">
  <div class="media">{media}</div>
  <div class="body"><div class="kind">{e(p["kind"])}</div><h3>{e(p["title"])}</h3><p class="muted">{e(p["summary"])}</p><div class="dtags">{tags}</div></div>
</a>'''


def series_block(s, full=True):
    eps = [ep for part in s["parts"] for ep in part["episodes"]]
    out = sum(1 for ep in eps if ep.get("url") or ep.get("short"))
    if not full:
        return f'''<a class="card link" href="/kien-thuc/#{s["id"]}"><div class="n">{e(s["level"]).upper()}</div><h3>{e(s["title"])}</h3><p class="muted">{e(s["summary"])}</p><p class="small">{len(eps)} tập · {out} đã ra</p></a>'''
    parts = ""
    for part in s["parts"]:
        parts += f'<h4>{e(part["title"])}</h4>' if part.get("title") else ""
        parts += f'<p class="muted">{e(part["note"])}</p>' if part.get("note") else ""
        if part["episodes"]:
            parts += "<ol>" + "".join(
                f'<li><span class="num">#{ep["n"]}</span><span class="t">{e(ep["title"])}</span>'
                + (f'<a class="go" href="{e(ep["url"])}" {EXT}>YouTube</a>' if ep.get("url") else "")
                + (f'<a class="go" href="{e(ep["short"])}" {EXT}>Bản ngắn</a>' if ep.get("short") else "")
                + ('' if ep.get("url") or ep.get("short") else '<span class="soon">sắp ra</span>') + "</li>"
                for ep in part["episodes"]) + "</ol>"
    return f'''<div class="series" id="{s["id"]}"><h3>{e(s["title"])} <span class="tag">{e(s["level"])}</span></h3><p class="muted">{e(s["summary"])}</p>{parts}</div>'''


# ---------- pages ----------

def index():
    feats = [p for p in PROJECTS if p.get("featured")][:3]
    stats = [(len(PROJECTS), "dự án công khai"), (len(CO["domains"]), "tầng của một robot"), (len(SERIES), "series kiến thức")]
    strip = "".join(f'<div><b>{v}</b><span>{e(l)}</span></div>' for v, l in stats)
    return page("/", f'{CO["lockup"]} · {CO["name"]}',
                "NMT: giải pháp robot fullstack, từ phần cứng, firmware, ROS 2 đến ứng dụng. Dự án thật, code công khai, số đo kèm nguồn.",
                f'''{hero(CO["name"], "Giải pháp robot fullstack,<br>từ mạch điện đến ứng dụng.",
                    "NMT thiết kế, lập trình và tích hợp robot ở cả bốn tầng: phần cứng, firmware, phần mềm robot và ứng dụng. Năng lực nào cũng có dự án thật, code công khai và số đo kèm nguồn.",
                    contact_btn("Trao đổi bài toán") + '<a class="btn" href="/du-an/">Xem dự án</a>')}
<section class="strip"><div class="wrap"><div class="kpis">{strip}</div></div></section>

<section class="alt"><div class="wrap">
  <div class="eyebrow">Lĩnh vực</div>
  <h2>Bốn tầng của một robot hiện đại</h2>
  <p class="muted">Một đầu mối cho cả bốn tầng, nên các phần khớp với nhau ngay từ thiết kế.</p>
  {domain_cards()}
</div></section>

<section><div class="wrap">
  <div class="eyebrow">Dịch vụ</div>
  <h2>NMT làm gì cho bạn</h2>
  {service_cards()}
  <p class="small" style="margin-top:14px">{e(CO["unregisteredNote"]) if not CO["registered"] else ""}</p>
</div></section>

<section class="alt"><div class="wrap">
  <div class="eyebrow">Dự án</div>
  <div class="headrow"><h2>Đã làm, chạy được, đo được</h2><a href="/du-an/">Tất cả dự án →</a></div>
  <div class="pgrid">{"".join(project_card(p) for p in feats)}</div>
</div></section>

<section><div class="wrap">
  <div class="eyebrow">Quy trình</div>
  <h2>Làm việc với NMT</h2>
  {process_steps()}
</div></section>

<section class="alt"><div class="wrap">
  <div class="eyebrow">Kiến thức</div>
  <div class="headrow"><h2>Học robotics theo lộ trình</h2><a href="/kien-thuc/">Tất cả series →</a></div>
  <div class="grid">{"".join(series_block(s, False) for s in SERIES)}</div>
</div></section>
{cta_band()}''')


def services_page():
    blocks = "".join(f'''<div class="svc" id="{s["id"]}">
  <div><div class="n">{s["n"]}</div><h2>{e(s["title"])} {status_tag(s)}</h2><p class="lead2">{e(s["summary"])}</p>
    <p><b>Phù hợp với:</b> {e(s["for"])}</p></div>
  <div class="card"><h4>Bàn giao</h4><ul class="ticks">{"".join(f"<li>{e(x)}</li>" for x in s["deliverables"])}</ul></div>
</div>''' for s in SERVICES)
    note = f'<p class="small">{e(CO["unregisteredNote"])}</p>' if not CO["registered"] else ""
    return page("/dich-vu/", f'Dịch vụ · {CO["lockup"]}', "Phát triển robot trọn gói, firmware, ROS 2, tích hợp và đào tạo robotics.",
                f'''{hero("Dịch vụ", "Từ ý tưởng đến robot chạy được", "Ba dòng dịch vụ, cùng một cách làm: mô phỏng trước, robot thật sau, nghiệm thu bằng số đo.", contact_btn("Trao đổi bài toán"))}
<section class="alt"><div class="wrap">{blocks}{note}</div></section>
<section><div class="wrap"><div class="eyebrow">Quy trình</div><h2>Bốn bước làm việc</h2>{process_steps()}</div></section>
{cta_band()}''')


def projects_page():
    chips = '<button class="on" data-filter="all">Tất cả</button>' + "".join(
        f'<button data-filter="{d["id"]}" id="{d["id"]}">{e(d["name"])}</button>' for d in CO["domains"])
    return page("/du-an/", f'Dự án · {CO["lockup"]}', "Dự án robot của NMT: định vị và lập bản đồ, điều khiển tay máy, firmware thời gian thực. Code công khai, số đo kèm nguồn.",
                f'''{hero("Dự án", "Code thật, số đo thật", "Mỗi dự án ghi rõ bài toán, cách làm, số đo kèm điều kiện và nguồn. Lọc theo lĩnh vực.")}
<section class="alt"><div class="wrap">
  <div class="filters" role="group" aria-label="Lọc theo lĩnh vực">{chips}</div>
  <div class="pgrid" data-projects>{"".join(project_card(p) for p in PROJECTS)}</div>
</div></section>
{cta_band("Cần một hệ tương tự?", "Các dự án trên là nền để NMT làm hệ cho bài toán của bạn.")}''')


def project_page(p):
    others = [o for o in PROJECTS if o["slug"] != p["slug"]][:3]
    media = (f'<video src="{e(p["video"])}" poster="{e(p["poster"])}" controls muted loop playsinline preload="metadata"></video>' if p["video"]
             else f'<div class="ph big">{svg("chip")}<span>{e(p["kind"])}</span></div>')
    stats = ('<div class="stats">' + "".join(f'<div class="stat"><b>{e(s["v"])}</b><span>{e(s["l"])}</span></div>' for s in p["stats"]) + "</div>"
             + f'<p class="src">Nguồn: {e(p["source"])}</p>') if p["stats"] else ""
    btns = (f'<a class="btn primary" href="{e(p["repo"])}" {EXT}>Code trên GitHub ↗</a>' if p["repo"] else "") + \
           (f'<a class="btn ghost" href="/kien-thuc/#{p["series"]}">Series giảng hệ này</a>' if p.get("series") else "")
    tags = "".join(f'<a href="/du-an/#{d}">{e(DOMAINS[d]["name"])}</a>' for d in p["domains"])
    return page(f'/du-an/{p["slug"]}/', f'{p["title"]} · {CO["lockup"]}', p["summary"],
                f'''<section class="hero"><div class="wrap">
  <p class="crumb"><a href="/du-an/">Dự án</a> / {e(p["kind"])}</p>
  <h1>{e(p["title"])}</h1>
  <p class="lead">{e(p["summary"])}</p>
  <div class="dtags">{tags}</div>
</div></section>
<section class="dark"><div class="wrap"><div class="project">
  {media}
  <div>{stats}<div class="chips">{"".join(f"<span>{e(x)}</span>" for x in p["stack"])}</div>
    {f'<div class="row" style="margin-top:18px">{btns}</div>' if btns else ''}</div>
</div></div></section>
<section><div class="wrap two">
  <div><div class="eyebrow">Bài toán</div><p class="lead2">{e(p["problem"])}</p></div>
  <div><div class="eyebrow">Cách làm</div><ul class="ticks">{"".join(f"<li>{e(a)}</li>" for a in p["approach"])}</ul></div>
</div></section>
<section class="alt"><div class="wrap"><div class="headrow"><h2>Dự án khác</h2><a href="/du-an/">Tất cả →</a></div>
  <div class="pgrid">{"".join(project_card(o) for o in others)}</div></div></section>
{cta_band("Cần một hệ tương tự?", "Kể bài toán của bạn, NMT đề xuất cách làm và cách đo kết quả.")}''')


def knowledge_page():
    chans = "".join(f'<a class="btn" href="{e(SOCIAL[i]["url"])}" {EXT}>{svg(i, "bi")} {e(SOCIAL[i]["label"])}</a>' for i in ("youtube", "tiktok") if i in SOCIAL)
    return page("/kien-thuc/", f'Kiến thức · {CO["lockup"]}', "Các series robotics của NMT: lộ trình, tập đã ra và tập sắp ra; bản đầy đủ trên YouTube, bản ngắn trên TikTok.",
                f'''{hero("Kiến thức", "Học robotics theo lộ trình", "Mỗi tập có bản đầy đủ trên YouTube và bản ngắn trên TikTok, Shorts, Reels. Giảng trên hệ thống thật, có code và số đo.", chans)}
<section class="alt"><div class="wrap">{"".join(series_block(s) for s in SERIES)}</div></section>
{cta_band("Đào tạo cho trường hoặc doanh nghiệp?", "NMT định hướng khóa học và workshop dựa trên các series này.")}''')


def about_page():
    vals = "".join(f'<div class="card"><h3>{e(v["title"])}</h3><p class="muted">{e(v["text"])}</p></div>' for v in CO["values"])
    team = "".join(f'''<div class="person"><img src="/assets/img/avatar-512.png" alt=""><div><h3>{e(t["name"])}</h3><div class="kind">{e(t["role"])}</div>
      <p class="muted">{e(t["text"])}</p>{f'<a href="{e(t["url"])}" {EXT}>{e(t["urlLabel"])} ↗</a>' if t.get("url") else ''}</div></div>''' for t in CO["team"])
    if CO["registered"]:
        L = CO["legal"]
        rows = [("Tên doanh nghiệp", L["name"]), ("Mã số thuế", L["taxId"]), ("Địa chỉ", L["address"]), ("Người đại diện", L["representative"])]
        legal = '<table class="kv">' + "".join(f"<tr><th>{k}</th><td>{e(v)}</td></tr>" for k, v in rows if v) + "</table>"
    else:
        legal = f'<p class="muted">{e(CO["unregisteredNote"])}</p>'
    return page("/gioi-thieu/", f'Giới thiệu · {CO["lockup"]}', f'{CO["short"]} ({CO["name"]}): sứ mệnh, giá trị, đội ngũ.',
                f'''{hero("Giới thiệu", f'{e(CO["short"])} · {e(CO["name"])}', CO["mission"])}
<section class="alt"><div class="wrap"><div class="eyebrow">Giá trị</div><h2>Cách NMT làm việc</h2><div class="grid">{vals}</div></div></section>
<section><div class="wrap"><div class="eyebrow">Lĩnh vực</div><h2>Bốn tầng</h2>{domain_cards()}</div></section>
<section class="alt"><div class="wrap"><div class="eyebrow">Đội ngũ</div><h2>Con người</h2>{team}</div></section>
<section><div class="wrap"><div class="eyebrow">Pháp lý</div><h2>Thông tin đơn vị</h2>{legal}</div></section>
{cta_band()}''')


def contact_page():
    c = CO["contact"]
    ways = f'<a class="linkbtn hot" href="{e(c["messenger"])}" {EXT}><span class="ic">{svg("chat")}</span><span><b>{e(c["messengerLabel"])}</b><small>{e(c["responseTime"])}</small></span></a>'
    if c["email"]:
        ways += f'<a class="linkbtn" href="mailto:{e(c["email"])}"><span class="ic">{svg("chat")}</span><span><b>Email</b><small>{e(c["email"])}</small></span></a>'
    ways += "".join(f'<a class="linkbtn" href="{e(l["url"])}" {EXT}><span class="ic">{svg(l["id"])}</span><span><b>{e(l["label"])}</b><small>{e(l["handle"])}</small></span></a>' for l in LINKS)
    brief = ["Bài toán: robot cần làm gì, ở đâu, trong môi trường nào", "Hiện có gì: phần cứng, code, đội kỹ thuật", "Thời hạn và mốc quan trọng", "Ngân sách dự kiến (nếu có)"]
    return page("/lien-he/", f'Liên hệ · {CO["lockup"]}', "Liên hệ NMT qua fanpage: trao đổi bài toán robot, hợp tác, đào tạo.",
                f'''{hero("Liên hệ", "Trao đổi với NMT", "Nhắn fanpage là cách nhanh nhất. Trao đổi ban đầu không mất phí.")}
<section class="alt"><div class="wrap two">
  <div><h2>Kênh liên hệ</h2><div class="stack">{ways}</div></div>
  <div class="card"><h3>Tin nhắn đầu tiên nên có</h3><ul class="ticks">{"".join(f"<li>{e(b)}</li>" for b in brief)}</ul>
    <p class="small" style="margin-top:16px">{e(CO["unregisteredNote"]) if not CO["registered"] else legal_line()}</p></div>
</div></section>''')


def links_page():
    eps = [dict(ep, series=s["title"]) for s in SERIES for part in s["parts"] for ep in part["episodes"] if ep.get("url")]
    latest = eps[-1] if eps else None

    def btn(icon, url, title, note, hot=False, ext=True):
        return f'<a class="linkbtn{" hot" if hot else ""}" href="{e(url)}"{" " + EXT if ext else ""}><span class="ic">{svg(icon)}</span><span><b>{e(title)}</b><small>{e(note)}</small></span></a>'
    first = (btn("play", latest["url"], f'Tập mới nhất: {latest["title"]}', f'{latest["series"]} · tập {latest["n"]}', True) if latest
             else btn("play", "/kien-thuc/", "Series SLAM từ A–Z", "Tập đầu tiên sắp ra mắt · xem lộ trình", True, False))
    rest = "".join(btn(l["id"], l["url"], l["label"], f'{l["handle"]} · {l["note"]}') for l in LINKS)
    rest += btn("chip", "/", "Web NMT", "Dịch vụ, dự án, kiến thức", ext=False)
    rest += btn("chat", CO["contact"]["messenger"], "Liên hệ", CO["contact"]["messengerLabel"])
    return head(f'{CO["lockup"]} · mọi link', "TikTok, YouTube, fanpage, GitHub và tập mới nhất của NMT Robotics.", "/links/") + f'''<main class="links">
  <img class="avatar" src="/assets/img/avatar-512.png" alt="Logo {e(CO["lockup"])}">
  <h1>{e(CO["lockup"])}</h1>
  <p class="muted">{e(CO["tagline"])}</p>
  <div class="stack">{first}{rest}</div>
  <p class="muted" style="font-size:13px">© 2026 {e(CO["short"])} · {e(CO["name"])}</p>
</main>
</body>
</html>
'''


def not_found():
    return page("/404", f'Không tìm thấy · {CO["lockup"]}', "Trang không tồn tại.",
                hero("404", "Không tìm thấy trang", "Link có thể đã đổi. Mọi link của NMT nằm ở một chỗ.",
                     '<a class="btn primary" href="/links/">Mọi link</a><a class="btn" href="/">Trang chủ</a>'))


if __name__ == "__main__":
    pages = {"index.html": index(), "dich-vu/index.html": services_page(), "du-an/index.html": projects_page(),
             "kien-thuc/index.html": knowledge_page(), "gioi-thieu/index.html": about_page(), "lien-he/index.html": contact_page(),
             "links/index.html": links_page(), "404.html": not_found()}
    for p in PROJECTS:
        pages[f'du-an/{p["slug"]}/index.html'] = project_page(p)
    shutil.rmtree(ROOT / "series", ignore_errors=True)
    for rel, html in pages.items():
        f = ROOT / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(html, encoding="utf-8", newline="\n")
    (ROOT / "_headers").write_text("/assets/*\n  Cache-Control: public, max-age=604800\n/data/*\n  Cache-Control: public, max-age=300\n", encoding="utf-8", newline="\n")
    (ROOT / "_redirects").write_text("/bio /links/ 301\n/l /links/ 301\n/series /kien-thuc/ 301\n/series/ /kien-thuc/ 301\n", encoding="utf-8", newline="\n")
    print("wrote", len(pages), "pages")
