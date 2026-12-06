// Renders links and series from /data/site.json into elements marked data-links, data-series, data-latest, data-contact.
const ICONS = {
  tiktok: '<path d="M14 3h3a4 4 0 0 0 4 4v3a7 7 0 0 1-4-1.3V15a6 6 0 1 1-6-6v3.2A2.8 2.8 0 1 0 14 15z"/>',
  youtube: '<path d="M3 7.5A3.5 3.5 0 0 1 6.5 4h11A3.5 3.5 0 0 1 21 7.5v9a3.5 3.5 0 0 1-3.5 3.5h-11A3.5 3.5 0 0 1 3 16.5zM10 8.5v7l6-3.5z"/>',
  facebook: '<path d="M12 3C7 3 3 6.6 3 11.1c0 2.5 1.2 4.7 3.2 6.2V21l3-1.7c.9.3 1.8.4 2.8.4 5 0 9-3.6 9-8.1S17 3 12 3zm1 10.6-2.3-2.4-4.4 2.4 4.9-5.2 2.3 2.4 4.4-2.4z"/>',
  github: '<path d="M8.6 7 3.6 12l5 5 1.5-1.5L6.6 12l3.5-3.5zm6.8 0-1.5 1.5 3.5 3.5-3.5 3.5 1.5 1.5 5-5z"/>',
  play: '<path d="M7 4v16l13-8z"/>',
  user: '<path d="M12 12a4.5 4.5 0 1 0 0-9 4.5 4.5 0 0 0 0 9zm0 2c-4.4 0-8 2.2-8 5v2h16v-2c0-2.8-3.6-5-8-5z"/>',
  chat: '<path d="M4 4h16v12H8l-4 4z"/>',
};
const icon = (id) => `<span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true">${ICONS[id] || ICONS.play}</svg></span>`;
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
const linkBtn = (id, url, title, note, hot = false) =>
  `<a class="linkbtn${hot ? ' hot' : ''}" href="${esc(url)}" target="_blank" rel="noopener">${icon(id)}<span><b>${esc(title)}</b><small>${esc(note)}</small></span></a>`;

const latest = (data) => {
  const eps = data.series.flatMap((s) => s.parts.flatMap((p) => p.episodes.map((e) => ({...e, series: s.title}))));
  return eps.filter((e) => e.url).pop();
};

const render = (data) => {
  document.querySelectorAll('[data-latest]').forEach((el) => {
    const e = latest(data);
    el.innerHTML = e
      ? linkBtn('play', e.url, `Tập mới nhất: ${e.title}`, `${e.series} · tập ${e.n}`, true)
      : linkBtn('play', '/series/', 'Series SLAM từ A–Z', 'Tập đầu tiên sắp ra mắt · xem lộ trình', true);
  });
  document.querySelectorAll('[data-links]').forEach((el) => {
    el.innerHTML = data.links.map((l) => linkBtn(l.id, l.url, l.label, `${l.handle} · ${l.note}`)).join('') +
      linkBtn('user', data.founder.url, 'Người sáng lập', `${data.founder.name} · portfolio`) +
      linkBtn('chat', data.contact.url, 'Liên hệ', data.contact.label);
  });
  document.querySelectorAll('[data-contact]').forEach((el) => { el.href = data.contact.url; });
  document.querySelectorAll('[data-series]').forEach((el) => {
    el.innerHTML = data.series.map((s) => `
      <div class="series" id="${esc(s.id)}">
        <h3>${esc(s.title)} <span class="tag">${esc(s.level)}</span></h3>
        <p class="muted">${esc(s.summary)}</p>
        ${s.parts.map((p) => `
          ${p.title ? `<h4>${esc(p.title)}</h4>` : ''}
          ${p.note ? `<p class="muted">${esc(p.note)}</p>` : ''}
          ${p.episodes.length ? `<ol>${p.episodes.map((e) => `
            <li><span class="num">#${e.n}</span><span class="t">${esc(e.title)}</span>
              ${e.url ? `<a class="go" href="${esc(e.url)}" target="_blank" rel="noopener">YouTube</a>` : ''}
              ${e.short ? `<a class="go" href="${esc(e.short)}" target="_blank" rel="noopener">Bản ngắn</a>` : ''}
              ${!e.url && !e.short ? '<span class="soon">sắp ra</span>' : ''}
            </li>`).join('')}</ol>` : ''}
        `).join('')}
      </div>`).join('');
  });
};

fetch('/data/site.json').then((r) => r.json()).then(render).catch(() => {
  document.querySelectorAll('[data-series],[data-links]').forEach((el) => { el.textContent = 'Không tải được dữ liệu, thử tải lại trang.'; });
});
