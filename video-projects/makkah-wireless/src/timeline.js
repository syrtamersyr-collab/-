  // ===== Makkah reel v4 — beat grid: music starts at 3.55s, beat every 0.5s, drop at 4.5s, outro hit at 16.0s =====
  const TRACK_A = {{TRACK_A}};   // tower-roof dish centre in n5.mp4 (30 fps)
  const TRACK_B = {{TRACK_B}};   // panel-roof dish centre in n4.mp4 (30 fps)

  // split plate text into word spans; *word* = highlighted key word (DOM order keeps RTL visual order)
  document.querySelectorAll('.plate .txt').forEach(el=>{
    el.innerHTML = el.textContent.trim().split(/\s+/).map(w=>{
      const hl = /^\*.*\*[؟?.!]?$/.test(w); const clean = w.replace(/\*/g,'');
      return '<span class="w'+(hl?' hl':'')+'">'+clean+'</span>';
    }).join(' ');
  });

  const tl = gsap.timeline({ paused: true });
  const $ = s=>document.querySelector(s);
  const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
  const eIO=gsap.parseEase('power2.inOut');
  function qPartial(x0,y0,cx,cy,x2,y2,p){
    const ax=x0+(cx-x0)*p, ay=y0+(cy-y0)*p, bx=cx+(x2-cx)*p, by=cy+(y2-cy)*p, ex=ax+(bx-ax)*p, ey=ay+(by-ay)*p;
    return `M${x0.toFixed(1)} ${y0.toFixed(1)} Q${ax.toFixed(1)} ${ay.toFixed(1)} ${ex.toFixed(1)} ${ey.toFixed(1)}`;
  }
  function plateIn(id, t, eases, instant){
    if(!instant){
      tl.fromTo(id+' .box',{scaleX:0.2,opacity:0},{scaleX:1,opacity:1,duration:0.35,ease:eases[0]},t);
      tl.from(id+' .bar',{scaleY:0,duration:0.3,ease:eases[1]},t+0.08);
    }
    tl.from(id+' .w',{y:40,scale:0.7,opacity:0,duration:0.32,ease:eases[2],stagger:0.08},t+(instant?0:0.12));
  }
  function endShot(id,t){ tl.set(id,{opacity:0},t); }
  // green link pulse on a real tower top (beats at t+0.4 and t+0.9)
  function towerPulse(k,t){
    tl.fromTo('#rt'+k+' .rdot',{opacity:0,scale:0,transformOrigin:'50% 50%'},{opacity:1,scale:1,duration:0.25,ease:'back.out(2)',immediateRender:false},t);
    tl.fromTo('#rt'+k+' .towerlbl',{opacity:0,y:16},{opacity:1,y:0,duration:0.3,ease:'power3.out',immediateRender:false},t+0.1);
    tl.fromTo('#rt'+k+' .rr1',{attr:{r:16},opacity:1},{attr:{r:130},opacity:0,duration:0.45,ease:'expo.out',immediateRender:false},t+0.4);
    tl.fromTo('#rt'+k+' .rr2',{attr:{r:16},opacity:1},{attr:{r:130},opacity:0,duration:0.45,ease:'expo.out',immediateRender:false},t+0.9);
  }

  // ---- beam: dish → the tower it is aimed at (draw, then data dashes flow toward the tower) ----
  function beam(k, track, s0, mediaStart, dur, tx, ty, bend, drawFrom, drawDur){
    let cur=0;
    const st={t(v){ if(v===undefined) return cur; cur=v; draw(v); }};
    tl.fromTo(st,{t:0},{t:dur,duration:dur,ease:'none',immediateRender:false},s0);
    function draw(t){
      const f=clamp(Math.round((t+mediaStart)*30),0,track.length-1), [dx,dy]=track[f];
      const cx=(dx+tx)/2, cy=Math.min(dy,ty)-bend;
      const p=eIO(clamp((t-drawFrom)/drawDur,0,1));
      const B=$('#bm'+k), D=$('#bd'+k);
      B.setAttribute('d',qPartial(dx,dy,cx,cy,tx,ty,Math.max(p,0.0001))); B.setAttribute('opacity',t>drawFrom?1:0);
      D.setAttribute('d',`M${dx} ${dy} Q${cx} ${cy} ${tx} ${ty}`); D.setAttribute('opacity',p>=1?0.95:0);
      D.setAttribute('stroke-dashoffset',(-t*260).toFixed(1));
      ['1','2'].forEach(n=>{const a=$('#ba'+k+n); if(a){a.setAttribute('cx',dx); a.setAttribute('cy',dy);}});
    }
  }

  // ---------- 1 · hook: tower-facing dish (0–2.5) ----------
  tl.fromTo('#w1',{scale:1.12},{scale:1.0,duration:2.0,ease:'power1.out'},0);
  plateIn('#pA',0.0,['expo.out','power2.out','back.out(1.7)'],true);
  tl.from('#tw1',{opacity:0,y:40,duration:0.45,ease:'power3.out'},0.25);
  tl.fromTo('#ba11',{attr:{r:24},opacity:0.95},{attr:{r:150},opacity:0,duration:0.9,ease:'power2.out'},0.2);
  tl.fromTo('#ba12',{attr:{r:24},opacity:0.95},{attr:{r:150},opacity:0,duration:0.9,ease:'power2.out'},0.7);
  beam('1',TRACK_A,0,0,2.0,930,920,170,0.5,0.8);
  tl.fromTo('#tw1 .tring',{attr:{r:18},opacity:1},{attr:{r:110},opacity:0,duration:0.48,ease:'expo.out'},1.5);
  tl.fromTo('#tw1 .tarcs',{opacity:0.2},{opacity:1,duration:0.15,ease:'none',repeat:1,yoyo:true},1.5);
  tl.to('#w1',{x:-140,filter:'blur(22px)',duration:0.16,ease:'power2.in'},1.84);
  endShot('#w1',2.0);

  // ---------- T · the real tower the dish is aimed at (2.0–3.0) ----------
  tl.fromTo('#wT',{x:140,scale:1.2,filter:'blur(22px)'},{x:0,scale:1.0,filter:'blur(0px)',duration:0.35,ease:'power2.out'},2.0);
  towerPulse('T',2.1);
  tl.to('#wT',{y:-150,filter:'blur(24px)',duration:0.15,ease:'power2.in'},2.85);
  endShot('#wT',3.0);

  // ---------- 2 · rooftop dish aimed at the tower (3.0–4.5) ----------
  tl.fromTo('#w2',{y:150,scale:1.25,filter:'blur(22px)'},{y:0,scale:1.0,filter:'blur(0px)',duration:0.35,ease:'power2.out'},3.0);
  tl.from('#tw2',{opacity:0,y:40,duration:0.4,ease:'power3.out'},3.05);
  tl.fromTo('#ba21',{attr:{r:24},opacity:0.95},{attr:{r:150},opacity:0,duration:0.8,ease:'power2.out'},3.1);
  beam('2',TRACK_B,3.0,0,1.5,150,880,150,0.15,0.6);
  tl.fromTo('#tw2 .tring',{attr:{r:18},opacity:1},{attr:{r:100},opacity:0,duration:0.48,ease:'expo.out'},4.0);
  plateIn('#pB',3.15,['power3.out','expo.out','power2.out']);
  endShot('#w2',4.5);

  // ---------- DROP 4.5 · 3 · strong signal ----------
  tl.fromTo('#flash',{opacity:0.85},{opacity:0,duration:0.3,ease:'power2.out'},4.5);
  tl.fromTo('#w3',{scale:1.3},{scale:1.0,duration:0.45,ease:'expo.out'},4.5);
  plateIn('#pC',4.55,['back.out(1.6)','expo.out','back.out(2)']);
  endShot('#w3',6.0);
  // 4 · dish swings into frame
  tl.fromTo('#w4',{scale:1.0},{scale:1.1,duration:1.0,ease:'none'},6.0);
  tl.to('#w4',{x:-140,filter:'blur(22px)',duration:0.15,ease:'power2.in'},6.85);
  endShot('#w4',7.0);
  // 5 · install close-up
  tl.fromTo('#w5',{x:140,scale:1.2,filter:'blur(22px)'},{x:0,scale:1.0,filter:'blur(0px)',duration:0.4,ease:'power2.out'},7.0);
  plateIn('#pD',7.15,['power4.out','power2.out','back.out(1.8)']);
  endShot('#w5',8.5);
  // 6 · punch-in on the bracket
  tl.fromTo('#w6',{scale:1.35,transformOrigin:'800px 520px'},{scale:1.5,duration:1.0,ease:'power1.out'},8.5);
  endShot('#w6',9.5);
  // 7 · tower dish close
  tl.fromTo('#w7',{scale:1.18},{scale:1.0,duration:1.0,ease:'power2.out'},9.5);
  tl.to('#w7',{y:-150,filter:'blur(24px)',duration:0.15,ease:'power2.in'},10.35);
  endShot('#w7',10.5);
  // 8 · big dish on pole
  tl.fromTo('#w8',{y:150,scale:1.2,filter:'blur(24px)'},{y:0,scale:1.0,filter:'blur(0px)',duration:0.4,ease:'power2.out'},10.5);
  endShot('#w8',11.5);
  // 9 · panel-roof dish
  tl.fromTo('#w9',{scale:1.0},{scale:1.08,duration:1.0,ease:'none'},11.5);
  towerPulse('9',11.55);
  endShot('#w9',12.5);
  // 10 · slow motion: the Makkah sticker (payoff)
  tl.fromTo('#w10',{opacity:0,scale:1.12},{opacity:1,scale:1.0,duration:0.35,ease:'power2.out'},12.5);
  plateIn('#pE',13.6,['expo.out','power2.out','back.out(1.6)']);
  tl.to('#w10',{scale:1.75,transformOrigin:'480px 1270px',filter:'blur(10px)',duration:0.4,ease:'power2.in'},15.6);
  tl.to('#pE',{opacity:0,duration:0.15,ease:'power1.in'},15.65);
  tl.fromTo('#flash',{opacity:0},{opacity:0.95,duration:0.08,ease:'power2.in'},15.9);
  tl.set('#outro',{opacity:1},16.0);
  endShot('#w10',16.0);
  tl.to('#flash',{opacity:0,duration:0.45,ease:'power2.out'},16.0);

  // ---------- OUTRO HIT 16.0 ----------
  tl.fromTo('#rays',{opacity:0,rotation:0},{opacity:1,rotation:25,duration:6,ease:'none'},16.0);
  tl.from('#lgDome',{y:-130,opacity:0,duration:0.5,ease:'back.out(1.8)'},16.05);
  tl.from('#lgStripe',{scaleX:0,transformOrigin:'50% 50%',duration:0.4,ease:'expo.out'},16.25);
  tl.fromTo('#lgMakka',{clipPath:'inset(0 0 0 100%)'},{clipPath:'inset(0 0 0 0%)',duration:0.5,ease:'power2.inOut'},16.4);
  tl.from('#lgMakkah',{y:40,opacity:0,duration:0.4,ease:'power3.out'},16.75);
  tl.from('#lgTech',{y:24,opacity:0,duration:0.4,ease:'power2.out'},17.0);
  tl.from('#lgTag',{opacity:0,y:20,duration:0.4,ease:'sine.out'},17.25);
  tl.fromTo('#shine',{x:0,opacity:1},{x:1900,opacity:1,duration:0.8,ease:'power2.inOut'},17.3);
  tl.from('.sv',{y:28,opacity:0,duration:0.38,ease:'power3.out',stagger:0.25},17.5);
  tl.from('.ic',{scale:0,opacity:0,duration:0.32,ease:'back.out(2.2)',stagger:0.25},18.25);
  tl.from('#pill',{scale:0.86,opacity:0,duration:0.45,ease:'expo.out'},19.5);
  tl.from('#addr',{y:16,opacity:0,duration:0.35,ease:'power2.out'},19.6);
  tl.from('#phones',{y:18,opacity:0,duration:0.4,ease:'back.out(1.5)'},19.8);
  tl.fromTo('#logo',{scale:0.56},{scale:0.58,duration:5.5,ease:'sine.inOut'},16.5);

  window.__timelines = window.__timelines || {};
  window.__timelines['makkah-reel'] = tl;
