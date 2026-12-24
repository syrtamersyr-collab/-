// v8 — "eclipse": a planet edge in the dark, sunrise behind it, and it turns out to be the Makkah dish. window.renderAt(t) is exact and seekable.
import * as THREE from 'three';
import { EffectComposer } from 'three/examples/jsm/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/examples/jsm/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/examples/jsm/postprocessing/OutputPass.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import { dish } from './dish.js';
const W = 1080, H = 1920, V3 = THREE.Vector3, cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), sm = (a, b, t) => { const x = cl((t - a) / (b - a)); return x * x * x * (x * (x * 6 - 15) + 10); };
const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true }); renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05; document.body.appendChild(renderer.domElement);
const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(40, W / H, .02, 400); scene.background = new THREE.Color(0x010206);
scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), .04).texture;
const NOISE = `float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);} float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);} float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n(p);p=p*2.07+9.;a*=.5;}return s;}`;
const sky = new THREE.Mesh(new THREE.SphereGeometry(200, 48, 32), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, vertexShader: `varying vec3 d; void main(){ d=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `varying vec3 d; ${NOISE} void main(){ vec3 v=normalize(d); vec2 p=v.xy*2.2; float f=fb(p*1.3+fb(p*2.)); vec3 c=vec3(.0012,.003,.010)+vec3(.006,.016,.050)*smoothstep(.35,.95,f);
  for(int k=0;k<2;k++){ float s=k==0?190.:90.; vec2 g=v.xy*s, id=floor(g); float r=h(id+float(k)*17.); vec2 o=vec2(h(id+3.),h(id+7.))*.6+.2; c+=step(.972,r)*exp(-dot(fract(g)-o,fract(g)-o)*(k==0?90.:160.))*mix(vec3(.6,.75,1.),vec3(1.,.85,.7),h(id+1.))*(.15+.9*pow(h(id+5.),4.)); }
  gl_FragColor=vec4(c,1.); }` })); scene.add(sky);
// ---- the dish, its paint in shadow; the rim catches the sun behind it
const U = { sun: { value: new THREE.Vector2(0, .8) }, rim: { value: 1 }, cor: { value: 1 }, t: { value: 0 }, flare: { value: 1 }, shp: { value: 1 } };
const g = dish(true); scene.add(g); const seen = new Set();
g.traverse(o => { if (!o.isMesh || seen.has(o.material)) return; seen.add(o.material); const bowl = o.geometry.type === 'LatheGeometry';
  o.material.onBeforeCompile = s => { Object.assign(s.uniforms, U); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vP;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvP=(modelMatrix*vec4(position,1.)).xyz;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vP; uniform vec2 sun; uniform float rim,shp;').replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
    { float r=length(vP.xy); vec2 q=vP.xy/max(r,.001); float a=pow(.5+.5*dot(q,normalize(sun+1e-4)),3.); float e=smoothstep(.55,1.,r)*step(-.1,vP.z); float k=pow(e,9.*shp*(1.+(shp-1.)*.5))*1.15+pow(e,3.*shp)*.06; totalEmissiveRadiance+=mix(vec3(.10,.32,1.),vec3(1.,.72,.42),pow(e,14.)*a)*k*(.10+1.25*a)*rim; }`); }; });
const steel = new THREE.MeshStandardMaterial({ color: 0xc9ced4, roughness: .3, metalness: .85 });
const pole = new THREE.Mesh(new THREE.CylinderGeometry(.07, .07, 9, 64), steel); pole.position.set(0, -4.18, -.80); scene.add(pole);
const cap = new THREE.Mesh(new THREE.CylinderGeometry(.074, .078, .035, 48), new THREE.MeshStandardMaterial({ color: 0x1b1d20, roughness: .5 })); cap.position.set(0, .33, -.80); scene.add(cap);
// ---- corona and sun in the plane of the rim: physically hidden by the bowl
const quad = (z, sz, frag, depthTest = true) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(sz, sz), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, depthTest, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: U, vertexShader: `varying vec2 p; void main(){ p=position.xy; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`, fragmentShader: `varying vec2 p; uniform vec2 sun; uniform float rim,cor,t,flare,shp; ${NOISE} ${frag}` })); m.position.z = z; m.renderOrder = depthTest ? 1 : 9; scene.add(m); return m; };
quad(.385, 40, `void main(){ float r=length(p); if(r<.97) discard; float e=r-1.; vec2 q=p/r; float a=pow(.5+.5*dot(q,normalize(sun+1e-4)),2.);
  float th=atan(p.y,p.x); vec2 sp=vec2(cos(th),sin(th)); float st=fb(sp*3.2+vec2(e*.35,t*.05)); float ray=pow(fb(sp*7.+st*1.4+e*.2),2.2)*2.4;
  vec3 c=vec3(1.,.93,.84)*exp(-max(e,0.)*34.*shp)*1.1*(.10+a)*rim + vec3(.16,.42,1.)*exp(-max(e,0.)*9.*shp)*.42*(.15+a)*rim;
  c+=mix(vec3(1.,.74,.44),vec3(1.,.80,.55),a)*cor*(exp(-e*2.6)*(.25+1.1*ray)*.62+exp(-e*.9)*.07);
  float d=length(p-sun); c+=vec3(1.,.90,.74)*(smoothstep(.034,.028,d)*8.*flare+.0011/(d*d+.0012)*flare); gl_FragColor=vec4(c,1.); }`);
