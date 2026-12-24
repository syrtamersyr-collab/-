// v7 — fully procedural 3D night city. window.renderAt(t) draws an exact, seekable frame.
import * as THREE from 'three';
import { EffectComposer } from 'three/examples/jsm/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/examples/jsm/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/examples/jsm/postprocessing/OutputPass.js';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';

const W = 1080, H = 1920, V3 = THREE.Vector3, NIGHT = location.search.includes('night'); // ?night: v8 look, dark city under a thin band of dawn
let seed = 20261224; const rnd = () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; };
const rr = (a, b) => a + rnd() * (b - a);
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const sm = (a, b, t) => { const x = cl((t - a) / (b - a)); return x * x * x * (x * (x * 6 - 15) + 10); };
const outExpo = x => x >= 1 ? 1 : 1 - Math.pow(2, -10 * x);

const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.15;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.appendChild(renderer.domElement);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(50, W / H, 0.1, 1500);
scene.fog = new THREE.FogExp2(0x24375c, 0.0030);

// ---------- sky ----------
const TOWER = new V3(26, 0, -135), TOP = 58, HERO_H = 17;
const skyMat = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false,
  vertexShader: `varying vec3 d; void main(){ d=normalize(position); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `varying vec3 d;
  float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
  float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
  float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n(p);p=p*2.03+7.;a*=.5;}return s;}
  void main(){ vec3 v=normalize(d); float y=max(v.y,0.);
    float west=pow(max(dot(normalize(vec3(v.x,0.,v.z)),normalize(vec3(-.25,0.,-1.))),0.),2.5);
    vec3 zen=vec3(.010,.026,.085), mid=vec3(.045,.10,.27), hor=mix(vec3(.10,.15,.30),vec3(1.05,.36,.12),west);
    vec3 c=mix(hor,mid,smoothstep(0.,.17,y)); c=mix(c,zen,smoothstep(.12,.62,y));
    float cl=smoothstep(.48,.80,fb(vec2(v.x/(y+.16),v.z/(y+.16))*1.1))*smoothstep(.015,.12,y)*(1.-smoothstep(.3,.7,y));
    c=mix(c,mix(vec3(.10,.12,.24),vec3(.85,.30,.20),west*.8),cl*.34);
    vec2 g=vec2(atan(v.z,v.x)*300.,asin(clamp(v.y,-1.,1.))*300.); vec2 id=floor(g); float r=h(id);
    c+=step(.990,r)*smoothstep(.45,.0,length(fract(g)-.5))*smoothstep(.22,.6,y)*vec3(.7,.8,1.)*.8*fract(r*77.);
    c=mix(vec3(.0176,.0382,.107)*1.,c,smoothstep(-.01,.055,v.y)); ${NIGHT ? 'c*=mix(.10,.95,west*exp(-y*9.)); c+=vec3(1.,.55,.18)*west*west*exp(-y*26.)*.55;' : ''} gl_FragColor=vec4(c,1.); }` });
const sky = new THREE.Mesh(new THREE.SphereGeometry(1000, 48, 32), skyMat); scene.add(sky);
{ const s2 = new THREE.Scene(); s2.add(sky.clone()); const pm = new THREE.PMREMGenerator(renderer);
  scene.environment = pm.fromScene(s2, 0.02, 1, 2000).texture; scene.environmentIntensity = 0.75; }
const key = new THREE.DirectionalLight(0xffa063, 2.1); key.position.set(-55, 42, -95);
const fill = new THREE.DirectionalLight(0xc3d2ff, 1.45); fill.position.set(40, 70, 70);
fill.castShadow = true; fill.shadow.mapSize.set(2048, 2048); fill.shadow.bias = -0.0004; fill.shadow.normalBias = .03;
Object.assign(fill.shadow.camera, { left: -26, right: 26, top: 26, bottom: -26, near: 1, far: 220 });
fill.target.position.set(0, HERO_H, 0); scene.add(key, fill, fill.target);

if (NIGHT) { key.intensity = 1.0; key.color.set(0xffb070); fill.intensity = .20; fill.color.set(0x7f9fff); scene.fog.color.set(0x0b1428); scene.fog.density = .0042; scene.environmentIntensity = .9; }
// ---------- city ----------
const U = { uWave: { value: 0 }, uBase: { value: NIGHT ? .20 : .10 }, uTower: { value: new THREE.Vector2(TOWER.x, TOWER.z) }, uT: { value: 0 } };
const HASH = `float hs(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(vec3(i,1.)),hs(vec3(i+vec2(1,0),1.)),f.x),mix(hs(vec3(i+vec2(0,1),1.)),hs(vec3(i+vec2(1,1),1.)),f.x),f.y);}`;
const bMat = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: .92 });
bMat.onBeforeCompile = s => {
  Object.assign(s.uniforms, U);
  s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>
  varying vec3 vW; flat varying vec3 vN; flat varying vec3 vO;`).replace('#include <begin_vertex>', `#include <begin_vertex>
  vec4 w4=modelMatrix*instanceMatrix*vec4(position,1.); vW=w4.xyz; vN=normal; vO=(instanceMatrix*vec4(0.,0.,0.,1.)).xyz;`);
  s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
  varying vec3 vW; flat varying vec3 vN; flat varying vec3 vO; uniform float uWave,uBase,uT; uniform vec2 uTower; ${HASH}
  float bx(float x,float a,float b,float w){return smoothstep(a-w,a+w,x)-smoothstep(b-w,b+w,x);}`)
  .replace('#include <color_fragment>', `#include <color_fragment>
  float side=step(abs(vN.y),.5); float hz=abs(vN.x)>.5?vW.z-vO.z:vW.x-vO.x;
  float dirt=vn(vW.xz*.7+vW.y*.35)*.5+vn(vec2(hz*2.3,vW.y*.22)+vO.xz)*.5;
  diffuseColor.rgb*=mix(.62,1.08,dirt);
  vec2 g=vec2(hz/2.7+.5,vW.y/3.3); vec2 id=floor(g), f=fract(g); vec2 fw=clamp(fwidth(g),.004,.45);
  float r=hs(vec3(id,vO.x+vO.z*3.1+vN.x*7.+vN.z*13.));
  float win=bx(f.x,.27,.73,fw.x)*bx(f.y,.30,.76,fw.y)*side*step(1.,id.y);
  float fr=bx(f.x,.22,.78,fw.x)*bx(f.y,.25,.81,fw.y)*side*step(1.,id.y);
  float mull=1.-bx(f.x,.485,.515,fw.x);
  float slab=bx(f.y,.0,.055,fw.y)*side;
  diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*1.25,(fr-win)*.8);
  diffuseColor.rgb*=1.-slab*.35;
  diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.02,.03,.05),win);
  diffuseColor.rgb*=mix(1.,.45,side*(1.-smoothstep(0.,7.,vW.y)));
  float dw=length(vW.xz-uTower); float on=smoothstep(uWave,uWave-14.,dw+r*10.);
  float th=mix(uBase,.52,on); float lit=step(r,th);
  float edge=exp(-pow((dw-uWave)/7.,2.))*step(.1,uWave);
  vec3 warm=mix(vec3(1.,.55,.20),vec3(1.,.80,.50),fract(r*37.)); warm=mix(warm,vec3(.55,.80,1.),step(.86,fract(r*91.)));
  float curtain=.45+.55*smoothstep(.0,.35,abs(f.x-.5)+.08*sin(f.x*60.)*(1.-smoothstep(.008,.03,fw.x)));
  vec3 winE=warm*lit*win*mull*(.55+.9*fract(r*53.))*curtain*1.55 + vec3(.25,1.,.32)*edge*win*1.6;`)
  .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
  totalEmissiveRadiance+=winE;`);
};
const std = (c, r = .8, m = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m });
const unit = new THREE.BoxGeometry(1, 1, 1); unit.translate(0, .5, 0);
const lists = {}; const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), UP = new V3(0, 1, 0);
function put(k, x, y, z, sx, sy, sz, ry = 0, c = null, rx = 0) {
  Q.setFromEuler(new THREE.Euler(rx, ry, 0, 'YXZ')); (lists[k] = lists[k] || []).push([M.compose(new V3(x, y, z), Q, new V3(sx, sy, sz)).clone(), c]);
}
const WALLS = [0xb9a88c, 0xa89a84, 0xc4b59a, 0x9d9486, 0xb5a48f, 0xcabfa9, 0x8f897f];
const relays = [];
function roof(x, z, w, d, h, hero) {
  const p = .9, th = .22;
  [[0, d / 2 - th / 2, w, th], [0, -d / 2 + th / 2, w, th], [w / 2 - th / 2, 0, th, d], [-w / 2 + th / 2, 0, th, d]].forEach(([a, b, c, e]) => put('para', x + a, h, z + b, c, p, e, 0, 0xa79a86));
  if (hero) return;
  if (rnd() < .75) put('box', x + rr(-.25, .25) * w, h, z + rr(-.25, .25) * d, rr(2.6, 3.6), 2.7, rr(3, 4.4), 0, 0x9c917f);
  const n = 1 + (rnd() * 4 | 0);
  for (let i = 0; i < n; i++) { const tx = x + rr(-.38, .38) * w, tz = z + rr(-.38, .38) * d, s = rr(.55, .8), y = h + .6;
    put('tank', tx, y, tz, s, rr(1.3, 1.8), s, 0, rnd() < .5 ? 0x9c2a22 : rnd() < .5 ? 0xd9d9d4 : 0x1d1f22); put('box', tx, h, tz, 1.1, .6, 1.1, 0, 0x6e675c); }
  if (rnd() < .4) for (let i = 0; i < 4; i++) put('solar', x + (i - 1.5) * 1.25, h + 1, z - d * .22, 1.15, .06, 2, 0, null, .5);
  if (rnd() < .5) put('box', x + rr(-.4, .4) * w, h, z + rr(-.4, .4) * d, .07, rr(2.5, 5), .07, 0, 0x55504a);
}
const PX = 19, PZ = 21;
for (let i = -17; i <= 17; i++) for (let j = -19; j <= 9; j++) {
  const x = i * PX + ((j % 2) ? 0 : 0) + rr(-.8, .8), z = j * PZ + rr(-.8, .8), hero = i === 0 && j === 0;
  if (Math.hypot(x - TOWER.x, z - TOWER.z) < 14) continue;
  if (rnd() < .035 && !hero && Math.hypot(x, z) > 30) continue;
  const w = hero ? 13 : rr(11.5, 15), d = hero ? 13 : rr(12, 16);
  let h = (3 + (rnd() * 3.4 | 0)) * 3.3 + 1.2; if (rnd() < .07) h += 9.9;
  // keep the hero sight-line to the tower clear
  const along = -z / 135, off = Math.abs(x - TOWER.x * along); if (along > 0 && along < 1 && off < 24) h = Math.min(h, 14.4);
  if (Math.hypot(x, z) < 45 && !hero) h = Math.min(h, 14.4);
  const fx = hero ? 0 : x, fz = hero ? 0 : z; if (hero) h = HERO_H;
  put('bld', fx, 0, fz, w, h, d, 0, WALLS[rnd() * WALLS.length | 0]); roof(fx, fz, w, d, h, hero);
  const dt = Math.hypot(x - TOWER.x, z - TOWER.z);
  if (!hero && dt > 34 && dt < 125 && rnd() < .17) relays.push([x + rr(-3, 3), h, z + rr(-3, 3)]);
}
// parked cars and their lights on the avenue the camera flies down
const lamps = []; for (let z = 176; z > -120; z -= rr(6.2, 11)) { const sd = rnd() < .5 ? -1 : 1, x = 9.5 + sd * 1.45, c = [0xc9ccd0, 0x22262c, 0x7d1f1c, 0x2d4468, 0xe4e2dc][rnd() * 5 | 0];
  put('car', x, .32, z, 1.65, .62, 4.1, 0, c); put('car', x, .9, z + .15, 1.45, .55, 2.2, 0, 0x0c0f14); put('box', x, 0, z, 1.5, .4, 3.4, 0, 0x08090b);
  for (const k of [-.6, .6]) lamps.push([x + k, .72, z + 2.12, sd > 0 ? 0 : 1], [x + k, .72, z - 2.12, sd > 0 ? 1 : 0]); }
