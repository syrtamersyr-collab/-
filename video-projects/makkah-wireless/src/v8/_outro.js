  // logo sits inside the rendered disc: centre and radius match OUT in scene.js, same cubic in-out easing
  const LS=r=>0.9*r/0.606/1239, LX=540-424, LY=c=>c-1239/2;
  tl.set('#outro',{opacity:1},20.0);
  tl.set('#logo',{x:LX,y:LY(850),scale:LS(405)},0);
  tl.to('#logo',{y:LY(560),scale:LS(335),duration:0.9,ease:'power2.inOut'},22.0);
  tl.from('#lgDome',{y:-90,opacity:0,duration:0.45,ease:'back.out(1.6)'},20.04);
  tl.from('#lgStripe',{scaleX:0,transformOrigin:'50% 50%',duration:0.4,ease:'expo.out'},20.2);
  tl.fromTo('#lgMakka',{clipPath:'inset(0 0 0 100%)'},{clipPath:'inset(0 0 0 0%)',duration:0.5,ease:'power2.inOut'},20.3);
  tl.from('#lgMakkah',{y:40,opacity:0,duration:0.4,ease:'power3.out'},20.6);
  tl.from('#lgTech',{y:24,opacity:0,duration:0.4,ease:'power2.out'},20.8);
  tl.from('#lgTag',{opacity:0,y:20,duration:0.4,ease:'sine.out'},21.0);
  tl.fromTo('#shine',{x:0,opacity:1},{x:1900,opacity:1,duration:0.8,ease:'power2.inOut',immediateRender:false},21.1); tl.set('#shine',{opacity:0},21.95);
  tl.fromTo('#shade',{opacity:0},{opacity:1,duration:0.7,ease:'power1.inOut'},22.1);
  tl.from('#pill',{scale:0.86,opacity:0,duration:0.45,ease:'expo.out'},22.7);
  tl.from('#addr',{y:16,opacity:0,duration:0.35,ease:'power2.out'},22.8);
  tl.from('#phones',{y:18,opacity:0,duration:0.4,ease:'back.out(1.5)'},22.95);
  tl.from('.sv',{y:28,opacity:0,duration:0.38,ease:'power3.out',stagger:0.2},23.3);
  tl.from('.ic',{scale:0,opacity:0,duration:0.32,ease:'back.out(2.2)',stagger:0.15},24.0);
  tl.to('#phones',{scale:1.05,duration:0.25,ease:'sine.inOut',yoyo:true,repeat:1},25.5);
