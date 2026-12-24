# VERIFY — v8 eclipse (renders/makkah_eclipse_v8_1080x1920.mp4)

- 1080×1920, 30 fps, 28.0 s. Idea: «هاد مو كوكب» → pull back → «هاد على سطح بيتك» → totality on the drop (6.0) → the planet is the Makkah dish.
- src/v8/scene.js renders the planet, eclipse and outro disc; src/v7/scene.js?night renders the night flight (dish → tower only). Build: scripts/build_v8.py. Frames: scripts/render8.cjs and `NIGHT=1 scripts/render3d.cjs`, then scripts/encode_v8.sh.
- Outro: the original white logo parts sit inside the rendered disc (same centre, radius and easing as OUT in scene.js). Card text, address and phones unchanged, English numerals, on screen for 5 s.
- Music: scripts/sound_v8.py repeats one bar of the client's track so the drop lands on 6.0 and the track ends on 28.0.
- No Higgsfield credits were spent on v8.
- Checked: HyperFrames lint 0 errors, full frame sheet by eye, -13.9 LUFS, peak -1.2 dBFS. Not checked by ear.
- Fixed here: #shine sat visible in the top-left corner from frame 0 (a faint diagonal strip that v7 still has).

# VERIFY — v7 (renders/makkah_wireless_v7_1080x1920.mp4)

- Procedural 3D dusk city (src/v7/scene.js, three.js) → generated people → client's real installs → technician hero → 3D dish logo → v5 brand outro. Built by scripts/build_v7.py.
- 3D dish modelled on the client's own footage; supplied logo on its back; the beam goes from the dish to the tower only.
- Technician: still edited from a real frame of the client's dish. The original logo is composited afterwards (scripts/logo_on_dish.py, scripts/hero_back.py), never generated.
- «شغلنا بحمص» sits only over real client footage and leaves before the sticker close-up, so it never touches the phone numbers.
- Rejected: generated Homs mosque (inaccurate), h1/h3/h4 (wrong dish type), h9 (weak technician), h5 (unused).
- 1080×1920, 30 fps, 22.0 s, 660 frames. Loudness -13.9 LUFS, peak -1.4 dBFS. HyperFrames lint: 0 errors. Full-length frame sheet reviewed by eye.
- Idle titles are now fully hidden: their text shadow leaked at the mask edge.
- Window lighting noise (interpolated hash seed) fixed with flat varyings.

# VERIFY — v6 (renders/makkah_wireless_v6_1080x1920.mp4)

- New cinematic kinetic cut (src/v6, built by scripts/build_v6.py into index.html): masked kinetic Arabic type in Lama Sans, a split screen (rooftop dish over the real tower, the beam crosses the seam from the dish to the tower top), a three-strip grid, whip cuts, a light leak, film grain and an iris that opens on the Makkah sticker.
- Three new 480p Higgsfield shots (5 credits each, upscaled x2 with Real-ESRGAN, then to 1080×1920): the dish pull-back (0–3 s), the rising rooftop move (7.5–8.5 s) and the golden-hour drone flight to the tower (9.5–11 s). A fourth shot (tower orbit) was rejected for a floating ring artifact.
- Text never covers the sticker: «وثابتة» sits at y 1460 under the strips; «لسطح بيتك مباشرة» sits above the split seam.
- SFX cues: sfx_cues_v6.json; mix: `python3 scripts/mix.py renders/v6_silent.mp4 renders/makkah_wireless_v6_1080x1920.mp4 sfx_cues_v6.json`.

# VERIFY — v5 (renders/makkah_wireless_v5_1080x1920.mp4)

- 1080×1920, 30 fps, 22.0 s, H.264 CRF 18 + AAC 192k, 34 MB.
- Loudness: -13.9 LUFS integrated, -1.4 dBFS true peak (target -14 / <= -1).
- Music: client's Higgsfield track, cut from 3.55 s so its drop lands on video 4.5 s; cuts on the 0.5 s beat grid; fade-out 20.6–22.0.
- Signal direction: both beam shots draw from the tracked dish centre to the tower pictogram labelled «البرج» (qa/snap/bm.jpg). No dish-to-dish lines.
- The beam is drawn through a GSAP function-property setter (not onUpdate), so it renders on every seek. Checked in Playwright.
- Sticker, logo and phone numbers are unaltered; the outro uses the supplied logo parts and the card text verbatim. English numerals.
- No engineer name in added graphics.
- Frame sheet: qa/v4/sheet.jpg. HyperFrames lint: 0 errors, 0 warnings.
- v5 adds the client's two Higgsfield clips (upscaled 720→1080, 24→30 fps): the real tower at 2.0–3.0 and the city with the tower at 11.5–12.5, each with a green ring on the tower top. From the drone clip only the part after 3.45 s is used, because its foreground TV dish is not the wireless dish and is not aimed at the tower.
- Typography: Lama Sans SemiBold, the client's brand font. Frame sheet: qa/v5/sheet.jpg.
- Open: the hook text is still a placeholder (option 1).