quad(-1.0, 40, `void main(){ vec2 d=p-sun; float s=exp(-abs(d.y)*70.)*exp(-abs(d.x)*1.3)+.35*exp(-abs(d.y)*18.)*exp(-abs(d.x)*2.6); float a=atan(d.y,d.x),r=length(d); float st=pow(abs(cos(a*3.+.4)),180.)*exp(-r*3.2)*.8; gl_FragColor=vec4((vec3(.45,.66,1.)*s*.34+vec3(1.,.86,.66)*(st*.45+exp(-r*7.)*.16))*flare,1.); }`, false);
// ---- key light that finally sweeps the paint and the logo
const key = new THREE.SpotLight(0xfff1dd, 0, 0, .55, .9, 0); key.position.set(2.6, 2.4, -3); key.target = g; scene.add(key); const fill = new THREE.DirectionalLight(0x4d7dff, 0); fill.position.set(3, -.5, -3); scene.add(fill);
const kk = (K, t) => { let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++; const [a, A] = K[i], [b, B] = K[i + 1], x = sm(a, b, t); return A.map((v, j) => v + (B[j] - v) * x); };
//            t   cam x y z            look x y z        fov  roll
const CAM = [[0, [-.62, 1.14, -.60, .14, 1.09, .4, 46, .20]], [2.5, [-.08, 1.21, -.86, .05, 1.06, .4, 48, .04]], [4.45, [0, .30, -7.4, 0, .02, .3, 33, 0]], [5.5, [0, .42, -7.0, 0, .02, .3, 33, 0]], [7.4, [.30, .80, -4.6, .0, .22, 0, 32, 0]], [9, [.12, .82, -4.0, 0, .30, 0, 32, 0]]];
const PAR = [[0, [.42, .86, .55, .04, .0, 0, 0, 3.2]], [2.3, [.10, 1.016, 1.0, .10, 1, 0, 0, 3.2]], [3.1, [.05, .90, .9, .22, .0, 0, 0, 2.4]], [4.4, [.01, .06, .8, .55, 0, 0, 0, 1]], [4.62, [.001, .05, 1.0, 1.35, 0, 0, 0, 1]], [5.4, [.001, .05, .85, .95, 0, 0, 0, 1]], [7.0, [.001, .05, .75, .50, 0, 1.25, .07, 1.2]], [9, [.001, .05, .75, .45, 0, 1.35, .09, 1.2]]]; // sunx suny rim corona flare key env sharp
const rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 }), comp = new EffectComposer(renderer, rt); comp.addPass(new RenderPass(scene, camera)); comp.addPass(new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .20, .75, .95)); comp.addPass(new OutputPass());
window.renderAt = t => { const c = kk(CAM, t), p = kk(PAR, t); camera.position.set(c[0], c[1], c[2]); camera.fov = c[6]; camera.up.set(0, 1, 0); camera.lookAt(c[3], c[4], c[5]); camera.rotateZ(c[7]); camera.updateProjectionMatrix();
  sky.position.copy(camera.position); U.sun.value.set(p[0], p[1]); U.rim.value = p[2]; U.cor.value = p[3]; U.flare.value = p[4]; U.t.value = t; key.intensity = p[5]; fill.intensity = p[5] * .22; scene.environmentIntensity = p[6]; U.shp.value = p[7]; comp.render(); };
window.grab = () => renderer.domElement.toDataURL('image/jpeg', .97); window.dbg = () => 'v8'; THREE.DefaultLoadingManager.onLoad = () => { window.ready = true; };
