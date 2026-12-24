# Build index.html for the v8 eclipse cut from src/v8/* (reuses the v6 base css).
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent; v = root/'src'/'v8'; v6 = root/'src'/'v6'
r = lambda p: ((v/p) if (v/p).exists() else (v6/p)).read_text(encoding='utf-8')
js = r('timeline.js').replace('{{OUTRO_JS}}', r('_outro.js'))
html = f'''<!DOCTYPE html>
<html lang="ar">
<head>
<meta charset="utf-8">
<title>Makkah — wireless reel v8 (eclipse)</title>
<style>
{r('_head.css')}
{r('extra.css')}
</style>
</head>
<body>
<div id="root" data-composition-id="makkah-reel" data-start="0" data-duration="28" data-width="1080" data-height="1920">
{r('body.html')}
  <div id="streak"></div>
  <div id="ring"></div>
{r('_outro.html')}
  <div id="shine"></div>
  <div id="vig"></div>
  <div id="flash"></div>
  <script src="assets/gsap.min.js"></script>
  <script>
{js}
  </script>
</div>
</body>
</html>
'''
assert '{{' not in html, 'unfilled placeholder'
(root/'index.html').write_text(html, encoding='utf-8'); print('v8 index.html', len(html))
