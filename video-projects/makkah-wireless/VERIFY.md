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
