# VERIFY — the maze (renders/five/makkah_maze.mp4)

- 1080×1920, 30 fps, 28.0 s, 840 frames, h264 High yuv420p + AAC, -13.8 LUFS. Peak: full -5.4, light -5.1 dBFS. Both files decode without errors. Prompt: src/maze/PROMPT.md.
- 0-11 s is one generated Higgsfield clip, slowed down and enlarged (3.5 credits including the still). House, dish, tower and gate are our 3D models; the logo and numbers are composited by us.
- Signal goes from the rooftop dish to the tower. End screen: stone garden gate with hanging wooden boards.
- Reviewed by eye on sampled frames of the whole film and around the cuts, not in continuous playback. Score is measured, not checked by ear.

# VERIFY — the falcon (renders/five/makkah_falcon.mp4)

- 1080×1920, 30 fps, 28.0 s, 840 frames, h264 High yuv420p + AAC, -13.8 LUFS. Peak: full -3.3, light -3.0 dBFS. Both files decode without errors. Prompt: src/falcon/PROMPT.md.
- Landmarks: only the client's two photos (clock, Khalid ibn al-Walid mosque), cleaned and enlarged, with the sky extended above them and the telecom tower sharpened. Neither carries a photographer's mark; whether the client holds the rights is not confirmed.
- Falcon and moon: real footage and photos from the free Adobe Stock collection. The bird in flight is a still photo moved and bent in code, not flight footage. The dish is our 3D model with the client's logo.
- Fixed after the first full render: the head touched the opening caption; a grey ghost behind the head during the fast turn at 2.5 s (interpolated mattes). The fast turns were cut frame by frame and re-rendered, then reviewed again in the encoded file.
- Reviewed by eye on sampled frames of the whole film, not in continuous playback. Score is measured, not checked by ear. No new Higgsfield credits.

# VERIFY — the elevator (renders/five/makkah_lift.mp4)

- 1080×1920, 30 fps, 28.0 s, 840 frames, h264 High yuv420p + AAC. Full file -13.7 LUFS, peak -4.5 dBFS; light file -13.8 LUFS, peak -4.4 dBFS. Prompt: src/lift/PROMPT.md.
- The first render was not delivered: people had jagged shirt hems and hair. Figures rebuilt at a finer resolution (scripts/figures.py) and the whole film re-rendered. Reviewed by eye on sampled frames and four people frames at larger size.
- Signal goes from the rooftop dish to the tower. No Higgsfield credits. Score is measured, not checked by ear.

# VERIFY — the network, football (renders/five/makkah_net.mp4)

- 1080×1920, 28.0 s, 840 frames, -13.7 LUFS, peak -2.8 dBFS. Prompt: src/net/PROMPT.md. Score is measured, not checked by ear.

# VERIFY — Homs pop-up book (renders/five/makkah_book.mp4)

