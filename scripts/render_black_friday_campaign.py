#!/usr/bin/env python3
"""Render 3 ABYSS Black Friday 15s vertical editorial Reels from supplied poster images.
Install: python -m pip install pillow imageio-ffmpeg
Inputs: assets/campaign/black-friday-tattoo.jpg and black-friday-jewelry-piercing.jpg
Output: film/black-friday/ (scene cards and MP4 masters)
"""
from pathlib import Path
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import imageio_ffmpeg

ROOT=Path(__file__).resolve().parents[1]; W,H=720,1280; SEG=2.5; FPS=30
ASSETS=ROOT/'assets/campaign'; OUT=ROOT/'film/black-friday'
SERIF='/usr/share/fonts/truetype/noto/NotoSerif-ExtraCondensedThin.ttf'; SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; SANSB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
CREAM=(239,235,228); SILVER=(181,179,174); CHAMP=(171,143,109); BLACK=(5,5,5)
def font(p,s):
 try:return ImageFont.truetype(p,s)
 except:return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
def fit(p,text,size,maxw):
 f=font(p,size)
 while f.size>12 and f.getlength(text)>maxw:f=font(p,f.size-1)
 return f
def crop(im,focus):
 w,h=im.size; scale=max(W/w,H/h)*1.04; nw,nh=int(w*scale),int(h*scale); im=im.resize((nw,nh),Image.Resampling.LANCZOS)
 x=max(0,min(nw-W,int(focus[0]*nw-W/2))); y=max(0,min(nh-H,int(focus[1]*nh-H/2))); return im.crop((x,y,x+W,y+H))
def scene(poster,focus,title,sub,offer='',detail='',cta=False,idx=1):
 bg=poster.resize((W,H)).filter(ImageFilter.GaussianBlur(28)); bg=Image.blend(bg,Image.new('RGB',(W,H),BLACK),.72)
 im=bg.convert('RGBA'); photo=crop(poster,focus).resize((636,616),Image.Resampling.LANCZOS); im.alpha_composite(photo.convert('RGBA'),(42,132)); d=ImageDraw.Draw(im)
 d.rectangle((24,24,W-24,H-24),outline=(*CHAMP,150),width=1); d.rectangle((31,31,W-31,H-31),outline=(255,255,255,35),width=1)
 d.text((48,50),'ABYSS TATTOO STUDIO',font=font(MONO,12),fill=(*CREAM,200)); d.text((672,50),'26 NOV — 02 DIC',font=font(MONO,11),fill=(*SILVER,180),anchor='ra')
 d.rectangle((42,132,678,748),outline=(*CHAMP,210),width=1); d.rectangle((24,770,696,1256),fill=(0,0,0,222))
 d.text((42,788),title,font=fit(SERIF,title,70,625),fill=(*CREAM,255)); d.text((45,865),sub,font=fit(SANSB,sub,22,620),fill=(*SILVER,255))
 if offer:d.text((45,918),offer,font=fit(SERIF,offer,66,620),fill=(*CREAM,255))
 if detail:d.text((48,1008),detail,font=fit(SANS,detail,18,620),fill=(*SILVER,255))
 if cta:
  d.line((45,1048,675,1048),fill=(*CHAMP,180),width=1); d.text((45,1068),'RESERVA / WHATSAPP',font=font(SANSB,19),fill=(*CREAM,255)); d.text((45,1104),'+56 9 4778 6839',font=font(MONO,20),fill=(*CREAM,255)); d.text((45,1145),'JOSÉ JOAQUÍN PÉREZ 528 · SAN BERNARDO',font=fit(MONO,'JOSÉ JOAQUÍN PÉREZ 528 · SAN BERNARDO',12,620),fill=(*SILVER,240)); d.text((45,1180),'PROMOCIONES NO ACUMULABLES',font=font(MONO,12),fill=(*CHAMP,255))
 else:
  d.text((45,1090),'PROMOCIONES NO ACUMULABLES',font=font(MONO,13),fill=(*CHAMP,255)); d.text((45,1130),'SAN BERNARDO · WHATSAPP +56 9 4778 6839',font=fit(MONO,'SAN BERNARDO · WHATSAPP +56 9 4778 6839',11,620),fill=(*SILVER,230))
 d.text((672,785),f'{idx:02d}',font=font(SERIF,48),fill=(*CHAMP,190),anchor='ra'); d.line((42,124,678,124),fill=(220,220,220,45),width=1)
 return im.convert('RGB')