const cyl = new THREE.CylinderGeometry(1, 1, 1, 20); cyl.translate(0, .5, 0);
const mats = { bld: bMat, para: std(0xffffff, .95), box: std(0xffffff, .9), tank: std(0xffffff, .55), car: std(0xffffff, .22, .45), solar: std(0x0c1a3a, .18, .6) };
for (const k in lists) { const L = lists[k], im = new THREE.InstancedMesh(k === 'tank' ? cyl : unit, mats[k], L.length);
  L.forEach(([m, c], i) => { im.setMatrixAt(i, m); im.setColorAt(i, new THREE.Color(c ?? 0xffffff)); }); im.castShadow = im.receiveShadow = true; im.frustumCulled = false; scene.add(im); }
const ground = new THREE.Mesh(new THREE.PlaneGeometry(2400, 2400).rotateX(-Math.PI / 2), std(0x15171c, 1)); scene.add(ground);
lamps.forEach(([x, y, z, w]) => { const m = new THREE.Mesh(new THREE.BoxGeometry(.34, .14, .05), new THREE.MeshBasicMaterial({ color: w ? new THREE.Color(5, 4.4, 3.2) : new THREE.Color(5, .25, .15) })); m.position.set(x, y, z); scene.add(m); });
// street lamps as glowing points
{ const pos = []; for (let i = -17; i <= 17; i++) for (let j = -38; j <= 18; j++) pos.push((i + .5) * PX, 6.2, j * PZ / 2);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  scene.add(new THREE.Points(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    vertexShader: `varying float a; void main(){ vec4 v=modelViewMatrix*vec4(position,1.); a=exp(v.z*.0045); gl_PointSize=clamp(1500./-v.z,2.5,70.); gl_Position=projectionMatrix*v; }`,
    fragmentShader: `varying float a; void main(){ float r=length(gl_PointCoord-.5)*2.; float k=exp(-r*r*9.)*1.6+exp(-r*r*3.)*.25*(1.-smoothstep(.8,1.,r)); gl_FragColor=vec4(vec3(1.,.58,.22)*k*a,1.); }` }))); }

