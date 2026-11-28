#!/usr/bin/env python3
"""Render ABYSS Black Friday editorial Reels from the approved poster masters.

Inputs (not committed; place the approved originals here):
  assets/campaign/black-friday-tattoo.jpg
  assets/campaign/black-friday-jewelry-piercing.jpg
Outputs:
  film/black-friday/<campaign>-scenes/*.jpg
  film/black-friday/abyss-black-friday-<campaign>-15s-1080x1920-30fps.mp4

Requires Pillow and imageio-ffmpeg. The render is editorial 2.5D, not true 3D.
"""
from pathlib import Path
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import imageio_ffmpeg

ROOT = Path(__file__).resolve().parents[1]
WIDTH, HEIGHT, FPS, SCENE_SECONDS = 1080, 1920, 30, 2.5
FRAMES_PER_SCENE = int(FPS * SCENE_SECONDS)
ASSETS = ROOT / "assets" / "campaign"
OUTPUT = ROOT / "film" / "black-friday"

BLACK = (5, 5, 5)
CHARCOAL = (17, 17, 17)
IVORY = (241, 238, 231)
SILVER = (190, 190, 186)
CHAMPAGNE = (157, 132, 101)
HAIRLINE = (220, 218, 212, 105)

FONT_CANDIDATES = {
    "serif": [
        "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    ],
    "sans": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ],
    "sans_bold": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ],
    "mono": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    ],
}


def load_font(role, size):
    for candidate in FONT_CANDIDATES[role]:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def fit_font(role, text, size, max_width, minimum=18):
    current = size
    while current > minimum:
        font = load_font(role, current)
        if font.getlength(text) <= max_width:
            return font
        current -= 2
    return load_font(role, minimum)


def open_master(filename):
    path = ASSETS / filename
    if not path.is_file():
        raise FileNotFoundError(
            f"Missing approved poster: {path}\n"
            "Add the original campaign poster to assets/campaign/; "
            "the pipeline will not invent or substitute source artwork."
        )
    return Image.open(path).convert("RGB")


def cover_crop(image, size, focus=(0.5, 0.5)):
    target_w, target_h = size
    scale = max(target_w / image.width, target_h / image.height)
    resized = image.resize(
        (round(image.width * scale), round(image.height * scale)),
        Image.Resampling.LANCZOS,
    )
    left = round((resized.width - target_w) * focus[0])
    top = round((resized.height - target_h) * focus[1])
    left = max(0, min(left, resized.width - target_w))
    top = max(0, min(top, resized.height - target_h))
    return resized.crop((left, top, left + target_w, top + target_h))


def editorial_background(master):
    bg = cover_crop(master, (WIDTH, HEIGHT))
    bg = bg.filter(ImageFilter.GaussianBlur(34))
    bg = ImageEnhance.Brightness(bg).enhance(0.25)
    return Image.blend(bg, Image.new("RGB", bg.size, BLACK), 0.52).convert("RGBA")


def draw_tracking(draw, xy, text, font, fill, tracking=4):
    x, y = xy
    for char in text:
        draw.text((x, y), char, font=font, fill=fill)
        x += draw.textlength(char, font=font) + tracking


def draw_frame(draw, box, color=HAIRLINE, width=2, inset=10):
    x1, y1, x2, y2 = box
    draw.rectangle(box, outline=color, width=width)
    draw.rectangle(
        (x1 + inset, y1 + inset, x2 - inset, y2 - inset),
        outline=(220, 218, 212, 34),
        width=1,
    )


def poster_panel(canvas, master, box, focus):
    x1, y1, x2, y2 = box
    panel = cover_crop(master, (x2 - x1, y2 - y1), focus)
    panel = ImageEnhance.Contrast(panel).enhance(1.06)
    canvas.alpha_composite(panel.convert("RGBA"), (x1, y1))
    draw = ImageDraw.Draw(canvas)
    draw_frame(draw, box, color=(220, 218, 212, 165), width=2)


