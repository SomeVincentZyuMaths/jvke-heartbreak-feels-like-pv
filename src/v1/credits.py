"""Title lockup and credits in the palette of the original cover."""
from PIL import Image, ImageDraw, ImageFont
from folio import FONT_DIR, INK, BRASS, SECOND, lettering


def title_art():
    image = Image.new("RGBA",(1510,400))
    d = ImageDraw.Draw(image)
    lettering(d,(755,100),"J   V   K   E",46,BRASS,False,"mm")
    italic = ImageFont.truetype(str(FONT_DIR/"georgiai.ttf"),131)
    d.text((755,223),"heartbreak",font=italic,anchor="mm",fill=INK)
    lettering(d,(394,236),"this is what",53,INK,False,"rm")
    lettering(d,(1116,236),"feels like",53,INK,False,"lm")
    return image


def source_card():
    image = Image.new("RGBA",(1920,1080),(38,6,10,168))
    d = ImageDraw.Draw(image)
    d.rectangle((128,108,1792,972), fill=(46,12,15,233),outline=(205,131,94,216),width=2)
    lettering(d,(230,210),"J V K E",41,BRASS,False)
    lettering(d,(230,309),"this is what heartbreak feels like",81,INK,False)
    d.line((232,403,1687,403),fill=(215,140,114,210),width=2)
    for i,(caption,content) in enumerate([
        ("词曲","ZVC / JVKE / Aidan Penn Peterson"),
        ("中文译词","开学恨苦"),
        ("网易云音乐","https://music.163.com/song?id=1936117399"),
        ("Apple Music","https://music.apple.com/us/song/1613552734"),
        ("钢琴改编谱","PianoBlox Sheets  ·  Hard"),
        ("谱面页面","https://pianoblox.com/sheets/this-is-what-heartbreak-feels-like"),
        ("逐音文件","https://pianoblox.com/generated/songs/this-is-what-heartbreak-feels-like/hard.json"),
    ]):
        y = 478 + 61*i
        lettering(d,(232,y),caption,28,BRASS,caption!="Apple Music")
        lettering(d,(495,y),content,27 if i>1 else 31,SECOND,i==1)
    lettering(d,(232,913),"原曲、录音、歌词、译词、封面美术与钢琴改编谱的版权归各自原作者或权利人所有。",22,SECOND)
    return image