// ---------- tower ----------
const bar = (a, b, r) => { const g = new THREE.CylinderGeometry(r, r, a.distanceTo(b), 6); const m = new THREE.Matrix4();
  m.compose(a.clone().lerp(b, .5), new THREE.Quaternion().setFromUnitVectors(UP, b.clone().sub(a).normalize()), new V3(1, 1, 1)); return g.applyMatrix4(m); };
const tower = new THREE.Group(); tower.position.copy(TOWER); scene.add(tower);
{ const A = [], B = [], N = 13; const half = y => 3.6 * Math.pow(1 - y / 66, 1.15) + .55; const cs = [[1, 1], [1, -1], [-1, -1], [-1, 1]];
  for (let i = 0; i < N; i++) { const y0 = i * 50 / N, y1 = (i + 1) * 50 / N, G = (i % 4 < 2) ? A : B;
    const c = (k, y) => new V3(cs[k % 4][0] * half(y), y, cs[k % 4][1] * half(y));
    for (let k = 0; k < 4; k++) { G.push(bar(c(k, y0), c(k, y1), .16), bar(c(k, y0), c(k + 1, y1), .07), bar(c(k + 1, y0), c(k, y1), .07), bar(c(k, y1), c(k + 1, y1), .08)); } }
  B.push(bar(new V3(0, 50, 0), new V3(0, TOP + 3, 0), .13));
  const mk = (g, m) => { const x = new THREE.Mesh(mergeGeometries(g), m); tower.add(x); };
  mk(A, std(0xb8362a, .55, .3)); mk(B, std(0xd8d8d8, .5, .35));
  const plat = new THREE.Mesh(new THREE.CylinderGeometry(2.5, 2.5, .18, 24), std(0x70757c, .6, .5)); plat.position.y = 46; tower.add(plat);
  const white = std(0xe9edf2, .45, .05);
  for (let k = 0; k < 9; k++) { const a = k / 9 * Math.PI * 2, p = new THREE.Mesh(new THREE.BoxGeometry(.5, 2.8, .25), white); p.position.set(Math.sin(a) * 2.5, 48.2, Math.cos(a) * 2.5); p.rotation.y = a; tower.add(p); }
  for (let k = 0; k < 6; k++) { const a = k * 1.9 + .3, y = 33 + k * 2.1, r = half(y) + .5, dr = new THREE.Mesh(new THREE.CylinderGeometry(.75, .75, .5, 28).rotateX(Math.PI / 2), white); dr.position.set(Math.sin(a) * r, y, Math.cos(a) * r); dr.rotation.y = a; tower.add(dr); } }
