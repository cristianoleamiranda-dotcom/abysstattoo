---
name: abyss-black-friday-editorial-motion
description: Production guidance for ABYSS Tattoo Studio Black Friday campaign Reels based on the approved black editorial poster identity. Use when animating or adapting tattoo, jewelry, piercing, offer, or gift-card campaign artwork.
---

# ABYSS Black Friday Editorial Motion Skill

Read `docs/ABYSS_BLACK_FRIDAY_EDITORIAL_MOTION.md` and `docs/production/ABYSS_BLACK_FRIDAY_RENDER_PACK.md` before creating campaign outputs.

## Approved art direction
- The user's supplied posters are the art-direction masters. Do not redesign.
- Preserve source photos, tattoos, anatomy, jewelry, logo, text, prices, and conditions.
- Editorial black/white/silver with muted champagne accents. No neon violet or cyberpunk.
- Use restrained 2.5D parallax, mask reveals, line-draw, typography tracking/stagger, subtle smoke, fine grain and controlled camera motion.
- Never rely on generative video to render exact promotional copy; use verified overlays.
- Vertical adaptation is a deliberate recomposition, not a blind crop.
- Use the official offer rules from the campaign doc; do not stack or imply combined benefits.
- Free/open-source tools are preferred where viable; verify licenses. External skills are references, not automatically installed.

## Reproducible poster render pipeline
Script: `scripts/render_black_friday_campaign.py`
Input posters:
- `assets/campaign/black-friday-tattoo.jpg`
- `assets/campaign/black-friday-jewelry-piercing.jpg`

Install `requirements-motion.txt`, then run the script. Outputs are written to `film/black-friday/`: scene cards and silent H.264 masters at 1080×1920, 30 fps, 15 seconds. It uses editorial poster crops, blurred backplanes, camera zoom/pan, typography overlays, six scene cuts and a WhatsApp end card.

This is a restrained poster-based 2.5D motion treatment, not a true 3D reconstruction or character-level typography rig. For a higher-end pass, separate type into alpha layers and animate line/word stagger, tracking and mask reveals in Remotion/GSAP or After Effects.

## Workflow
1. Inspect the supplied poster and check dates, copy, pricing and conditions.
2. Build the vertical storyboard and safe-area layout.
3. Preserve source artwork; composite campaign typography as editable layers.
4. Animate camera and typography with controlled timing, easing and beat sync.
5. Add original/licensed sound design after the silent master render.
6. QA: spelling, offer conditions, mobile readability, safe areas, source fidelity, playback, codec, FPS and duration.
7. Deliver MP4s, source/project, previews, QA report and concise change log.

## Negative constraints
No redesign, neon, cyberpunk, aggressive glitch, random particles, distortion, morphing text, altered tattoos/jewelry/anatomy, excessive motion blur, obscured CTA, expired offers, unverified prices, unsafe procedure imagery or claims of true 3D when using flat poster assets.
