# VERIFY — makkah_wireless_v3_1080x1920.mp4 (draft for client review)

- sha256 (prefix): c93d0e5c285cbb53
- ffprobe: H.264 High, 1080x1920, 30 fps, yuv420p, AAC 48 kHz stereo, 24.0 s, 35.0 MB.
- Loudness (final file): -16.6 LUFS integrated, -1.25 dBTP (target -16 / <= -1). SFX-led, no speech, no music.
- HDR source (PQ/BT.2020) tone-mapped to BT.709 (mobius) + per-clip white balance measured on the white dish.
- Stabilisation: vidstab 2-pass on all 5 clips. Slow motion from native 120 fps (v3).
- Signal line tracked to the dish with LK optical flow (assets/dish_track*.json), checked on frames 0/30/60/90/120/149.
- Inspected: 28-frame review sheet, 8-frame strips at every transition (4.85, 8.85, 11.55, 14.95, 18.45), before/after (qa/before_after.jpg), overlay snapshots.
- Brand: logo parts cut from the supplied logo.jpg (recoloured flat, geometry unchanged); icons cut from the supplied card. Sticker text in footage untouched. No engineer name in added graphics.
- HyperFrames lint: 0 errors, 0 warnings.

## Known limits / open items
- Hook text "النت عندك ضعيف أو بيقطع؟" is a placeholder until the client picks the wording.
- Font is Tajawal (stand-in); swap to Lama Sans when supplied.
- No real listening pass possible in this environment: audio checked by measurement and cue timing only.
- 1–2 px soft dark fringe at the frame edge during the 0.2 s whip blur frames.