const AIM = new V3(TOWER.x, 51.5, TOWER.z);
const hub = new THREE.Mesh(new THREE.SphereGeometry(.55, 24, 16), new THREE.MeshBasicMaterial({ color: 0x000000 })); hub.position.copy(AIM); scene.add(hub);
const reds = [61.2, 40, 22].map(y => { const m = new THREE.Mesh(new THREE.SphereGeometry(.32, 12, 8), new THREE.MeshBasicMaterial()); m.position.set(TOWER.x, y, TOWER.z); scene.add(m); return m; });
const hubLight = new THREE.PointLight(0x5bff6a, 0, 60, 1.6); hubLight.position.copy(AIM).add(new V3(0, 0, 4)); scene.add(hubLight);

// ---------- dish: modelled on the client's round solid dish (media/n2, n3, n6) ----------
const LOGO_Y = .60, R = 1.0, DEPTH = .38, zOf = r => DEPTH * (r / R) ** 2, MAST = -.80; // MAST: pole axis behind the bowl
function dish(hero) {
  const g = new THREE.Group(), white = std(0xf1f4f8, .46, .04), seg = hero ? 128 : 28, add = (geo, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); if (hero) o.castShadow = true; g.add(o); return o; };
  const cz = (r1, r2, l, n = 48) => new THREE.CylinderGeometry(r1, r2, l, n).rotateX(Math.PI / 2);
  const pf = [], n = hero ? 32 : 8; for (let i = 0; i <= n; i++) pf.push(new THREE.Vector2(R * i / n, zOf(R * i / n)));
  const pb = pf.map(p => new THREE.Vector2(p.x, p.y - .022)).reverse(); white.side = THREE.DoubleSide;
  add(new THREE.LatheGeometry([...pf, ...pb], seg).rotateX(Math.PI / 2), white); // opens towards +Z
  // front feed: short white cylinder with a wider cup that stands proud of the rim
  add(cz(.105, .12, .60), white, 0, 0, .33); add(cz(.155, .155, .13), white, 0, 0, .60); add(cz(.13, .15, .05), white, 0, 0, .69);
  if (!hero) return g;
  const steel = std(0x9aa1a9, .3, .85), dark = std(0x3a3d42, .5, .4);
  add(new THREE.TorusGeometry(R, .02, 14, 160), white, 0, 0, DEPTH - .01); // rolled lip
  // rear hub: stepped round flange, ribbed cylindrical radio housing
  add(cz(.29, .29, .05, 72), white, 0, 0, -.045); add(cz(.24, .27, .07, 72), white, 0, 0, -.10); add(cz(.15, .165, .34, 56), white, 0, 0, -.29); add(cz(.12, .15, .03, 56), white, 0, 0, -.475);
  for (let k = 0; k < 10; k++) { const a = k / 10 * Math.PI * 2, b = add(new THREE.BoxGeometry(.022, .03, .26), white, Math.sin(a) * .165, Math.cos(a) * .165, -.27); b.rotation.z = -a; }
  // sheet-metal bracket: two tapered cheeks from the flange to the mast, with bolts
  const sh = new THREE.Shape(); sh.moveTo(0, -.20); sh.lineTo(0, .20); sh.lineTo(.30, .17); sh.lineTo(.98, .15); sh.lineTo(.98, -.02); sh.lineTo(.42, -.17); sh.closePath();
  for (const sx of [-1, 1]) { const c = add(new THREE.ExtrudeGeometry(sh, { depth: .022, bevelEnabled: false }).rotateY(Math.PI / 2), white, sx * .20 - .011, 0, -.07);
    for (const [y, z] of [[.06, -.60], [.07, -.94]]) { add(new THREE.CylinderGeometry(.045, .045, .012, 28).rotateZ(Math.PI / 2), steel, sx * .218, y, z); add(new THREE.CylinderGeometry(.028, .028, .05, 6).rotateZ(Math.PI / 2), steel, sx * .235, y, z); } }
  add(new THREE.BoxGeometry(.40, .16, .02), white, 0, .07, -1.02);
  // supplied Makkah logo, untouched, following the back of the bowl, above the hub so nothing covers it
  const tex = new THREE.TextureLoader().load('../../assets/logo/full_c.png'); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 16;
  const lh = .56, lw = lh * 848 / 1239, pg = new THREE.PlaneGeometry(lw, lh, 40, 56), P = pg.attributes.position;
  for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i) + LOGO_Y; P.setXYZ(i, -x, y, zOf(Math.hypot(x, y)) - .030); }
  pg.computeVertexNormals(); { const N = pg.attributes.normal; for (let i = 0; i < N.count; i++) if (N.getZ(i) > 0) N.setXYZ(i, -N.getX(i), -N.getY(i), -N.getZ(i)); }
  const lm = new THREE.MeshStandardMaterial({ map: tex, transparent: true, roughness: .5, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2 });
  g.add(new THREE.Mesh(pg, lm)); return g;
}

