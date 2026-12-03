// Renkli İstanbul sahnesi (SVG). w x h kutusunu doldurur. Telifsiz, el çizimi.
function istanbulSahne(w, h, opt = {}) {
  const sea = opt.sea ?? 0.72;          // denizin başladığı yükseklik oranı
  const sy = Math.round(h * sea);
  let s = 1234;
  const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const houses = ['#e9b872', '#d9805b', '#f2d8a7', '#c9644a', '#efe1c4', '#e7a45a', '#b8553f', '#f5c98a'];
  let city = '';
  // arka sıra evler
  for (let x = -20; x < w; x += 34 + rnd() * 26) {
    const bw = 30 + rnd() * 36, bh = 40 + rnd() * 70, c = houses[Math.floor(rnd() * houses.length)];
    city += `<rect x="${x}" y="${sy - bh}" width="${bw}" height="${bh}" fill="${c}" opacity=".55"/>`;
  }
  // ön sıra evler + pencereler + çatılar
  for (let x = -10; x < w; x += 46 + rnd() * 30) {
    const bw = 44 + rnd() * 34, bh = 34 + rnd() * 56, c = houses[Math.floor(rnd() * houses.length)], top = sy - bh;
    city += `<rect x="${x}" y="${top}" width="${bw}" height="${bh}" fill="${c}"/>`;
    city += `<path d="M${x - 3} ${top} L${x + bw / 2} ${top - 16} L${x + bw + 3} ${top} Z" fill="#a8452f"/>`;
    for (let wy = top + 10; wy < sy - 12; wy += 16)
      for (let wx = x + 7; wx < x + bw - 10; wx += 14)
        city += `<rect x="${wx}" y="${wy}" width="6" height="8" fill="#5a4636" opacity=".45"/>`;
  }
  const mosque = (cx, sc, col) => {
    const b = sy;
    return `<g fill="${col}">
      <rect x="${cx - 70 * sc}" y="${b - 60 * sc}" width="${140 * sc}" height="${60 * sc}"/>
      <path d="M${cx - 52 * sc} ${b - 60 * sc} a${52 * sc} ${52 * sc} 0 0 1 ${104 * sc} 0z"/>
      <path d="M${cx - 92 * sc} ${b - 34 * sc} a${26 * sc} ${26 * sc} 0 0 1 ${52 * sc} 0z"/>
      <path d="M${cx + 40 * sc} ${b - 34 * sc} a${26 * sc} ${26 * sc} 0 0 1 ${52 * sc} 0z"/>
      <rect x="${cx - 112 * sc}" y="${b - 150 * sc}" width="${8 * sc}" height="${150 * sc}"/><path d="M${cx - 114 * sc} ${b - 150 * sc} l${6 * sc} ${-26 * sc} l${6 * sc} ${26 * sc}z"/>
      <rect x="${cx + 104 * sc}" y="${b - 150 * sc}" width="${8 * sc}" height="${150 * sc}"/><path d="M${cx + 102 * sc} ${b - 150 * sc} l${6 * sc} ${-26 * sc} l${6 * sc} ${26 * sc}z"/>
      <rect x="${cx - 2 * sc}" y="${b - 128 * sc}" width="${4 * sc}" height="${18 * sc}"/></g>`;
  };
  const galata = (cx, sc) => {
    const b = sy;
    return `<g><rect x="${cx - 26 * sc}" y="${b - 170 * sc}" width="${52 * sc}" height="${170 * sc}" fill="#e8d3a8"/>
      <rect x="${cx - 26 * sc}" y="${b - 170 * sc}" width="${18 * sc}" height="${170 * sc}" fill="#d6bc8a"/>
      <rect x="${cx - 31 * sc}" y="${b - 178 * sc}" width="${62 * sc}" height="${10 * sc}" fill="#a8452f"/>
      ${[0, 1, 2].map(i => `<rect x="${cx - 18 * sc + i * 14 * sc}" y="${b - 160 * sc}" width="${7 * sc}" height="${14 * sc}" fill="#5a4636" opacity=".6"/>`).join('')}
      <path d="M${cx - 30 * sc} ${b - 178 * sc} L${cx} ${b - 236 * sc} L${cx + 30 * sc} ${b - 178 * sc} Z" fill="#7a3d2f"/></g>`;
  };
  // Dalgalar
  let waves = '';
  for (let y = sy + 26; y < h; y += 30)
    for (let x = (y / 30 % 2) * 40; x < w; x += 90)
      waves += `<path d="M${x} ${y} q12 -7 24 0" stroke="#ffffff" stroke-opacity=".45" stroke-width="3" fill="none" stroke-linecap="round"/>`;
  const gulls = [[0.18, 0.18], [0.24, 0.13], [0.62, 0.22]].map(([a, b]) =>
    `<path d="M${w * a} ${h * b} q10 -10 20 0 q10 -10 20 0" stroke="#3d5a6c" stroke-width="3.5" fill="none" stroke-linecap="round"/>`).join('');
  return `<svg viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" style="position:absolute;inset:0" aria-hidden="true">
    <defs><linearGradient id="gk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7cc4ec"/><stop offset=".65" stop-color="#cfe9f5"/><stop offset="1" stop-color="#fde7c4"/></linearGradient>
    <linearGradient id="dz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2aa3b8"/><stop offset="1" stop-color="#1b6f8f"/></linearGradient>
    <radialGradient id="gn"><stop offset="0" stop-color="#fff6d6"/><stop offset=".5" stop-color="#ffd970"/><stop offset="1" stop-color="#ffd970" stop-opacity="0"/></radialGradient></defs>
    <rect width="${w}" height="${sy}" fill="url(#gk)"/>
    <circle cx="${w * (opt.sunX ?? 0.84)}" cy="${h * (opt.sunY ?? 0.2)}" r="${w * 0.13}" fill="url(#gn)"/><circle cx="${w * (opt.sunX ?? 0.84)}" cy="${h * (opt.sunY ?? 0.2)}" r="${w * 0.045}" fill="#ffe08a"/>
    <path d="M0 ${sy - h * 0.16} C ${w * 0.2} ${sy - h * 0.24}, ${w * 0.45} ${sy - h * 0.12}, ${w * 0.65} ${sy - h * 0.19} S ${w} ${sy - h * 0.14}, ${w} ${sy - h * 0.17} V ${sy} H 0 Z" fill="#9cc7a4" opacity=".7"/>
    <path d="M0 ${sy - h * 0.09} C ${w * 0.3} ${sy - h * 0.15}, ${w * 0.6} ${sy - h * 0.06}, ${w} ${sy - h * 0.11} V ${sy} H 0 Z" fill="#7fb38e" opacity=".8"/>
    ${city}
    ${mosque(w * 0.30, w / 1080 * 1.0, '#c98a5b')}${galata(w * 0.62, w / 1080 * 0.95)}${mosque(w * 0.86, w / 1080 * 0.7, '#b9784c')}
    <rect y="${sy}" width="${w}" height="${h - sy}" fill="url(#dz)"/>${waves}
    <path d="M${w * 0.1} ${sy + (h - sy) * 0.45} h120 l-14 22 h-92 z" fill="#ffffff"/><rect x="${w * 0.1 + 28}" y="${sy + (h - sy) * 0.45 - 22}" width="56" height="22" fill="#f2f2f2"/><rect x="${w * 0.1 + 44}" y="${sy + (h - sy) * 0.45 - 40}" width="10" height="18" fill="#c8102e"/>
    ${gulls}</svg>`;
}
