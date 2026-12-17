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