const DP = new V3(0, HERO_H + 2.55, -3.4), heroDish = dish(true); heroDish.position.copy(DP); scene.add(heroDish);
{ const pole = new THREE.Mesh(new THREE.CylinderGeometry(.07, .07, 2.62, 48), std(0xc9ced4, .32, .8)); pole.castShadow = true; scene.add(pole);
  heroDish.userData.pole = pole; { const cp = new THREE.Mesh(new THREE.CylinderGeometry(.074, .078, .035, 48), std(0x1b1d20, .5)); cp.position.y = 1.32; pole.add(cp); const fl = new THREE.Mesh(new THREE.CylinderGeometry(.17, .17, .03, 48), pole.material); fl.position.y = -1.07; pole.add(fl); } const base = new THREE.Mesh(new THREE.BoxGeometry(.9, .22, .9), std(0x8d8578, .95)); base.position.y = HERO_H + .11; base.castShadow = base.receiveShadow = true; scene.add(base); heroDish.userData.base = base;
  const cg = pts => new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p => new V3(...p))), 70, .024, 10), std(0x0e0f12, .45));
  const c1 = cg([[0, -.15, -.30], [0, -.34, -.33], [.05, -.62, -.44], [.10, -.90, -.62], [.10, -1.1, -.70]]); heroDish.add(c1);
  const cable = cg([[.10, 1.45, .10], [.10, 1.0, .10], [.10, .5, .10], [.2, .08, .16], [1.2, .04, .3], [2.6, .04, .2]].map(([x, y, z]) => [x, HERO_H + y, z])); scene.add(cable); heroDish.userData.cable = cable;
  // hero roof dressing
  const t = (x, z, c, s = .75) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(s, s, 1.6, 40), std(c, .5)); m.position.set(x, HERO_H + 1.3, z); m.castShadow = m.receiveShadow = true; scene.add(m);
    for (const y of [-.4, 0, .4]) { const q = new THREE.Mesh(new THREE.TorusGeometry(s, .035, 8, 40).rotateX(Math.PI / 2), m.material); q.position.set(x, HERO_H + 1.3 + y, z); scene.add(q); }
    const l = new THREE.Mesh(new THREE.CylinderGeometry(.24, .24, .12, 24), std(0x15171a, .5)); l.position.set(x, HERO_H + 2.16, z); scene.add(l);
    const st = new THREE.Mesh(new THREE.BoxGeometry(1.5, .5, 1.5), std(0x7d766a, .95)); st.position.set(x, HERO_H + .25, z); st.castShadow = st.receiveShadow = true; scene.add(st); };
  t(-4.4, -3.8, 0xa32a22); t(-4.4, -1.6, 0xa32a22); 
  for (let i = 0; i < 3; i++) { const s = new THREE.Mesh(new THREE.BoxGeometry(1.15, .05, 2), std(0x0b1836, .12, .6)); s.position.set(3.1 + i * 1.22 - .6, HERO_H + .95, -.4); s.rotation.x = .5; s.castShadow = true; scene.add(s);
    const f = new THREE.Mesh(new THREE.BoxGeometry(.06, .95, .06), std(0x9aa0a8, .4, .7)); f.position.set(3.1 + i * 1.22 - .6, HERO_H + .5, -1); scene.add(f); } }
