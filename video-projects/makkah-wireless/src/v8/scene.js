// v8 — "eclipse": a planet edge in the dark, sunrise behind it, and it turns out to be the Makkah dish. window.renderAt(t) is exact and seekable.
import * as THREE from 'three';
import { EffectComposer } from 'three/examples/jsm/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/examples/jsm/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/examples/jsm/postprocessing/OutputPass.js';
import { dish } from './dish.js';
const W = 1080, H = 1920, V3 = THREE.Vector3, cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), sm = (a, b, t) => { const x = cl((t - a) / (b - a)); return x * x * x * (x * (x * 6 - 15) + 10); };
const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true }); renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05; document.body.appendChild(renderer.domElement);
const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(40, W / H, .02, 400); scene.background = new THREE.Color(0x010206);
{ const e = new THREE.Scene(); e.background = new THREE.Color(0x05070c); const box = (x, y, z, w, h, c, k) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(k), side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); e.add(m); };
  box(-3, 3, -8, 1.3, 9, 0xfff0dc, 7); box(6, 1, -6, .6, 9, 0xbcd2ff, 5); box(0, 9, -2, 10, 1.4, 0xffe6c4, 1.6); box(-8, 0, 3, 2, 8, 0x5a86ff, 2); scene.environment = new THREE.PMREMGenerator(renderer).fromScene(e, .015).texture; }
const NOISE = `float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);} float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);} float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n(p);p=p*2.07+9.;a*=.5;}return s;}`;
const sky = new THREE.Mesh(new THREE.SphereGeometry(200, 48, 32), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, vertexShader: `varying vec3 d; void main(){ d=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `varying vec3 d; ${NOISE} void main(){ vec3 v=normalize(d); vec2 p=v.xy*2.2; float f=fb(p*1.3+fb(p*2.)); vec3 c=vec3(.0012,.003,.010)+vec3(.006,.016,.050)*smoothstep(.35,.95,f);
  for(int k=0;k<2;k++){ float s=k==0?190.:90.; vec2 g=v.xy*s, id=floor(g); float r=h(id+float(k)*17.); vec2 o=vec2(h(id+3.),h(id+7.))*.6+.2; c+=step(.972,r)*exp(-dot(fract(g)-o,fract(g)-o)*(k==0?90.:160.))*mix(vec3(.6,.75,1.),vec3(1.,.85,.7),h(id+1.))*(.15+.9*pow(h(id+5.),4.)); }
  gl_FragColor=vec4(c,1.); }` })); scene.add(sky);
// ---- the dish, its paint in shadow; the rim catches the sun behind it
const U = { sun: { value: new THREE.Vector2(0, .8) }, rim: { value: 1 }, cor: { value: 1 }, t: { value: 0 }, flare: { value: 1 }, shp: { value: 1 }, pl: { value: 1 }, sw: { value: -1 }, sa: { value: 0 } };
const g = dish(true); scene.add(g); const seen = new Set();
g.traverse(o => { if (!o.isMesh || seen.has(o.material)) return; seen.add(o.material); const bowl = o.geometry.type === 'LatheGeometry';
  o.material.onBeforeCompile = s => { Object.assign(s.uniforms, U); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vP;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvP=(modelMatrix*vec4(position,1.)).xyz;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vP; uniform vec2 sun; uniform float rim,shp,pl; ' + NOISE).replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
    { float r=length(vP.xy); vec2 q=vP.xy/max(r,.001); float a=pow(.5+.5*dot(q,normalize(sun+1e-4)),3.); float e=smoothstep(.55,1.,r)*step(-.1,vP.z); float k=pow(e,9.*shp*(1.+(shp-1.)*2.2))*1.25+pow(e,3.*shp)*.06; if(pl>.001 && vP.z<.42 && vP.z>-.028){ vec2 w=vP.xy*vec2(5.,9.)+vec2(rim*0.,0.); float cw=fb(w+fb(w*1.7+3.)*1.6), land=smoothstep(.50,.62,fb(vP.xy*4.2+11.)); float c2=smoothstep(.46,.80,cw); float day=pow(e,5.)*(.25+.75*a); vec3 srf=mix(vec3(.012,.05,.15),vec3(.075,.07,.05),land)+vec3(.55,.62,.72)*c2*.55; totalEmissiveRadiance+=srf*day*pl*.75; float city=0.; for(int q=0;q<3;q++){ vec2 u=vP.xy*(q==0?70.:q==1?150.:290.)+float(q)*9.3, id=floor(u); vec2 o=vec2(h(id+1.7),h(id+4.1))*.6+.2; float d2=dot(fract(u)-o,fract(u)-o); city+=step(q==0?.90:.80,h(id))*exp(-d2*(q==0?110.:55.))*(q==0?1.6:.8); }
      city*=smoothstep(.42,.66,fb(vP.xy*4.2+11.)+.10*fb(vP.xy*23.))*(1.-c2*.8)*(1.-smoothstep(.5,.92,e)); totalEmissiveRadiance+=vec3(1.,.60,.24)*city*pl*.55; } totalEmissiveRadiance+=mix(vec3(.10,.32,1.),vec3(1.,.72,.42),pow(e,14.)*a)*k*(.10+1.25*a)*rim; }`); }; });
