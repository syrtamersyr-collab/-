  // ===== Makkah reel v7 — 3D night city + real people + real installs. Beat 0.5 s, drop 4.5, outro hit 16.0 =====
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
  function kIn(id,t){ tl.set(id,{opacity:0},0); tl.set(id,{opacity:1},t); tl.fromTo(id+' .ln>span',{yPercent:115},{yPercent:0,duration:0.5,ease:'expo.out',stagger:0.11},t); tl.fromTo(id,{scale:1.16},{scale:1,duration:0.42,ease:'expo.out'},t); }
  function kOut(id,t){ tl.to(id+' .ln>span',{yPercent:-115,duration:0.28,ease:'power3.in',stagger:0.05},t); tl.set(id,{opacity:0},t+0.36); }
  function leak(t){
    tl.fromTo('#leak',{x:-450},{x:950,duration:0.8,ease:'power1.inOut',immediateRender:false},t);
    tl.fromTo('#leak',{opacity:0},{opacity:0.8,duration:0.22,ease:'power2.out',immediateRender:false},t);
    tl.to('#leak',{opacity:0,duration:0.5,ease:'power2.in'},t+0.28);
  }
  function flash(t,a){ tl.fromTo('#flash',{opacity:a},{opacity:0,duration:0.32,ease:'power2.out',immediateRender:false},t); }


  function cut(id,s,e,o0,o1,sc0,sc1){ shot(id,s,e); tl.fromTo(id+' video',{scale:sc0},{scale:sc1,duration:e-s,ease:'none',immediateRender:false},s); }
  // ---------- 3D world: one flight from the city to the dish, along the beam, to the tower (0–9) ----------
  shot('#sA',0,9.0);
  tl.fromTo('#flash',{opacity:1,backgroundColor:'#000'},{opacity:0,duration:0.5,ease:'power2.out'},0);
  tl.set('#flash',{backgroundColor:'#fff'},0.6);
  kIn('#k1',0.15); kOut('#k1',1.95);
  kIn('#k2',2.5); kOut('#k2',4.1);
  flash(4.5,0.35);
  kIn('#k3',5.1); kOut('#k3',6.6);
  flash(7.5,0.30);
  kIn('#k4',7.98); kOut('#k4',8.72);
  // ---------- the people it serves (9.0–11.5) ----------
  cut('#sR',9.0,9.5,0,0,1.16,1.04);
  cut('#sG',9.5,10.5,0,0,1.0,1.08);
  cut('#sF',10.5,11.5,0,0,1.08,1.0);
  kIn('#k5',9.55); kOut('#k5',11.2);
  // ---------- the technician tightening the client's dish (11.5–12.5) ----------
  cut('#sT',11.5,12.5,0,0,1.0,1.03);
  // ---------- real installs in Homs (12.5–14.0) ----------
  cut('#s1',12.5,13.0,0,0,1.08,1.02); cut('#s2',13.0,13.5,0,0,1.0,1.05); cut('#s3',13.5,14.0,0,0,1.0,1.05);
  [12.5,13.0,13.5].forEach(t=>flash(t,0.22));
  kIn('#k6',12.52); kOut('#k6',13.14);
  // ---------- technician from behind with the logo (14–15), then the 3D dish and a push into its logo (15–16) ----------
  cut('#sB',14.0,15.0,0,0,1.0,1.0); shot('#sZ',15.0,16.0); leak(13.92); flash(15.0,0.25);
  kIn('#k7',14.12); kOut('#k7',14.75);
  tl.fromTo('#flash',{opacity:0},{opacity:0.95,duration:0.1,ease:'power2.in',immediateRender:false},15.88);
  tl.set('#outro',{opacity:1},16.0);
  tl.to('#flash',{opacity:0,duration:0.45,ease:'power2.out'},16.0);
  leak(16.0);

  // film grain: jittered every frame-ish, deterministic
  tl.fromTo('#grain',{x:0,y:0},{x:330*97,y:330*61,duration:22,ease:'steps(330)',
    modifiers:{x:v=>(parseFloat(v)%160)+'px',y:v=>(parseFloat(v)%160)+'px'}},0);

{{OUTRO_JS}}
  window.__timelines = window.__timelines || {};
  window.__timelines['makkah-reel'] = tl;
