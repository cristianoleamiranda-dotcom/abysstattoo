# ABYSS BLACK FRIDAY — Reels render pipeline

Three 15-second vertical ads use the approved black editorial campaign identity: monumental serif display, original poster photography, thin frames, muted champagne/silver accents, technical micrographics and restrained camera motion. No neon violet/cyberpunk.

## Poster inputs
Copy the two approved source posters into `assets/campaign/`:
- `black-friday-tattoo.jpg`
- `black-friday-jewelry-piercing.jpg`

## Build
Install Python + Pillow + `imageio-ffmpeg`, then run:
```bash
python scripts/render_black_friday_campaign.py
```
Output: `film/black-friday/`. Each ad contains six editorial scenes, subtle zoom/pan motion, hard-cut rhythm, poster-image crops, offer typography and a WhatsApp end-card. H.264, 1080×1920, 30 fps, 15 seconds, silent.

## Offers included
- Tattoo: 25% off tattoos over $50,000. Tattoos over $60,000: choose one benefit—25% discount OR free basic piercing. Benefits cannot be combined.
- Jewelry: purchase over $25,000 includes free piercing service with basic jewelry.
- Piercing: selected piercings $25,000.
- Gift cards: +25% additional balance.

Verify dates, participating items, availability and conditions before publishing. Add licensed/original music and SFX after the silent master export.

## Creative/technical boundary
The video is poster-based editorial 2.5D: cropping, a blurred background plane, camera zoom/pan, graphic frames and copy overlays. It is not a true 3D product/character reconstruction. Exact campaign typography is composited by the script, not generated in AI video.