if (NIGHT) { const sp = new THREE.SpotLight(0xfff0dc, 34, 22, .16, .8, 1.6); sp.position.set(DP.x - 4.5, DP.y + 1.6, DP.z + 9); sp.target.position.copy(DP); scene.add(sp, sp.target); }
const qAim = (() => { const o = new THREE.Object3D(); o.position.copy(DP); o.lookAt(AIM); return o.quaternion.clone(); })();
const qWrong = new THREE.Quaternion().setFromAxisAngle(UP, -1.75).multiply(qAim).multiply(new THREE.Quaternion().setFromAxisAngle(new V3(1, 0, 0), .42));

// ---------- links: always rooftop dish -> tower ----------
const beamMat = () => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
  uniforms: { p: { value: 0 }, t: { value: 0 }, L: { value: 1 }, k: { value: 1 }, w: { value: 1 }, a: { value: new V3() }, b: { value: new V3() } },
  vertexShader: `uniform vec3 a,b; uniform float w,L; varying vec2 u; varying float vd; void main(){ vec3 c=mix(a,b,position.x); vec3 ax=normalize(b-a); vec3 v=cameraPosition-c; float d=length(v); vec3 s=normalize(cross(ax,v));
    u=vec2(position.x*L,position.y); vd=d; gl_Position=projectionMatrix*viewMatrix*vec4(c+s*position.y*w*(.13+d*.0125),1.); }`,
  fragmentShader: `uniform float p,t,L,k; varying vec2 u; varying float vd; void main(){ float h=p*L; if(u.x>h) discard; float y=abs(u.y);
    float core=exp(-y*y*170.), glow=exp(-y*y*9.)*(1.-smoothstep(.75,1.,y)); float s=fract(u.x/7.-t*3.2); float pk=smoothstep(.62,.95,s)*smoothstep(1.,.95,s);
    float head=exp(-(h-u.x)*.35)*(1.-step(.999,p)*.8);
    vec3 g=vec3(.16,1.,.22); vec3 c=g*glow*.34+mix(g,vec3(1.),.55)*core*(1.1+2.2*pk)+vec3(.7,1.,.75)*head*(core*3.+glow*.9);
    gl_FragColor=vec4(c*k*smoothstep(.25,2.2,vd),1.); }` });
const ribbon = () => { const g = new THREE.PlaneGeometry(1, 2, 160, 1); g.translate(.5, 0, 0); return g; };
function link(a) { const m = beamMat(); m.uniforms.a.value.copy(a); m.uniforms.b.value.copy(AIM); m.uniforms.L.value = a.distanceTo(AIM); const x = new THREE.Mesh(ribbon(), m); x.frustumCulled = false; scene.add(x); return m.uniforms; }
const heroFrom = new V3(0, 0, .72).applyQuaternion(qAim).add(DP), heroLink = link(heroFrom);
relays.sort((a, b) => Math.hypot(a[0] - TOWER.x, a[2] - TOWER.z) - Math.hypot(b[0] - TOWER.x, b[2] - TOWER.z));
const others = relays.slice(0, 26).map(([x, h, z], i) => { const g = dish(false); g.position.set(x, h + 2.6, z); g.scale.setScalar(1.25); g.lookAt(AIM); scene.add(g);
  const p = new THREE.Mesh(new THREE.CylinderGeometry(.07, .07, 2.6, 8), std(0x4e4742, .6, .4)); p.position.set(x, h + 1.3, z); scene.add(p);
  const u = link(new V3(0, 0, .9).applyQuaternion(g.quaternion).add(g.position)); u.w.value = .62; return { u, t0: 8.0 + (i % 6) * .17 }; });
