/* Personagens da Costura: desenho recortado em tecido. Devolve o miolo de um SVG de viewBox 0 0 100 100.
   cfg = {c: índice do personagem, p: pele 0-5, h: cabelo 0-7, t: tecido (id do pattern), o: óculos true/false}
   tec(i) devolve o fill do tecido (ex.: "url(#t0)"); claro(i) devolve a cor clara dele. */
export const PELES = ['#F7DCCB', '#EBBE9E', '#D39E77', '#AE7550', '#7E4C31', '#53301F'];
export const CABELOS = ['#211A18', '#4B2E20', '#8B4E2A', '#C75B2E', '#DDAC50', '#B8B2AA', '#EE94AE', '#2F7150'];
export const PERSONAGENS = [
  { n: 'Coque com agulha', p: 1, h: 0, t: 0 }, { n: 'Cachos soltos', p: 3, h: 1, t: 1 }, { n: 'Franja reta', p: 0, h: 2, t: 2, o: true }, { n: 'Trança de lado', p: 2, h: 0, t: 3 },
  { n: 'Lenço na cabeça', p: 4, h: 0, t: 1 }, { n: 'Black power com faixa', p: 5, h: 0, t: 4 }, { n: 'Curtinho', p: 1, h: 5, t: 0, o: true }, { n: 'Longo com flor', p: 0, h: 3, t: 3 },
  { n: 'Boina', p: 2, h: 1, t: 2 }, { n: 'Fone de ouvido', p: 0, h: 6, t: 4 }, { n: 'Raspado com argolas', p: 4, h: 0, t: 2 }, { n: 'Véu', p: 2, h: 0, t: 0 },
  { n: 'Gata', bicho: true, h: 1, t: 2 }, { n: 'Raposa', bicho: true, h: 3, t: 3 }, { n: 'Botão', bicho: true, h: 0, t: 1 }, { n: 'Carretel', bicho: true, h: 0, t: 4 },
];
const esc = (h, f) => '#' + [1, 3, 5].map((i) => Math.round(parseInt(h.slice(i, i + 2), 16) * f).toString(16).padStart(2, '0')).join('');
const el = (x, y, rx, ry, f, a = '') => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${f}" ${a}/>`;
const pa = (d, f, a = '') => `<path d="${d}" fill="${f}" ${a}/>`;
const tr = (d, s, w, a = '') => `<path d="${d}" fill="none" stroke="${s}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${a}/>`;
const FIO = '#D7372B', INK = '#1B1716';
const olhos = (y = 46, d = 9, b = false) => [50 - d, 50 + d].map((x) => (b ? el(x, y, 3.2, 3, '#FBF3E4') : '') + el(x, y, 2, 2.5, INK)).join('');
const OC = tr('M33.5 46.5a7.5 7.5 0 1 0 15 0a7.5 7.5 0 1 0-15 0M51.5 46.5a7.5 7.5 0 1 0 15 0a7.5 7.5 0 1 0-15 0M48.5 45.5q1.5-1.4 3 0M33.5 45l-4-1.5M66.5 45l4-1.5', INK, 1.7);