def add_header(draw, category, scene_number):
    draw_tracking(draw, (76, 66), "ABYSS TATTOO STUDIO", load_font("mono", 19), IVORY, 4)
    draw.text((1004, 64), "26 NOV — 02 DIC", font=load_font("mono", 17),
              fill=SILVER, anchor="ra")
    draw.line((76, 116, 1004, 116), fill=HAIRLINE, width=1)
    draw_tracking(draw, (76, 146), category.upper(), load_font("sans", 18),
                  SILVER, 7)
    draw.text((1004, 145), f"{scene_number:02d} / 06",
              font=load_font("mono", 17), fill=CHAMPAGNE, anchor="ra")


def add_footer(draw, compact=False):
    y = 1785 if compact else 1810
    draw.line((76, y - 28, 1004, y - 28), fill=HAIRLINE, width=1)
    draw_tracking(draw, (76, y), "SAN BERNARDO", load_font("mono", 17),
                  SILVER, 3)
    draw.text((1004, y), "WHATSAPP +56 9 4778 6839",
              font=load_font("mono", 17), fill=IVORY, anchor="ra")


def make_scene(master, category, scene_no, title, subtitle="", offer="",
               detail="", focus=(0.5, 0.5), final=False):
    canvas = editorial_background(master)
    draw = ImageDraw.Draw(canvas)
    add_header(draw, category, scene_no)

    # Keep the source poster as the photographic master. Recompose it inside
    # a framed vertical window instead of blindly cropping the whole poster.
    panel_box = (76, 218, 1004, 1040)
    poster_panel(canvas, master, panel_box, focus)

    draw = ImageDraw.Draw(canvas)
    # Fine technical registration marks and quiet editorial grid.
    for x in (76, 1004):
        draw.line((x, 190, x, 1080), fill=(220, 218, 212, 34), width=1)
    draw.line((76, 1080, 1004, 1080), fill=HAIRLINE, width=1)

    title_font = fit_font("serif", title, 112, 920, 54)
    draw.text((76, 1110), title, font=title_font, fill=IVORY)
    if subtitle:
        draw_tracking(draw, (80, 1250), subtitle.upper(),
                      fit_font("sans", subtitle.upper(), 25, 920, 17),
                      SILVER, 2)
    if offer:
        offer_font = fit_font("serif", offer, 104, 920, 44)
        draw.text((76, 1330), offer, font=offer_font, fill=CHAMPAGNE)
    if detail:
        detail_font = fit_font("sans", detail, 25, 920, 17)
        draw.text((80, 1470), detail, font=detail_font, fill=IVORY)

    if final:
        draw.line((76, 1575, 1004, 1575), fill=HAIRLINE, width=1)
        draw_tracking(draw, (76, 1610), "RESERVA / CONSULTA",
                      load_font("sans_bold", 24), IVORY, 3)
        draw.text((1004, 1607), "+56 9 4778 6839",
                  font=load_font("mono", 27), fill=IVORY, anchor="ra")
        draw.text((76, 1670), "JOSÉ JOAQUÍN PÉREZ 528 · SAN BERNARDO",
                  font=load_font("mono", 19), fill=SILVER)
        draw.text((1004, 1670), "PROMOCIONES NO ACUMULABLES",
                  font=load_font("mono", 16), fill=CHAMPAGNE, anchor="ra")
    else:
        add_footer(draw, compact=True)

    draw_frame(draw, (32, 28, 1048, 1892), color=(220, 218, 212, 105), width=2)
    return canvas.convert("RGB")


