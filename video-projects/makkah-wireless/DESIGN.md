# DESIGN — Makkah Technologies · Wireless dish install reel

## Style Prompt
Clean, bright commercial reel for a local Syrian installer (Makkah Technologies, Homs).
Real rooftop footage is the hero; graphics are restrained brand-coloured layers that
explain the service (signal travelling tower → home) and close on the real logo.
Confident and trustworthy, not flashy. Arabic-first typography, RTL, English numerals.

## Colors (from the supplied logo / card)
| Role | Hex | Meaning |
|---|---|---|
| Brand blue | `#103668` | Trust / the company (text plates, outro canvas) |
| Brand green | `#43AA48` | Signal / connection / action (signal line, accents) |
| White | `#FFFFFF` | Text on footage and on blue |
| Deep blue shadow | `#0A2142` | Plate shadow, outro vignette |
| Light panel | `#F2F4F7` | Logo panel in outro (as on the business card) |

## Typography
- Arabic: **Lama Sans SemiBold** (client-supplied brand font, assets/fonts/LamaSans-SemiBold.ttf, kept out of git). One weight only: use font-weight 600 with font-synthesis none, never faux bold. Tajawal stays as fallback.
- Numbers: English digits only (0982 621 531 — 0986 955 402), `font-variant-numeric: tabular-nums`.

## Motion
- Footage always moves (stabilised handheld + slow push). Text plates enter with short
  expo/power eases, words in RTL order. Signal line draws with stroke-dashoffset.
- Transitions chosen by purpose: signal line carries tower → rooftop; light whip on
  camera-pan cuts; slow-mo + push into the sticker becomes the logo reveal.
- SFX only on real events: pulse on signal emit, swell on travel, tap on sticker focus,
  low land on logo, soft ticks on icons. Not every cut gets a whoosh.

## Safe area (1080×1920)
Text inside x 90–930, y 200–1600. Never over the dish sticker, logo or phone numbers.

## What NOT to Do
- No logo bumper at the start; logo belongs to the payoff/outro.
- Never redraw the logo — use the supplied artwork (recoloured flat only, same geometry).
- No engineer's name in added graphics (it appears only on the physical sticker in footage, untouched).
- No laser/zap SFX, no shake, no heavy glows. Music: the client's own track (media/gen/music_hf.mp3), cut on its beat grid; SFX sit under it on real on-screen events only.
- The signal always goes from the rooftop dish to the tower it is aimed at (labelled «البرج»), never dish to dish.
- No claims we can't show (no speeds, distances or "without cables").

## Hard accuracy rules (client, permanent)
- Anything real (the client's dish, logo, phone numbers, Homs landmarks) is built from a real photo or the client's footage. Never generate it from a text description.
- The dish must match the model Makkah installs: solid white round dish or white grid dish as in media/n1–n6, never a TV satellite dish.
- The Makkah logo goes on the back of the dish and on the technician's back: composite the supplied artwork, never let a model draw it, and never let anything cover it.
- Khalid ibn al-Walid Mosque: only from a real photo supplied by the client. No approximations.
- Review every shot at full size before delivery; drop anything doubtful and tell the client.
- Always ask the client and quote the credit price before any new Higgsfield generation. No exceptions.
- The end screen must be different in every video. Do not reuse the logo + services + icons + pill card from v5–v8 (client, permanent).
- The Makkah logo must be visible on the dish in every shot of a Makkah dish.

## End screens (one per reel, never repeated)
| Reel | End screen |
|---|---|
| v5–v8 | logo card with service icons |
| v9 | cloth banner on the building |
| domino | phone numbers as dominoes in front of the logo slab |
| circle | green ring closes around the logo |
| tick | chat thread |
| letter | letterhead on the back of the letter |
| vault | combination wheels under a brass logo plate |
| dot | flip-dot wall: the logo is on one giant disc, phone numbers made of flipping dots |
| book | last page of a pop-up book: logo on an arched card, numbers on stepped paper cards |
| net | football pitch from above: logo on the centre circle, the ball rolls and leaves the numbers painted on the grass |
| maze | stone garden gate at the exit: logo on a stone plaque, numbers on hanging wooden boards |
| lift | elevator control panel: logo plate on top, both numbers are buttons that light up green |
| falcon | full moon over the Homs clock: the falcon crosses it and the logo appears behind it, numbers under it |