export function personagem(cfg, tec, claro) {
  const P = PERSONAGENS[cfg.c] || PERSONAGENS[0], pele = PELES[cfg.p ?? P.p ?? 1], h = CABELOS[cfg.h ?? P.h], T = cfg.t ?? P.t, pano = tec(T), hs = esc(h, .78), sombra = ['#E9C0A8', '#D9A583', '#BC855F', '#955F3F', '#683C25', '#432516'][cfg.p ?? P.p ?? 1];
  const oculos = cfg.o ?? P.o;
  const corpo = pa('M12 101Q13 80 37 75.5L63 75.5Q87 80 88 101Z', pano) + tr('M19 101Q20 86 36 81.5M81 101Q80 86 64 81.5', '#fff', 1.3, 'stroke-dasharray="3.5 3" stroke-opacity=".85"');
  const pesc = pa('M42 58H58V75Q58 84 50 84T42 75Z', sombra);
  const cab = pa('M31 41Q31 21 50 21T69 41Q69 55 62 62Q56 67.5 50 67.5T38 62Q31 55 31 41Z', pele);
  const orel = el(30.5, 47, 3.8, 5, pele) + el(69.5, 47, 3.8, 5, pele);
  const sob = P.h === 5 && (cfg.h ?? 5) === 5 ? '#8d877f' : cfg.h === 4 ? esc(h, .7) : (cfg.c === 10 || cfg.c === 4 || cfg.c === 11) ? CABELOS[0] : hs;
  const rosto = tr('M37.5 39.5q3.5-2.3 7-.6M55.5 38.9q3.5-1.7 7 .6', sob, 1.7) + olhos(46, 9, (cfg.p ?? P.p) > 3) + tr('M50 47.5q-2.2 4.5 .6 5', esc(pele, .72), 1.6) + tr('M45 58q5 3.8 10 0', '#A8392F', 1.9) + el(37.5, 53.5, 3.6, 2.3, '#D7372B', 'opacity=".2"') + el(62.5, 53.5, 3.6, 2.3, '#D7372B', 'opacity=".2"');
  const gente = (tras, frente) => tras + corpo + pesc + orel + cab + rosto + (oculos ? OC : '') + frente;
  const topo = pa('M29.5 45Q27 18 50 17.5T70.5 45Q69.5 35 60.5 28.5Q49 38 34 35.5Q30.5 39 29.5 45Z', h);
  const bola = (l, f) => l.map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${f}"/>`).join('');
  switch (cfg.c) {
    case 1: return gente(bola([[27, 32, 11], [24, 46, 11], [26, 60, 10.5], [73, 32, 11], [76, 46, 11], [74, 60, 10.5], [38, 20, 11], [50, 16, 11], [62, 20, 11], [31, 70, 8], [69, 70, 8]], h), bola([[36, 28, 6.5], [45, 25.5, 6.5], [54.5, 25.5, 6.5], [63.5, 28, 6.5]], h) + tr('M22 44q4-3 6 1M74 34q-4 0-4 4M47 14q4-1 5 2M26 58q4-1 4 3M74 58q-4 0-3 4', hs, 1.6));
    case 2: return gente(pa('M25 42Q24 14 50 14T75 42L77 66Q70 70 62 66H38Q30 70 23 66Z', h), pa('M29 43Q27 17 50 17T71 43Q61 37.5 50 37.5T29 43Z', h) + tr('M42 22v13M50 20v16M58 22v13', hs, 1.3));
    case 3: return gente(pa('M27 44Q24 15 50 15T73 44Q74 52 70 56H30Q26 52 27 44Z', h), topo + [[27, 60], [25, 68], [25, 76], [26, 84]].map(([x, y], k) => el(x, y, 6.5 - k * .5, 5.5, k % 2 ? hs : h)).join('') + pa('M22.5 88h8l1.5 9q-5.5 3-11 0Z', h) + tr('M22 88.5h9', FIO, 3));
    case 4: return gente('', pa('M28.5 42Q26 15 50 14.5T71.5 42Q61 31 50 31T28.5 42Z', pano) + tr('M31.5 37.5Q40 28 50 28T68.5 37.5', '#fff', 1.2, 'stroke-dasharray="3 2.6"') + pa('M50 17Q35 14 35 4Q46 2 50 13Q54 2 65 4Q65 14 50 17Z', pano) + pa('M50 17Q43 13 42 8M50 17Q57 13 58 8', 'none', 'stroke="#fff" stroke-width="1.2" stroke-opacity=".8"') + el(50, 15, 4.2, 3.6, pano, 'stroke="#fff" stroke-width="1"') + `<circle cx="29.5" cy="55" r="2.6" fill="#E3A92B"/><circle cx="70.5" cy="55" r="2.6" fill="#E3A92B"/>`);
    case 5: return gente(bola([[50, 30, 28], [28, 38, 14], [72, 38, 14], [33, 20, 14], [67, 20, 14], [50, 13, 13]], h), pa('M31 38Q32 23 50 23T69 38Q60 31 50 31T31 38Z', h) + pa('M29 35.5Q38 24 50 24T71 35.5L69.5 41Q60 31 50 31T30.5 41Z', pano) + tr('M30.5 38Q39 27.5 50 27.5T69.5 38', '#fff', 1.1, 'stroke-dasharray="3 2.6"') + tr('M28 55.5a3.6 3.6 0 1 0 5 0M67 55.5a3.6 3.6 0 1 0 5 0', '#E3A92B', 1.8));
    case 6: return gente('', pa('M28.5 48Q24 17 49 15.5Q74 14 71.5 48L69 42Q68 34 63 30Q55 34 46 30Q42 36 32.5 37Q31 41 30.5 48Z', h) + tr('M46 29q6-1 8-6M34 35q6-1 9-7', hs, 1.4));
    case 7: return gente(pa('M27 42Q24 14 50 14T73 42Q73 66 80 86Q66 92 62 78H38Q34 92 20 86Q27 66 27 42Z', h), pa('M29.5 46Q27 18 50 17.5T70.5 46Q68 32 50 24Q34 31 29.5 46Z', h) + tr('M50 18v6', hs, 1.4) + `<g transform="translate(69 29)">${[0, 72, 144, 216, 288].map((a) => `<ellipse cx="0" cy="-4.6" rx="3" ry="4.2" fill="#F5D67B" transform="rotate(${a})"/>`).join('')}<circle r="2.4" fill="${FIO}"/></g>`);
    case 8: return gente(pa('M27 40Q27 24 50 22T73 40Q79 50 75 60Q77 68 68 68H32Q23 68 25 60Q21 50 27 40Z', h), pa('M29.5 43Q31 32 40 29Q52 33 70.5 43Q71 26 50 23T29.5 43Z', h) + pa('M24 30Q18 14 48 10Q80 8 79 25Q78 31 70 30Q48 25 31 33Q26 34 24 30Z', pano) + tr('M29 29.5Q48 21.5 73 26.5', '#fff', 1.2, 'stroke-dasharray="3 2.6"') + tr('M50 10l1.5-4.5', esc(claro(T), .55), 2.6));
    case 9: return gente(pa('M64 24Q86 20 86 44Q86 58 78 66Q82 48 68 38Z', h) + pa('M28 44Q25 15 50 15T72 44Z', h), topo + tr('M27 45Q23 11 50 10.5T73 45', INK, 3.6) + `<rect x="23" y="41" width="8.5" height="14" rx="4" fill="${FIO}"/><rect x="68.5" y="41" width="8.5" height="14" rx="4" fill="${FIO}"/>`);
    case 10: return gente('', pa('M30 40Q29 19 50 19T70 40Q67 29.5 50 28.5T30 40Z', h, 'opacity=".82"') + tr('M27.5 53.5a5 5 0 1 0 5.5 0M67 53.5a5 5 0 1 0 5.5 0', '#E3A92B', 2));
    case 11: return corpo + pa('M22 52Q20 11 50 10.5T78 52Q80 74 70 84Q50 93 30 84Q20 74 22 52Z', pano) + pa('M33 43Q33 27 50 27T67 43Q67 56 61 62Q55.5 67 50 67T39 62Q33 56 33 43Z', pele) + rosto + (oculos ? OC : '') + tr('M31 44Q31 24.5 50 24.5T69 44Q69 58 61.5 65Q56 69.5 50 69.5T38.5 65Q31 58 31 44', '#fff', 1.2, 'stroke-dasharray="3 2.6"') + tr('M36 72Q50 82 68 70', '#fff', 1.2, 'stroke-opacity=".7"');
    case 12: case 13: {
      const g = cfg.c === 12, cl = '#FBF3E4';
      return corpo + pa(g ? 'M25 48L25 17Q34 19 40 27H60Q66 19 75 17L75 48Q76 70 50 70T25 48Z' : 'M22 44L25 13Q36 19 41 28H59Q64 19 75 13L78 44Q68 62 50 72Q32 62 22 44Z', h) + pa(g ? 'M29 24q5 2 7 6l-7 5ZM71 24q-5 2-7 6l7 5Z' : 'M28 20q6 4 8 9l-8 5ZM72 20q-6 4-8 9l8 5Z', '#EE94AE') + (g ? el(50, 58, 13, 8.5, cl) + tr('M44 28v7M50 27v9M56 28v7', hs, 2.2) + tr('M22 53l11 2M21 60l12-1M78 53l-11 2M79 60l-12-1', INK, 1.2) : pa('M22 44Q38 46 50 58Q62 46 78 44Q68 62 50 72Q32 62 22 44Z', cl)) + olhos(47, 10.5) + (oculos ? OC : '') + pa(g ? 'M47 54h6l-3 3.5Z' : 'M46 66.5q4-3 8 0l-4 4Z', INK) + (g ? tr('M50 57.5q-1 3.5-4.5 3M50 57.5q1 3.5 4.5 3', INK, 1.5) : '') + tr('M36 78Q50 86 64 78', FIO, 3.6) + `<circle cx="50" cy="84" r="4" fill="#E3A92B"/>`;
    }
    case 14: return corpo + `<circle cx="50" cy="43" r="31" fill="${h === CABELOS[0] ? '#E3A92B' : h}"/><circle cx="50" cy="43" r="24.5" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="2"/>` + bola([[42, 36, 4], [58, 36, 4]], INK) + bola([[43.3, 34.7, 1.2], [59.3, 34.7, 1.2]], '#fff') + tr('M40 50q10 9 20 0', FIO, 3.4) + (oculos ? `<g transform="translate(0 -10.5)">${OC}</g>` : '') + tr('M72 65q14 2 12 18', FIO, 2.4);
    case 15: return corpo + `<rect x="27" y="8" width="46" height="11" rx="3.5" fill="#D8B27A"/><rect x="27" y="62" width="46" height="11" rx="3.5" fill="#D8B27A"/><rect x="32" y="19" width="36" height="43" fill="${h === CABELOS[0] ? FIO : h}"/>` + tr('M32 25l36 3M32 56l36 3', '#0004', 1.5) + `<rect x="35" y="31" width="30" height="24" rx="11" fill="#FBF3E4"/>` + olhos(41, 7) + tr('M46 47.5q4 3 8 0', '#A8392F', 1.9) + (oculos ? `<g transform="translate(10 4.5) scale(.8)">${OC}</g>` : '') + tr('M68 57q15 1 12 14t6 14', h === CABELOS[0] ? FIO : h, 2.4);
    default: return gente(`<circle cx="50" cy="12.5" r="11" fill="${h}"/>`, topo + tr('M43 9q6-5 13 0M42 14q8 5 16 0', hs, 1.5) + tr('M33 4L68 21', '#8f8a82', 2.2) + tr('M33 4q-9 0-9 9t-7 9', FIO, 1.8));
  }
}
/* moldura redonda pronta: fundo na cor clara do tecido */
export const avatar = (cfg, tec, claro) => `<svg viewBox="0 0 100 100" role="img" aria-label="${(PERSONAGENS[cfg.c] || PERSONAGENS[0]).n}"><clipPath id="av"><circle cx="50" cy="50" r="50"/></clipPath><g clip-path="url(#av)"><rect width="100" height="100" fill="${claro(((cfg.t ?? 0) + 1) % 5)}"/>${personagem(cfg, tec, claro)}</g></svg>`;