CAMPAIGNS = {
    "tattoo": {
        "source": "black-friday-tattoo.jpg",
        "category": "TATTOO",
        "scenes": [
            ("BLACK FRIDAY", "ARTE · DISCIPLINA · LEGADO", "", "", (0.50, 0.45)),
            ("TATUAJES", "EN TRABAJOS SOBRE $50.000", "25% OFF", "", (0.24, 0.48)),
            ("TU ARTE", "TU HISTORIA · TU PIEL", "", "", (0.53, 0.52)),
            ("ELIGE TU BENEFICIO", "TATUAJES SOBRE $60.000", "25% OFF  O  PERFORACIÓN BÁSICA GRATIS", "BENEFICIOS ALTERNATIVOS · NO ACUMULABLES", (0.52, 0.50)),
            ("GIFT CARD", "SALDO ADICIONAL", "+25%", "EN LA COMPRA DE UNA GIFT CARD", (0.83, 0.49)),
            ("ABYSS", "TATTOO STUDIO · SAN BERNARDO", "", "", (0.50, 0.50)),
        ],
    },
    "jewelry": {
        "source": "black-friday-jewelry-piercing.jpg",
        "category": "JEWELRY",
        "scenes": [
            ("BLACK FRIDAY", "JOYERÍA · DETALLES QUE DEFINEN", "", "", (0.20, 0.40)),
            ("JOYERÍA", "COMPRAS SOBRE $25.000", "PERFORACIÓN GRATIS", "CON JOYERÍA BÁSICA INCLUIDA", (0.50, 0.47)),
            ("METAL", "PRECISIÓN · FORMA · EXPRESIÓN", "", "", (0.66, 0.48)),
            ("TU ESTILO", "ELIGE TU PIEZA · ATRÉVETE", "", "", (0.85, 0.70)),
            ("GIFT CARD", "SALDO ADICIONAL", "+25%", "EN LA COMPRA DE UNA GIFT CARD", (0.50, 0.82)),
            ("ABYSS", "TATTOO STUDIO · SAN BERNARDO", "", "", (0.50, 0.50)),
        ],
    },
    "piercing": {
        "source": "black-friday-jewelry-piercing.jpg",
        "category": "PIERCING",
        "scenes": [
            ("BLACK FRIDAY", "PIERCING · BODY / EXPRESSION", "", "", (0.14, 0.42)),
            ("TU CUERPO", "TU ESTILO · TU ELECCIÓN", "", "", (0.87, 0.72)),
            ("PERFORACIONES", "SELECCIONADAS", "$25.000", "PRECIO ESPECIAL", (0.86, 0.43)),
            ("ELIGE TU JOYA", "RENUEVA TU LOOK", "", "", (0.16, 0.45)),
            ("ABYSS", "PROFESIONAL · SEGURO · PERSONALIZADO", "", "", (0.84, 0.75)),
            ("ABYSS", "TATTOO STUDIO · SAN BERNARDO", "", "", (0.50, 0.50)),
        ],
    },
}


def render_campaign(name, config):
    master = open_master(config["source"])
    scene_dir = OUTPUT / f"{name}-scenes"
    scene_dir.mkdir(parents=True, exist_ok=True)
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    segment_paths = []

    for index, (title, subtitle, offer, detail, focus) in enumerate(config["scenes"], 1):
        still = scene_dir / f"{index:02d}.jpg"
        make_scene(
            master, config["category"], index, title, subtitle, offer,
            detail, focus, final=(index == 6),
        ).save(still, quality=95, subsampling=0)

        segment = scene_dir / f"{index:02d}.mp4"
        # Render at native 1080x1920. No 720p intermediate enlargement.
        zoom = (
            "zoompan=z='min(1.035,1+0.00045*on)':"
            "x='iw/2-(iw/zoom/2)+1.5*sin(on/28)':"
            "y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,"
            "format=yuv420p"
        )
        subprocess.run([
            ffmpeg, "-y", "-hide_banner", "-loglevel", "error",
            "-loop", "1", "-framerate", str(FPS), "-i", str(still),
            "-vf", zoom, "-frames:v", str(FRAMES_PER_SCENE),
            "-c:v", "libx264", "-preset", "medium", "-crf", "18",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(segment),
        ], check=True)
        segment_paths.append(segment)

    concat_file = scene_dir / "concat.txt"
    concat_file.write_text(
        "".join(f"file '{path.as_posix()}'\n" for path in segment_paths),
        encoding="utf-8",
    )
    final_path = OUTPUT / (
        f"abyss-black-friday-{name}-15s-1080x1920-30fps.mp4"
    )
    subprocess.run([
        ffmpeg, "-y", "-hide_banner", "-loglevel", "error",
        "-f", "concat", "-safe", "0", "-i", str(concat_file),
        "-c", "copy", "-movflags", "+faststart", str(final_path),
    ], check=True)
    print(f"Rendered: {final_path}")


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    missing = [config["source"] for config in CAMPAIGNS.values()
               if not (ASSETS / config["source"]).is_file()]
    if missing:
        raise SystemExit(
            "Campaign source assets are missing from assets/campaign/: "
            + ", ".join(sorted(set(missing)))
        )
    for name, config in CAMPAIGNS.items():
        render_campaign(name, config)


if __name__ == "__main__":
    main()
