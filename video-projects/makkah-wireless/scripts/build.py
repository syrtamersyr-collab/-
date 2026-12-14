# Build index.html from template.html + texts.json + tracking data.
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
html = (root/'src'/'template.html').read_text(encoding='utf-8')
html = html.replace('{{TIMELINE_JS}}', (root/'src'/'timeline.js').read_text(encoding='utf-8'))
for k, v in json.load(open(root/'texts.json', encoding='utf-8')).items():
    html = html.replace('{{'+k+'}}', v)
html = html.replace('{{TRACK_A}}', json.dumps(json.load(open(root/'assets/dish_track.json'))['frames']))
html = html.replace('{{TRACK_B}}', json.dumps(json.load(open(root/'assets/dish_track_n4.json'))['frames']))
assert '{{' not in html, 'unfilled placeholder'
(root/'index.html').write_text(html, encoding='utf-8')
print('index.html written', len(html))
