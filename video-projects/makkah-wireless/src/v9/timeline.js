  // ===== Makkah reel v9 — wind: Homs trees lean, the dish does not. Beat 0.5 s, drop 8.0, new section 16.0, banner lands 21.7 =====
  const tl = gsap.timeline({ paused: true });
  function shot(id,s,e){ if(s>0) tl.set(id,{opacity:1},s); tl.set(id,{opacity:0},e); }
  function flash(t,a){ tl.fromTo('#flash',{opacity:a},{opacity:0,duration:0.32,ease:'power2.out',immediateRender:false},t); }
  function push(id,s,e,a,b){ tl.fromTo(id+' video',{scale:a},{scale:b,duration:e-s,ease:'none',immediateRender:false},s); }
  // words arrive on the wind from the left, overshoot like a branch, and are blown away to the right
  function wIn(id,t,rest=0){ tl.set(id+' .w',{opacity:0},t-0.02); tl.set(id,{opacity:1},t);
    tl.fromTo(id+' .w',{x:-760,skewX:-38,opacity:0},{x:0,opacity:1,duration:0.42,ease:'power3.out',stagger:0.07,immediateRender:false},t);
    tl.fromTo(id+' .w',{skewX:-38},{skewX:rest,duration:0.95,ease:'elastic.out(1.1,0.42)',stagger:0.07,immediateRender:false},t+0.10); }
  function wOut(id,t){ tl.to(id+' .w',{x:980,y:-90,rotation:14,skewX:-32,opacity:0,duration:0.34,ease:'power3.in',stagger:0.04},t); tl.set(id,{opacity:0},t+0.52); }
  // a gust carries one shot into the next, always left to right like the wind in the scenes
  function whip(a,b,t){ tl.fromTo(a,{xPercent:0,scale:1},{xPercent:16,scale:1.36,duration:0.14,ease:'power2.in',immediateRender:false},t-0.14); tl.fromTo(b,{xPercent:-16,scale:1.36},{xPercent:0,scale:1,duration:0.34,ease:'power3.out',immediateRender:false},t);
    tl.fromTo('#gust',{x:-1500,opacity:0.9},{x:1500,opacity:0.9,duration:0.36,ease:'none',immediateRender:false},t-0.18); tl.set('#gust',{opacity:0},t+0.18); }
  // ---------- 0-4.5: what is wrong with this picture? the camera levels: the trees are the ones leaning ----------
  shot('#sA',0,4.5);
  tl.fromTo('#t1 .w',{skewX:-10},{skewX:0,duration:0.9,ease:'elastic.out(1.1,0.42)',stagger:0.05},0); wOut('#t1',1.62);
  wIn('#t2',2.95); wOut('#t2',4.02);
  // ---------- 4.5-8: the same wind on a badly fixed dish ----------
  shot('#sB',4.5,8); whip('#sA','#sB',4.5);
  wIn('#t3',4.68); wOut('#t3',5.86);
  wIn('#t4',6.42); wOut('#t4',7.48);
  // ---------- 8-10: drop, the bolts and the logo; no text over them ----------
  shot('#sC',8,10); flash(8.0,0.30);
  // ---------- 10-13: the Makkah dish in the storm, the signal reaches the tower at 11.35 ----------
  shot('#sD',10,13); flash(10.0,0.16);
  wIn('#t5',11.05); wOut('#t5',12.52);
  // ---------- 13-16: the client's real installs ----------
  shot('#r1',13,13.75); shot('#r2',13.75,14.5); shot('#r3',14.5,15.25); shot('#r4',15.25,16); whip('#sD','#r1',13);
  push('#r1',13,13.75,1.0,1.05); push('#r2',13.75,14.5,1.05,1.0); push('#r3',14.5,15.25,1.0,1.05); push('#r4',15.25,16,1.05,1.0);
  [13.75,14.5,15.25].forEach(t=>flash(t,0.18));
  wIn('#t6',13.15); wOut('#t6',15.3);
  // ---------- 16-20: the punchline: trees lean, the dish does not ----------
  shot('#sF',16,28.1); whip('#r4','#sF',16);
  wIn('#t7',16.1,-18); wOut('#t7',17.35);
  tl.set('#t8 .w',{opacity:0},18.38); tl.set('#t8',{opacity:1},18.4); tl.fromTo('#t8 .w',{y:-70,scaleY:1.25,opacity:0},{y:0,scaleY:1,opacity:1,duration:0.26,ease:'power4.in',stagger:0.24,immediateRender:false},18.4); tl.to('#t8',{opacity:0,duration:0.25,ease:'power1.in'},19.9);
  // ---------- 20-28: dusk; the banner in the scene carries the logo and the numbers ----------
  tl.to('#grade',{opacity:0,duration:0.8,ease:'none'},20.2);
  tl.fromTo('#grain',{x:0,y:0},{x:420*97,y:420*61,duration:28,ease:'steps(420)',modifiers:{x:v=>(parseFloat(v)%160)+'px',y:v=>(parseFloat(v)%160)+'px'}},0);
  window.__timelines = window.__timelines || {};
  window.__timelines['makkah-reel'] = tl;