const steel = new THREE.MeshStandardMaterial({ color: 0xc9ced4, roughness: .3, metalness: .85 });
const pole = new THREE.Mesh(new THREE.CylinderGeometry(.07, .07, 9, 64), steel); pole.position.set(0, -4.18, -.80); scene.add(pole);
const cap = new THREE.Mesh(new THREE.CylinderGeometry(.074, .078, .035, 48), new THREE.MeshStandardMaterial({ color: 0x1b1d20, roughness: .5 })); cap.position.set(0, .33, -.80); scene.add(cap);
// ---- corona and sun in the plane of the rim: physically hidden by the bowl
const quad = (z, sz, frag, depthTest = true) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(sz, sz), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, depthTest, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: U, vertexShader: `varying vec2 p; void main(){ p=position.xy; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`, fragmentShader: `varying vec2 p; uniform vec2 sun; uniform float rim,cor,t,flare,shp,sw,sa; ${NOISE} ${frag}` })); m.position.z = z; m.renderOrder = depthTest ? 1 : 9; scene.add(m); return m; };
quad(.385, 40, `void main(){ float r=length(p); if(r<.97) discard; float e=r-1.; vec2 q=p/r; float a=pow(.5+.5*dot(q,normalize(sun+1e-4)),2.);
  float th=atan(p.y,p.x); vec2 sp=vec2(cos(th),sin(th)); float st=fb(sp*3.2+vec2(e*.35,t*.05)); float ray=pow(fb(sp*7.+st*1.4+e*.2),2.2)*2.4;
  vec3 c=vec3(1.,.93,.84)*exp(-max(e,0.)*34.*shp)*1.1*(.10+a)*rim + vec3(.16,.42,1.)*exp(-max(e,0.)*9.*shp)*.42*(.15+a)*rim;
  c+=mix(vec3(1.,.74,.44),vec3(1.,.80,.55),a)*cor*(exp(-e*2.6)*(.25+1.1*ray)*.62+exp(-e*.9)*.07);
  float d=length(p-sun); c+=vec3(1.,.90,.74)*(smoothstep(.034,.028,d)*8.*flare+.0011/(d*d+.0012)*flare); if(sw>0.){ float k=(r-sw)/(.012+.022*sw); c+=mix(vec3(1.,.82,.55),vec3(.35,1.,.5),.0)*exp(-k*k)*sa; } gl_FragColor=vec4(c,1.); }`);
quad(.386, 40, `void main(){ vec2 d=(p-sun)*4.5; float s=exp(-abs(d.y)*70.)*exp(-abs(d.x)*.8)+.35*exp(-abs(d.y)*18.)*exp(-abs(d.x)*2.6); float a=atan(d.y,d.x),r=length(d); float st=(pow(abs(cos(a*4.+.3)),90.)*exp(-r*5.5)+pow(abs(cos(a*7.+1.1)),60.)*exp(-r*8.)*.5)*.7; gl_FragColor=vec4((vec3(.45,.66,1.)*s*.34+vec3(1.,.86,.66)*(st*.45+exp(-r*7.)*.16))*flare,1.); }`, false);
// ---- key light that finally sweeps the paint and the logo
const key = new THREE.SpotLight(0xfff1dd, 0, 0, .55, .9, 0); key.position.set(2.6, 2.4, -3); key.target = g; scene.add(key); const fill = new THREE.DirectionalLight(0x4d7dff, 0); fill.position.set(3, -.5, -3); scene.add(fill);
// Time is video time. 0-10: planet edge, pull back, totality on the drop (6.0), light sweep, one macro glide over the logo. 19.5-28: totality again, framing the logo and the contact card.
const mix = (a, b, x) => a.map((v, i) => v + (b[i] - v) * x), lin = (a, b, t) => cl((t - a) / (b - a)), oC = x => 1 - Math.pow(1 - x, 3), ioC = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const curve = (K, t) => { let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++; const [a, A] = K[i], [b, B] = K[i + 1]; const x = lin(a, b, t); return A + (B - A) * x * x * (3 - 2 * x); };
window.OUT = { cy0: 850, r0: 405, cy1: 560, r1: 335, t0: 22.0, d: .9 }; // outro disc in pixels; the HTML logo uses the same numbers and the same easing
function shotAt(t) { // cam xyz, look xyz, fov, roll
  if (t < 8.2) { const near = mix([-.66, 1.135, -.60, .16, 1.09, .4, 46, .20], [-.02, 1.20, -.80, .06, 1.07, .4, 48, .03], lin(0, 3.2, t)), far = mix([0, .82, -7.7, 0, .03, .3, 32, 0], [0, .92, -6.6, 0, .10, .3, 32, 0], lin(4, 8.2, t)); return mix(near, far, sm(2.3, 5.95, t)); }
  if (t < 12) return mix([.66, .92, -1.62, .12, .60, .2, 36, -.12], [-.34, .86, -1.46, -.03, .60, .2, 33, .03], lin(8.2, 10.1, t));
  return null; }
