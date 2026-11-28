# ABYSS BLACK FRIDAY — Reels render pipeline

Three 15-second vertical ads based on the approved poster masters and the official dark editorial identity: black/charcoal, editorial white, silver/smoke gray, muted aged champagne, monumental high-contrast serif, fine overlapping frames, technical micrographics and real campaign photography. No neon violet, cyberpunk or generic futuristic treatment.

## Source assets

Place the two original poster files here (not committed by default):
- `assets/campaign/black-friday-tattoo.jpg`
- `assets/campaign/black-friday-jewelry-piercing.jpg`

The renderer intentionally stops with a clear error if either input is missing. It does not silently substitute stock images or generate a replacement.

## Build

```bash
python -m pip install -r requirements-motion.txt
python scripts/render_black_friday_campaign.py
```

Output:
- `film/black-friday/tattoo-scenes/`
- `film/black-friday/jewelry-scenes/`
- `film/black-friday/piercing-scenes/`
- Three H.264 MP4 masters in `film/black-friday/`

Each scene is composed at native 1080 × 1920 and rendered as 75 frames at 30 fps. Six scenes produce 450 frames / 15 seconds per Reel. No 720p intermediate master is enlarged. The source poster is treated as the photographic master inside a framed vertical window, with a softened background plane, fine editorial borders and verified offer copy.

## Offers represented

- Tattoo: 25% off tattoos over $50,000. For tattoos over $60,000, choose one benefit: 25% discount OR free basic piercing. Benefits cannot be combined.
- Jewelry: purchase over $25,000 includes free piercing service with basic jewelry included.
- Piercing: selected piercings $25,000 (selected services normally priced over $30,000).
- Gift card: +25% additional balance.

The campaign posters show PREVENTA 26/11 and campaign dates 26 NOV — 02 DIC. Confirm that dates and conditions remain valid before reuse or publication.

## QA

Use ffprobe to verify every final file:
```bash
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt -show_entries format=duration -of json film/black-friday/abyss-black-friday-tattoo-15s-1080x1920-30fps.mp4
```

Expected: H.264, 1080 × 1920, 30/1 fps, yuv420p, 15.000 seconds. Repeat for Jewelry and Piercing. Also inspect the actual frames on a phone: safe areas, readability, photo fidelity, CTA and offer wording.

## Honest production boundary

This is a poster-based editorial 2.5D pipeline. It creates full-resolution vertical scene compositions and a restrained camera push-in. It is not true 3D reconstruction, full automatic layer separation, word-level typographic rigging, volumetric smoke simulation or a finished sound mix. Add original/licensed music and SFX in a separate finishing pass.