CAMPAIGNS={
'tattoo':('black-friday-tattoo.jpg',[
((.50,.22),'BLACK FRIDAY','TATTOO · ARTE / DISCIPLINA / LEGADO','',''),((.25,.50),'TATUAJES','SOBRE $50.000','25% OFF',''),((.53,.52),'TU ARTE.','TU HISTORIA. TU PIEL.','',''),((.50,.84),'SOBRE $60.000','ELIGE UN BENEFICIO','25% OFF','O PERFORACIÓN BÁSICA GRATIS · NO ACUMULABLE'),((.85,.49),'GIFT CARD','VALOR ADICIONAL','+25%','SALDO EXTRA AL COMPRAR TU GIFT CARD'),((.50,.50),'ABYSS','TATTOO STUDIO · SAN BERNARDO','','')]),
'jewelry':('black-friday-jewelry-piercing.jpg',[
((.20,.42),'BLACK FRIDAY','JEWELRY · UN DETALLE CAMBIA TODO','',''),((.50,.48),'JOYERÍA','COMPRAS SOBRE $25.000','PERFORACIÓN GRATIS','JOYERÍA BÁSICA INCLUIDA'),((.66,.48),'PRECISIÓN','METAL · FORMA · EXPRESIÓN','',''),((.86,.68),'ELIGE TU PIEZA','TU ESTILO. TU PERSONALIDAD.','',''),((.50,.84),'GIFT CARD','VALOR ADICIONAL','+25%','SALDO EXTRA AL COMPRAR TU GIFT CARD'),((.50,.50),'ABYSS','TATTOO STUDIO · SAN BERNARDO','','')]),
'piercing':('black-friday-jewelry-piercing.jpg',[
((.14,.42),'BLACK FRIDAY','PIERCING · BODY / EXPRESSION','',''),((.87,.72),'TU CUERPO','TU ESTILO · TU ELECCIÓN','',''),((.86,.43),'PIERCING','SELECCIONADOS','$25.000','PRECIO ESPECIAL'),((.16,.45),'ELIGE TU JOYA','RENUEVA TU LOOK','',''),((.84,.75),'PROFESIONAL','SEGURO · PERSONALIZADO','',''),((.50,.50),'ABYSS','TATTOO STUDIO · SAN BERNARDO','','')])}
def render(name,source,beats):
 poster=Image.open(source).convert('RGB'); folder=OUT/f'{name}-scenes'; folder.mkdir(parents=True,exist_ok=True); segments=folder/'segments';segments.mkdir(exist_ok=True); ff=imageio_ffmpeg.get_ffmpeg_exe()
 for i,b in enumerate(beats,1):
  still=folder/f'{i:02d}.jpg'; scene(poster,*b[:6],cta=(i==6),idx=i).save(still,quality=94)
  vf="zoompan=z='1+0.0003*on':x='iw/2-(iw/zoom/2)+2*sin(on/25)':y='ih/2-(ih/zoom/2)':d=75:s=720x1280:fps=30,scale=1080:1920:flags=lanczos,format=yuv420p"
  subprocess.run([ff,'-y','-hide_banner','-loglevel','error','-loop','1','-framerate','30','-i',str(still),'-vf',vf,'-frames:v','75','-c:v','libx264','-preset','ultrafast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(segments/f'{i:02d}.mp4')],check=True)
 concat=segments/'concat.txt'; concat.write_text(''.join(f"file '{segments/f'{i:02d}.mp4'}\\n" for i in range(1,7)))
 final=OUT/f'abyss-black-friday-{name}-15s-1080x1920-30fps.mp4'; subprocess.run([ff,'-y','-hide_banner','-loglevel','error','-f','concat','-safe','0','-i',str(concat),'-c','copy','-movflags','+faststart',str(final)],check=True); print(final)
if __name__=='__main__':
 OUT.mkdir(parents=True,exist_ok=True)
 for name,(src,beats) in CAMPAIGNS.items():render(name,ASSETS/src,beats)
