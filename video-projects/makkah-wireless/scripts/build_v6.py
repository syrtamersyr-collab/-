# Build index.html for the v6 cinematic cut from src/v6/* (reuses the v5 brand outro).
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent; v = root/'src'/'v6'
r = lambda p: (v/p).read_text(encoding='utf-8')
js = r('timeline.js').replace('{{OUTRO_JS}}', r('_outro.js'))
js = js.replace('{{TRACK_B}}', json.dumps(json.load(open(root/'assets/dish_track_n4.json'))['frames']))
html = f'''<!DOCTYPE html>
<html lang="ar">
<head>
<meta charset="utf-8">
<title>Makkah — wireless reel v6 (cinematic)</title>
<style>
{r('_head.css')}
{r('extra.css')}
</style>
</head>
<body>
<div id="root" data-composition-id="makkah-reel" data-start="0" data-duration="22" data-width="1080" data-height="1920">
{r('body.html')}
  <div id="streak"></div>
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
(root/'index.html').write_text(html, encoding='utf-8'); print('v6 index.html', len(html))
