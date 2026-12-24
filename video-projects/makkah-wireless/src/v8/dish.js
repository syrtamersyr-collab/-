// The client's round solid dish, shared geometry from v7.
import * as THREE from 'three';
const std = (c, r = .8, m = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m });
const LOGO_Y = .60, R = 1.0, DEPTH = .38, zOf = r => DEPTH * (r / R) ** 2, MAST = -.80; // MAST: pole axis behind the bowl
export function dish(hero, o = {}) {
  const g = new THREE.Group(), white = std(o.color ?? 0xf1f4f8, o.rough ?? .46, .04), seg = hero ? 128 : 28, add = (geo, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); if (hero) o.castShadow = true; g.add(o); return o; };
  const cz = (r1, r2, l, n = 48) => new THREE.CylinderGeometry(r1, r2, l, n).rotateX(Math.PI / 2);
  const pf = [], n = hero ? 32 : 8; for (let i = 0; i <= n; i++) pf.push(new THREE.Vector2(R * i / n, zOf(R * i / n)));
  const pb = pf.map(p => new THREE.Vector2(p.x, p.y - .022)).reverse(); white.side = THREE.DoubleSide;
  add(new THREE.LatheGeometry([...pf, ...pb], seg).rotateX(Math.PI / 2), white); // opens towards +Z
  // front feed: short white cylinder with a wider cup that stands proud of the rim
  add(cz(.105, .12, .60), white, 0, 0, .33); add(cz(.155, .155, .13), white, 0, 0, .60); add(cz(.13, .15, .05), white, 0, 0, .69);
  if (!hero) return g;
  g.userData.nuts = []; const steel = std(0x9aa1a9, .3, .85), dark = std(0x3a3d42, .5, .4);
  add(new THREE.TorusGeometry(R, .02, 14, 160), white, 0, 0, DEPTH - .01); // rolled lip
  // rear hub: stepped round flange, ribbed cylindrical radio housing
  add(cz(.29, .29, .05, 72), white, 0, 0, -.045); add(cz(.24, .27, .07, 72), white, 0, 0, -.10); add(cz(.15, .165, .34, 56), white, 0, 0, -.29); add(cz(.12, .15, .03, 56), white, 0, 0, -.475);
  for (let k = 0; k < 10; k++) { const a = k / 10 * Math.PI * 2, b = add(new THREE.BoxGeometry(.022, .03, .26), white, Math.sin(a) * .165, Math.cos(a) * .165, -.27); b.rotation.z = -a; }
  // sheet-metal bracket: two tapered cheeks from the flange to the mast, with bolts
  const sh = new THREE.Shape(); sh.moveTo(0, -.20); sh.lineTo(0, .20); sh.lineTo(.30, .17); sh.lineTo(.98, .15); sh.lineTo(.98, -.02); sh.lineTo(.42, -.17); sh.closePath();
  for (const sx of [-1, 1]) { const c = add(new THREE.ExtrudeGeometry(sh, { depth: .022, bevelEnabled: false }).rotateY(Math.PI / 2), white, sx * .20 - .011, 0, -.07);
    for (const [y, z] of [[.06, -.60], [.07, -.94]]) { add(new THREE.CylinderGeometry(.045, .045, .012, 28).rotateZ(Math.PI / 2), steel, sx * .218, y, z); g.userData.nuts.push(add(new THREE.CylinderGeometry(.028, .028, .05, 6).rotateZ(Math.PI / 2), steel, sx * .235, y, z)); } }
  add(new THREE.BoxGeometry(.40, .16, .02), white, 0, .07, -1.02);
  if (o.logo === false) return g;
  // supplied Makkah logo, untouched, following the back of the bowl, above the hub so nothing covers it
  const tex = new THREE.TextureLoader().load('../../assets/logo/full_c.png'); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 16;
  const lh = .56, lw = lh * 848 / 1239, pg = new THREE.PlaneGeometry(lw, lh, 40, 56), P = pg.attributes.position;
  for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i) + LOGO_Y; P.setXYZ(i, -x, y, zOf(Math.hypot(x, y)) - .030); }
  pg.computeVertexNormals(); { const N = pg.attributes.normal; for (let i = 0; i < N.count; i++) if (N.getZ(i) > 0) N.setXYZ(i, -N.getX(i), -N.getY(i), -N.getZ(i)); }
  const lm = new THREE.MeshStandardMaterial({ map: tex, transparent: true, roughness: .75, envMapIntensity: .55, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2 });
  g.add(new THREE.Mesh(pg, lm)); return g;
}