- 1080×1920, 30 fps, 28.0 s. Cover asks «شو أحلى مكان بحمص؟», pages: the new clock tower, Khalid ibn al-Walid mosque, old Homs lanes, then the answer: your home with the Makkah dish. Prompt: src/book/PROMPT.md.
- src/five/book.js. Each scene is sheared with the opening angle between wall page and floor page, so it folds like a real pop-up.
- The clock and the mosque are drawn from photos the client sent (media/homs, reference only, not in the video; one carries a photographer's name). Both minarets stand on the same side of the mosque, as in the photo. The lane is a generic old-Homs lane, not a named place.
- Score: book() in scripts/five_music.py, a waltz in D. No Higgsfield credits. Sound is measured, not checked by ear.
- Measured: full and light files 840 frames, 28.0 s, h264 High yuv420p + AAC, -13.8 LUFS, peak -4.6 dBFS, both decode without errors. Reviewed by eye on sampled frames. End page pulled back so numbers and address stay inside x 90-930; frames 621-839 re-rendered.

# VERIFY — the dot (renders/five/makkah_dot.mp4)

- 1080×1920, 30 fps, 28.0 s, 840 frames. Idea: a word without dots («فيك تقراها؟») → the dots make it «بنت», «نبت», «بيت» → a word with an empty place («شو ناقصها؟») → the Makkah dish is the dot: «نت». Prompt: src/dot/PROMPT.md.
- scripts/dot_glyphs.py and dot_shapes.py take the letter outlines from Lama Sans and split the dots from the letters (src/dot/shapes.json). بنت, نبت and بيت share the skeleton of بيت; only the dots move. The last word is folded from the same letters and ends on the font's own shape for نت.
- src/five/dot.js is one continuous shot (no cuts until the end screen at 22.0), scripts/five.cjs renders it, dot() in scripts/five_music.py is its score at 120 BPM: every dot that lands is a note.
- The mast ends below the logo. The tower stays out of frame while the word is read, so it cannot be taken for an alef.
- End screen: flip-dot wall. Digits are 5×7 dots, English numerals.
- No Higgsfield credits, no speed promises. 3D design, not footage of Homs. Sound is measured, not checked by ear.
- Finished files: 840 frames, 28.0 s, -14.0 LUFS, peaks -3.7/-3.2 dBFS. Delivered.

# VERIFY — five reels (renders/five/makkah_{domino,circle,tick,letter,vault}.mp4)

- Each 1080×1920, 30 fps, 28.0 s, 840 frames. domino = electricity (kept as the client liked it), the other four = wireless internet. Prompts and post captions: src/five/PROMPTS.md.
- Pipeline: src/five/<name>.js (three.js scene + titles on a 2D canvas, kit.js shared) → scripts/five.cjs renders every frame with at least 8 jittered sub-samples → scripts/five_music.py composes an original score per reel (fluidsynth, FluidR3 GM, plus synthesised effects) → scripts/five_qa.sh builds the full and light files, the cover, and checks them.
- End screens, one per reel, not to be reused: number tiles + logo slab, closed green ring, chat thread, letterhead on the back of the letter, vault combination wheels. Used earlier: card with icons (v5–v8), cloth banner (v9).
- Supplied logo in its original colours, on the back of the dish, nothing in front of it. In the tick reel the dish is aimed so the bracket stays below the logo. Signal: dish → tower only, and the letter reel looks at it from above so it reads as coming from the dish.
- No Higgsfield credits, no speed promises, no «بدون كابل». Everything is 3D design, not footage of Homs.
- Checked in the finished files: 840 frames, 28.0 s, 1080×1920, H.264/AAC; -13.8 to -14.4 LUFS, highest peak -1.3 dBFS (the letter reel's track was lowered 0.8 dB at the mux). Frame sheets and full-size stills by eye. The freeze reported in the tick reel is the chat screen holding still so the numbers can be read; the 0.13 s of black in the vault reel is the planned blackout before the spotlight.
- Vault: the dish is under a velvet cover until 11.6 and starts its turn side-on, so its plain front is never shown.
- Sound is measured, not checked by ear.

# VERIFY — v9 wind (renders/makkah_wind_v9_1080x1920.mp4)

- 1080×1920, 30 fps, 28.0 s. Idea: «شو الغلط بهالصورة؟» → the camera levels and the trees are the ones leaning («هي حمص») → the same wind on a badly fixed, unbranded dish → the Makkah dish holds → «الشجر بيميل / صحنك لأ».
- One world, src/v9/homs.js (street, roof, tower, signal dish → tower only). Frames: scripts/render9.cjs homs <out> <start> <end>, then scripts/encode_v9.sh, scripts/build_v9.py.
- No end card: the logo (supplied artwork, original colours) and contact details are printed on a cloth banner that unrolls down the building. Texture: scripts/banner_v9.cjs from src/v9/banner.html. Readable from 22.0 to 28.0.
- Logo on the dish in every Makkah dish shot; the pole ends below it so nothing covers it.
- Real installs 13–16 s from media/n9, n3, n4, n6. Everything else is 3D design, not footage of Homs.
- Sound: scripts/sound_v9.py (wind that follows the gusts, cloth drop) under the client's track from its start, drop on 8.0. Measured, not checked by ear.
- No Higgsfield credits were spent on v9.
- Shot wrappers start hidden in CSS (tl.set at 0 does not apply on frame 0). v8 had a black first frame because of this; its first frame was replaced with the second one.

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