// pulses at the tower antenna, camera-facing
const rings = [0, 1, 2].map(() => { const m = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending, uniforms: { q: { value: 0 }, o: { value: 0 } },
  vertexShader: `varying vec2 v; void main(){ v=uv*2.-1.; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `varying vec2 v; uniform float q,o; void main(){ float r=length(v); float d=(r-q)/.025; float f=exp(-d*d)+.18*smoothstep(q-.35,q,r)*step(r,q); gl_FragColor=vec4(vec3(.25,1.,.32)*f*o,1.); }` })); m.position.copy(AIM); scene.add(m); return m; });

// ---------- camera ----------
const back = new V3(0, 0, -1).applyQuaternion(qAim), right = new V3().crossVectors(new V3(0, 0, 1).applyQuaternion(qAim), UP).normalize(); // right = screen-right when standing behind the dish
const rel = (r, u, b) => DP.clone().addScaledVector(right, r).addScaledVector(UP, u).addScaledVector(back, b);
const dir = AIM.clone().sub(heroFrom).normalize();
const along = s => heroFrom.clone().addScaledVector(dir, s), LEN = heroFrom.distanceTo(AIM);
const headAt = t => cl(Math.pow(cl((t - 4.5) / 3.0), 1.3));
// street-level rush between the buildings, then a climb over the parapet to the dish
const pathA = new THREE.CatmullRomCurve3([new V3(9.3, 5.2, 172), new V3(9.7, 4.6, 120), new V3(9.3, 5.4, 70), new V3(9.6, 9.5, 36), new V3(8.6, 23.5, 19), rel(3.4, 3.2, 12.5), rel(2.4, 1.2, 9.6), rel(2.0, .7, 8.2)], false, 'centripetal');
const pA = t => { const x = cl(t / 4.5); return x < .42 ? .80 * Math.pow(x / .42, 1.12) * .985 : .788 + .212 * (1 - Math.pow(1 - (x - .42) / .58, 3.2)); };
const lookA = [[0, new V3(10.5, 8, 40)], [.9, new V3(10, 9, 10)], [1.75, new V3(10, 19, -30)], [2.7, rel(1.1, .6, 0)], [4.5, rel(1.0, .75, 0)]];
const shake = (t, t0, a, d) => t < t0 ? 0 : a * Math.exp(-(t - t0) * d);
function key3(keys, t) { let i = 0; while (i < keys.length - 2 && t > keys[i + 1][0]) i++; const [a, A] = keys[i], [b, B] = keys[i + 1]; return A.clone().lerp(B, sm(a, b, t)); }
let fov = 50;
function cam(t) {
  const p = new V3(), l = new V3(); fov = 50; let roll = 0;
  if (t < 4.5) { const u = pA(t); p.copy(pathA.getPointAt(cl(u))); l.copy(key3(lookA, t)); if (t < 1.75) l.z = Math.min(l.z, p.z - 45);
    fov = 82 - 34 * sm(1.3, 2.9, t); roll = .16 * Math.sin(t * 2.6) * (1 - sm(1.2, 2.4, t)); }
  else if (t < 8) { const e = sm(4.7, 8.0, t), s = -8.2 + (LEN - 17 + 8.2) * e; const sidew = 2.0 + .9 * sm(4.9, 6.2, t) + 4.6 * sm(6.7, 7.9, t), up = .7 + 3.4 * sm(4.9, 6.6, t) - 5.5 * sm(6.4, 7.7, t);
    p.copy(along(s)).addScaledVector(right, sidew).addScaledVector(UP, up); if (t < 5) p.lerp(rel(2.0, .7, 8.2), 1 - sm(4.5, 5.0, t));
    const l0 = rel(1.0, .75, 0), l1 = along(Math.max(s + 30, 0)), l2 = AIM.clone().add(new V3(0, .6, 0)); l.copy(l0).lerp(l1, sm(4.6, 5.5, t)).lerp(l2, sm(5.6, 7.0, t));
    fov = 48 + 38 * sm(4.7, 5.6, t) - 32 * sm(6.6, 7.7, t); roll = .09 * Math.sin(Math.PI * cl((t - 4.9) / 2.6)); }
  else if (t < 12) { const u = (t - 8) / 2.4, a = .55 + u * .8, r = 62 + 34 * sm(0, 1, u); p.set(TOWER.x + Math.sin(a) * r, 74 + 20 * u, TOWER.z + Math.cos(a) * r); l.set(TOWER.x, 40 - 8 * u, TOWER.z); fov = 54; roll = .03; }
  else { const u = cl((t - 13.8) / 1.8), z = 1 - Math.pow(1 - u, 2); p.copy(rel(-2.1 + 1.95 * z, .95 - .55 * z, 5.4 - 1.9 * z)); l.copy(rel(-.05 * z, .85 - .32 * z, 0)); fov = 47;
    const q = Math.pow(cl((t - 15.45) / .55), 2.4); const c = rel(0, .60, 0); p.lerp(rel(0, .66, .95), q); l.lerp(c, q); }
  camera.position.copy(p); camera.fov = fov; camera.up.set(0, 1, 0); camera.lookAt(l); { const k = shake(t, 4.5, .012, 6) + shake(t, 7.5, .022, 5) + .0028 * (1 - sm(1.2, 2, t)); camera.rotateX(k * Math.sin(t * 71)); camera.rotateY(k * Math.sin(t * 57 + 1)); } camera.rotateZ(roll); camera.updateProjectionMatrix(); camera.updateMatrixWorld();
}

// ---------- composer ----------
const rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 });
const comp = new EffectComposer(renderer, rt); comp.addPass(new RenderPass(scene, camera));
const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .55, .55, .92); comp.addPass(bloom); comp.addPass(new OutputPass());

const upd = t => {
  U.uT.value = t; sky.position.copy(camera.position);
  // dish: sweeps from the wrong heading onto the tower, settles with a small overshoot, locked by 4.4
  let k = 0; if (t > 2.4) { const x = cl((t - 2.4) / 1.9); k = 1 - Math.pow(1 - x, 3) * Math.cos(x * 7.2); } if (t >= 4.3) k = 1;
  heroDish.quaternion.copy(qWrong).slerp(qAim, cl(k, 0, 1)); if (k > 1) heroDish.quaternion.copy(new THREE.Quaternion().setFromAxisAngle(UP, (k - 1) * 1.75)).multiply(qAim);
  const mnt = new V3(0, 0, MAST).applyQuaternion(heroDish.quaternion).add(DP), ud = heroDish.userData;
  // the mast stays put: rotate the dish about it
  const fix = new V3(0, 0, MAST).applyQuaternion(qAim).add(DP); heroDish.position.copy(DP).add(fix).sub(mnt);
  ud.pole.position.set(fix.x, HERO_H + 1.31, fix.z); ud.base.position.x = ud.cable.position.x = fix.x; ud.base.position.z = fix.z; ud.cable.position.z = fix.z;
  heroLink.p.value = headAt(t); heroLink.t.value = t; heroLink.k.value = 1;
  const hit = t >= 7.5 ? 1 : 0, pulse = hit * (.65 + .35 * Math.cos((t - 7.5) * Math.PI * 4));
  hub.visible = !!hit; hub.material.color.setRGB(.6 * pulse, 2.4 * pulse, .75 * pulse); hubLight.intensity = 70 * pulse + 160 * hit * Math.exp(-(t - 7.5) * 4);
  reds.forEach((m, i) => { const b = .25 + .75 * Math.pow(.5 + .5 * Math.cos(t * Math.PI * 2 + i), 4); m.material.color.setRGB(7 * b, .25 * b, .15 * b); });
  U.uWave.value = t < 7.6 ? 0 : 420 * Math.pow(cl((t - 7.6) / 2.6), 1.35);
  others.forEach(o => { const x = cl((t - o.t0) / .5); o.u.p.value = 1 - Math.pow(1 - x, 2.2); o.u.t.value = t; o.u.k.value = .75; });
  rings.forEach((m, i) => { let q = -1; if (t >= 7.5) { q = ((t - 7.5) - i * .333) % 1; if ((t - 7.5) < i * .333) q = -1; } m.visible = q >= 0 && t < 12; if (m.visible) { m.quaternion.copy(camera.quaternion); m.scale.setScalar(t < 8 ? 9 : 16); m.material.uniforms.q.value = .92 * (1 - Math.pow(1 - q, 2)); m.material.uniforms.o.value = 1.3 * (1 - q) ** 1.5; } });
};
// 180-degree shutter: fast sections average several sub-frames
const acc = document.createElement('canvas'); acc.width = W; acc.height = H; const ax = acc.getContext('2d', { alpha: false });
const FW = W * H * 4, sum = new Float32Array(FW);
window.renderAt = (t, q = 1) => { const fast = t < 2.6 || (t > 4.6 && t < 7.9) || t > 15.4, n = q && fast ? (t < 2.6 ? 12 : 8) : 1; sum.fill(0); let im;
  for (let i = 0; i < n; i++) { const u = Math.max(0, t + (i / n) / 60); if (t < 7.5 && u >= 7.5) continue; cam(u); upd(u); comp.render(); if (n === 1) { ax.drawImage(renderer.domElement, 0, 0); return; }
    ax.drawImage(renderer.domElement, 0, 0); im = ax.getImageData(0, 0, W, H); const d = im.data; for (let k = 0; k < FW; k++) sum[k] += d[k] * d[k]; sum.n = (i ? sum.n : 0) + 1; }
  const d = im.data; for (let k = 0; k < FW; k++) d[k] = Math.sqrt(sum[k] / sum.n); ax.putImageData(im, 0, 0); };
window.grab = () => acc.toDataURL('image/jpeg', .97);
window.dbg = () => ({ relays: relays.length, others: others.length, LEN });
THREE.DefaultLoadingManager.onLoad = () => { window.ready = true; };
