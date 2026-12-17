  // ===== Makkah reel v6 — cinematic kinetic cut. Music starts at 3.55 s: beat every 0.5 s, drop at 4.5, outro hit 16.0 =====
  const TRACK_B = {{TRACK_B}};   // dish centre in n4.mp4 (30 fps, full-frame coords)
  const tl = gsap.timeline({ paused: true });
  const $ = s=>document.querySelector(s);
  const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
  const eIO=gsap.parseEase('power2.inOut');
  function qPartial(x0,y0,cx,cy,x2,y2,p){
    const ax=x0+(cx-x0)*p, ay=y0+(cy-y0)*p, bx=cx+(x2-cx)*p, by=cy+(y2-cy)*p, ex=ax+(bx-ax)*p, ey=ay+(by-ay)*p;
    return `M${x0.toFixed(1)} ${y0.toFixed(1)} Q${ax.toFixed(1)} ${ay.toFixed(1)} ${ex.toFixed(1)} ${ey.toFixed(1)}`;
  }
  // every shot wrapper is hidden outside its own window
  function shot(id,s,e){ tl.set(id,{opacity:0},0); tl.set(id,{opacity:1},s); tl.set(id,{opacity:0},e); }
  // kinetic type: lines rise out of a mask, leave upward
  function kIn(id,t){ tl.fromTo(id+' .ln>span',{yPercent:115},{yPercent:0,duration:0.5,ease:'expo.out',stagger:0.11},t); }
  function kOut(id,t){ tl.to(id+' .ln>span',{yPercent:-115,duration:0.28,ease:'power3.in',stagger:0.05},t); }
  function leak(t){
    tl.fromTo('#leak',{x:-450},{x:950,duration:0.8,ease:'power1.inOut',immediateRender:false},t);
    tl.fromTo('#leak',{opacity:0},{opacity:0.8,duration:0.22,ease:'power2.out',immediateRender:false},t);
    tl.to('#leak',{opacity:0,duration:0.5,ease:'power2.in'},t+0.28);
  }
  function flash(t,a){ tl.fromTo('#flash',{opacity:a},{opacity:0,duration:0.32,ease:'power2.out',immediateRender:false},t); }

  // ---------- A · hook: our dish, camera pulls back to the tower (0–3.0) ----------
  shot('#sA',0,3.0);
  tl.fromTo('#sA',{scale:1.0},{scale:1.07,duration:3.0,ease:'none'},0);
  kIn('#k1',0.08); kOut('#k1',1.42);
  kIn('#k2',1.62); kOut('#k2',2.78);
  tl.to('#sA',{y:-160,filter:'blur(24px)',duration:0.15,ease:'power2.in'},2.85);

  // ---------- B · split screen: dish → tower across the seam (3.0–4.5) ----------
  shot('#sB',3.0,4.5);
  tl.from('#sB .top',{xPercent:-100,duration:0.38,ease:'expo.out'},3.0);
  tl.from('#sB .bot',{xPercent:100,duration:0.38,ease:'expo.out'},3.0);
  tl.from('#sB .seam',{scaleX:0,duration:0.4,ease:'expo.out'},3.08);
  (function(){
    const TX=550, TY=1172, s0=3.0, dur=1.5, drawFrom=0.2, drawDur=0.6; let cur=0;
    const st={t(v){ if(v===undefined) return cur; cur=v; draw(v); }};
    tl.fromTo(st,{t:0},{t:dur,duration:dur,ease:'none',immediateRender:false},s0);
    function draw(t){
      const f=clamp(Math.round(t*30),0,TRACK_B.length-1), dx=TRACK_B[f][0], dy=TRACK_B[f][1]-480;
      const cx=(dx+TX)/2+230, cy=(dy+TY)/2;
      const p=eIO(clamp((t-drawFrom)/drawDur,0,1));
      $('#bmB').setAttribute('d',qPartial(dx,dy,cx,cy,TX,TY,Math.max(p,0.0001))); $('#bmB').setAttribute('opacity',t>drawFrom?1:0);
      $('#bdB').setAttribute('d',`M${dx} ${dy} Q${cx} ${cy} ${TX} ${TY}`); $('#bdB').setAttribute('opacity',p>=1?0.95:0);
      $('#bdB').setAttribute('stroke-dashoffset',(-t*260).toFixed(1));
      $('#baB').setAttribute('cx',dx); $('#baB').setAttribute('cy',dy);
    }
  })();
  tl.fromTo('#baB',{attr:{r:22},opacity:0.95},{attr:{r:140},opacity:0,duration:0.7,ease:'power2.out',immediateRender:false},3.12);
  tl.fromTo('#rtB .rdot',{opacity:0},{opacity:1,duration:0.15,ease:'none',immediateRender:false},3.75);
  tl.fromTo('#rtB .rr1',{attr:{r:16},opacity:1},{attr:{r:130},opacity:0,duration:0.45,ease:'expo.out',immediateRender:false},3.8);
  tl.fromTo('#rtB .rr2',{attr:{r:16},opacity:1},{attr:{r:130},opacity:0,duration:0.45,ease:'expo.out',immediateRender:false},4.0);
  kIn('#k3',3.2); kOut('#k3',4.3);

  // ---------- DROP 4.5 · D · strong signal ----------
  shot('#sD',4.5,6.0);
  flash(4.5,0.9); leak(4.42);
  tl.fromTo('#sD',{scale:1.32},{scale:1.0,duration:0.5,ease:'expo.out'},4.5);
  kIn('#k4',4.56); kOut('#k4',5.75);
  tl.to('#sD',{x:-150,filter:'blur(22px)',duration:0.14,ease:'power2.in'},5.86);

  // ---------- C · three-strip grid on the beat (6.0–7.5) ----------
  shot('#sC',6.0,7.5);
  tl.from('#c1',{yPercent:-100,duration:0.38,ease:'expo.out'},6.0);
  tl.from('#c2',{yPercent:100,duration:0.38,ease:'expo.out'},6.25);
  tl.from('#c3',{yPercent:-100,duration:0.38,ease:'expo.out'},6.5);
  kIn('#k5',6.6); kOut('#k5',7.28);
  tl.to('#sC',{scale:1.6,opacity:0,filter:'blur(14px)',duration:0.16,ease:'power2.in'},7.34);

  // ---------- E..H · beat cuts (7.5–12.5) ----------
  shot('#sE',7.5,8.5);
  tl.fromTo('#sE',{scale:1.4,filter:'blur(18px)'},{scale:1.0,filter:'blur(0px)',duration:0.5,ease:'expo.out'},7.5);
  shot('#sF',8.5,9.5);
  tl.fromTo('#sF',{scale:1.32,transformOrigin:'800px 520px'},{scale:1.5,duration:1.0,ease:'power1.out'},8.5);
  kIn('#k6',8.58); kOut('#k6',9.3);
  shot('#sG',9.5,11.0);
  leak(9.42);
  tl.fromTo('#sG',{scale:1.0},{scale:1.06,duration:1.5,ease:'none'},9.5);
  shot('#sH',11.0,12.5);
  tl.fromTo('#sH',{scale:1.2},{scale:1.0,duration:1.5,ease:'power2.out'},11.0);
  tl.to('#sH',{x:-150,filter:'blur(22px)',duration:0.15,ease:'power2.in'},12.35);

  // ---------- J · payoff: iris opens on the Makkah sticker (12.5–16.0) ----------
  shot('#sJ',12.5,16.0);
  tl.fromTo('#sJ',{clipPath:'circle(0px at 480px 1270px)'},{clipPath:'circle(1500px at 480px 1270px)',duration:0.7,ease:'power2.inOut'},12.5);
  tl.fromTo('#sJ video',{scale:1.15},{scale:1.0,duration:1.2,ease:'power2.out'},12.5);
  kIn('#k7',13.4); kOut('#k7',15.45);
  tl.to('#sJ',{scale:1.75,transformOrigin:'480px 1270px',filter:'blur(10px)',duration:0.4,ease:'power2.in'},15.6);
  tl.fromTo('#flash',{opacity:0},{opacity:0.95,duration:0.08,ease:'power2.in',immediateRender:false},15.9);
  tl.set('#outro',{opacity:1},16.0);
  tl.to('#flash',{opacity:0,duration:0.45,ease:'power2.out'},16.0);
  leak(16.0);

  // film grain: jittered every frame-ish, deterministic
  tl.fromTo('#grain',{x:0,y:0},{x:330*97,y:330*61,duration:22,ease:'steps(330)',
    modifiers:{x:v=>(parseFloat(v)%160)+'px',y:v=>(parseFloat(v)%160)+'px'}},0);

{{OUTRO_JS}}
  window.__timelines = window.__timelines || {};
  window.__timelines['makkah-reel'] = tl;
