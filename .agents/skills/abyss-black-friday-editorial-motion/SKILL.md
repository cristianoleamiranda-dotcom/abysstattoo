---
name: abyss-black-friday-editorial-motion
description: Production guidance and reproducible render pipeline for ABYSS Tattoo Studio Black Friday Reels using the user's approved dark editorial poster identity.
---

# ABYSS Black Friday Editorial Motion

Read `docs/ABYSS_BLACK_FRIDAY_EDITORIAL_MOTION.md` and `docs/production/ABYSS_BLACK_FRIDAY_RENDER_PACK.md` before producing campaign outputs.

## Source of truth
- The user's two supplied campaign posters are the visual masters.
- Preserve their dark editorial composition: monumental high-contrast serif, black/white/silver/smoke-gray, muted aged-champagne accents, fine overlapping frames, grids, crosshairs, microcopy, real tattoo/jewelry photography and circular ABYSS skull emblem.
- No neon violet, cyberpunk, generic futuristic look or redesign.
- Recompose for vertical; never blindly crop the horizontal poster.
- Preserve source photos, tattoos, anatomy, jewelry, logo, spelling, prices and promotional conditions.

## Motion direction
Slow cinematic push-in; restrained 2.5D parallax; mask reveals; line-draw frames; subtle tracking/stagger; slowly moving smoke behind content; fine print grain; restrained metallic reflection. No text morphing, anatomy/product distortion, aggressive glitch, random particles, shake or CTA obstruction.

## Commercial guardrails
- Tattoos over $50,000: 25% off.
- Tattoos over $60,000: choose one benefit—25% off OR one basic piercing free. Never stack.
- Jewelry purchase over $25,000: free piercing service with basic jewelry included.
- Selected piercings: $25,000 (normally over $30,000).
- Gift cards: +25% balance.
- Poster dates: PREVENTA 26/11; 26 NOV — 02 DIC. Validate date validity before publishing/reusing.

## Reproducible render
Script: `scripts/render_black_friday_campaign.py`.
Inputs:
- `assets/campaign/black-friday-tattoo.jpg`
- `assets/campaign/black-friday-jewelry-piercing.jpg`

Install `requirements-motion.txt`, then run the script. It fails clearly if source posters are absent. It creates six 2.5-second scenes per Reel, composed at native 1080 × 1920 / 30 fps, then exports silent H.264 MP4 masters. This is restrained poster-based 2.5D, not true 3D or a complete sound mix.

## QA
Verify the actual MP4s with ffprobe and inspect the frames on mobile. Check 1080 × 1920, 30 fps, 15.000 seconds, H.264/yuv420p, readability, safe areas, source fidelity, logo, offers and CTA. Never claim successful renders without the source files and output files being present and inspected.

External repositories/tools are references only unless separately installed and verified. Prefer free/open-source tools when appropriate; check licenses.
