  // ===== Makkah reel v8 — eclipse: not a planet, the dish on your roof. Beat 0.5 s, drop 6.0, outro hit 20.0 =====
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
  // iris: a circle at (x,y) goes from r0 to r1 px, traced by a corona ring
  function iris(id,x,y,r0,r1,t,d,ease){ tl.fromTo(id,{clipPath:`circle(${r0}px at ${x}px ${y}px)`},{clipPath:`circle(${r1}px at ${x}px ${y}px)`,duration:d,ease,immediateRender:false},t);
    tl.fromTo('#ring',{x,y,scale:r0/405},{x,y,scale:r1/405,duration:d,ease,immediateRender:false},t); }
  // ---------- 0-10: the planet edge, the pull back, totality on the drop, the logo ----------
  shot('#sA',0,10);
  kIn('#k1',0.02); kOut('#k1',2.2);
  kIn('#k2',3.0); kOut('#k2',5.2);
  flash(6.0,0.25); flash(8.2,0.22);
  // ---------- 10-14.75: the signal leaves the dish and reaches the tower at 13.0 ----------
  shot('#sN',10,14.84); flash(10.0,0.30);
  kIn('#k3',10.55); kOut('#k3',12.05);
  flash(13.0,0.30);
  kIn('#k4',13.2); kOut('#k4',14.1);
  // ---------- 14.45-16: homes, opened by a ring from the tower ----------
  cut('#sG',14.45,15.25,0,0,1.0,1.07); cut('#sF',15.25,16,0,0,1.08,1.0);
  tl.set('#ring',{opacity:1},14.45); iris('#sG',540,640,4,1300,14.45,0.36,'power2.in'); tl.set('#ring',{opacity:0},14.81);
  kIn('#k5',14.85); kOut('#k5',15.7);
  // ---------- 16-18.5: the work: technician, then real installs in Homs ----------
  cut('#sT',16,17,0,0,1.0,1.04); flash(16.0,0.30); kIn('#k8',16.05); kOut('#k8',16.72);
  cut('#s1',17,17.5,0,0,1.08,1.02); cut('#s2',17.5,18,0,0,1.0,1.05); cut('#s3',18,18.5,0,0,1.0,1.05);
  [17,17.5,18].forEach(t=>flash(t,0.2));
  kIn('#k6',17.02); kOut('#k6',17.64);
  // ---------- 18.5-20: the technician; the shot closes into the eclipse disc ----------
  cut('#sB',18.5,20,0,0,1,1); flash(18.5,0.22);
  kIn('#k7',18.6); kOut('#k7',19.3);
  tl.set('#ring',{opacity:0},0); tl.set('#ring',{opacity:1},19.5); iris('#sB',540,850,1290,405,19.5,0.5,'power2.inOut'); tl.set('#ring',{opacity:0},20.0);
  shot('#sO',19.5,28.1);
  // ---------- 20-28: totality, logo in the disc, contact card ----------
  flash(20.0,0.28);

  // film grain: jittered every frame-ish, deterministic
  tl.fromTo('#grain',{x:0,y:0},{x:420*97,y:420*61,duration:28,ease:'steps(420)',
    modifiers:{x:v=>(parseFloat(v)%160)+'px',y:v=>(parseFloat(v)%160)+'px'}},0);

{{OUTRO_JS}}
  window.__timelines = window.__timelines || {};
  window.__timelines['makkah-reel'] = tl;