window.renderAt = t => { const c = shotAt(t), out = t >= 12;
  if (!out) { camera.position.set(c[0], c[1], c[2]); camera.fov = c[6]; camera.up.set(0, 1, 0); camera.lookAt(c[3], c[4], c[5]); camera.rotateZ(c[7]); const k = .010 * Math.exp(-(t - 6) * 7) * (t >= 6 ? 1 : 0); camera.rotateX(k * Math.sin(t * 90)); camera.rotateY(k * Math.sin(t * 73)); }
  else { const O = window.OUT, x = ioC(lin(O.t0, O.t0 + O.d, t)), R = O.r0 + (O.r1 - O.r0) * x, cy = O.cy0 + (O.cy1 - O.cy0) * x; camera.fov = 32; const f = 960 / Math.tan(16 * Math.PI / 180), D = f / R; camera.position.set(0, (cy - 960) / R, .385 - D); camera.up.set(0, 1, 0); camera.lookAt(0, camera.position.y, 10); }
  camera.updateProjectionMatrix(); camera.updateMatrixWorld(); sky.position.copy(camera.position);
  g.visible = true; pole.visible = cap.visible = !out; const V = U;
  if (!out) { const b = t >= 6 ? Math.exp(-(t - 6) * 2.6) : 0; V.sun.value.set(curve([[0, .34], [1.5, .10], [3.4, .02]], t), curve([[0, .90], [1.5, 1.014], [2.5, 1.018], [3.6, .85], [5.5, .05]], t)); V.flare.value = curve([[0, 0], [.7, 0], [1.6, 1], [2.5, 1], [3.2, 0]], t);
    V.rim.value = curve([[0, .55], [1.6, 1], [5.9, .8], [8, .75]], t) + .25 * b; V.cor.value = curve([[0, .05], [2.4, .10], [4.6, .42], [5.9, .50], [6.02, .95], [8, .50]], t) + .55 * b; V.shp.value = curve([[0, 3.2], [2.6, 3.2], [4.6, 1]], t); V.pl.value = 1 - sm(2.9, 4.6, t); V.t.value = t;
    const rv = sm(6.35, 7.7, t); scene.environmentIntensity = t < 8.2 ? .66 * rv : .8; scene.environmentRotation.set(0, t < 8.2 ? 1.5 - 1.75 * sm(6.3, 8.2, t) : -.85 + 1.5 * lin(8.2, 10.1, t), 0); key.intensity = t < 8.2 ? .42 * rv : .30; fill.intensity = .10 * rv; if (t >= 8.2) { V.cor.value = .45; V.rim.value = .5; V.shp.value = 1.2; }
    V.sw.value = t >= 6 ? 1 + 6.5 * oC(lin(6, 7.1, t)) : -1; V.sa.value = .85 * Math.pow(1 - lin(6, 7.1, t), 2); }
  else { const b = t >= 20 ? Math.exp(-(t - 20) * 2.4) : 0, br = .04 * Math.sin((t - 20) * 1.7); V.sun.value.set(.001, .05); V.flare.value = 0; V.rim.value = .85 + .3 * b; V.cor.value = (t < 20 ? .55 : .72 + br) + .75 * b - .22 * sm(22, 23, t); V.shp.value = 1; V.pl.value = 0; V.t.value = 6 + (t - 20) * .8; scene.environmentIntensity = 0; key.intensity = fill.intensity = 0; V.sw.value = t >= 20 ? 1 + 6.5 * oC(lin(20, 21.1, t)) : -1; V.sa.value = .85 * Math.pow(1 - lin(20, 21.1, t), 2); }
  comp.render(); };
const rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 }), comp = new EffectComposer(renderer, rt); comp.addPass(new RenderPass(scene, camera)); comp.addPass(new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .20, .75, .95)); comp.addPass(new OutputPass());
window.grab = () => renderer.domElement.toDataURL('image/jpeg', .97); window.dbg = () => 'v8'; THREE.DefaultLoadingManager.onLoad = () => { window.ready = true; };
