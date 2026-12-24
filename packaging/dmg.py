"""Disk image for macOS: a window with the app, an arrow and the Applications folder. python packaging/dmg.py FILE.png draws a preview."""
import sys
from pathlib import Path
W,H=660,420; APP,APPS=(165,225),(495,225); ICON=128  # window, centres of the two icons, icon size in points

def background(scale=1):
    from PIL import Image, ImageDraw, ImageFont
    k=4*scale; im=Image.new('RGB',(W*k,H*k),'#101820'); d=ImageDraw.Draw(im); c=lambda *v:tuple(round(x*k) for x in v)
    for x in range(30,W,40): d.line(c(x,0,x,H),fill='#1C2831',width=k)
    for y in range(10,H,40): d.line(c(0,y,W,y),fill='#1C2831',width=k)
    for x,y in (APP,APPS): d.rounded_rectangle(c(x-95,y-85,x+95,y+110),20*k,fill='#5F7A8C')  # Finder writes the names black or white: both are readable on this tone
    y=APP[1]; d.rounded_rectangle(c(277,y-5,376,y+5),5*k,fill='#58B8E8'); d.line(c(350,y-26,378,y,350,y+26),fill='#58B8E8',width=10*k,joint='curve')
    for q in (y-26,y+26): d.ellipse(c(345,q-5,355,q+5),fill='#58B8E8')
    d.text(c(W/2,48),'Drag the app to Applications',fill='#E9F0F5',font=ImageFont.load_default(26*k),anchor='mm')
    d.text(c(W/2,84),'Then open it from there',fill='#9CAFBF',font=ImageFont.load_default(15*k),anchor='mm')
    return im.resize((W*scale,H*scale),Image.LANCZOS)

def build(app,file,name,folder):
    """Write the image. dmgbuild stores the look of the window in the image itself, without Finder; it combines the two background sizes."""
    import dmgbuild
    folder.mkdir(parents=True,exist_ok=True); background().save(folder/'background.png'); background(2).save(folder/'background@2x.png',dpi=(144,144))
    dmgbuild.build_dmg(str(file),name,settings={'format':'UDZO','files':[str(app)],'symlinks':{'Applications':'/Applications'},'icon':str(Path(__file__).with_name('icon.icns')),
        'background':str(folder/'background.png'),'window_rect':((200,200),(W,H+28)),'icon_size':ICON,'text_size':13,'icon_locations':{app.name:APP,'Applications':APPS}})

if __name__=='__main__':
    im=background(2)
    try:
        from PIL import Image
        icon=Image.open(Path(__file__).with_name('icon.ico')).convert('RGBA').resize((ICON*2,ICON*2)); im.paste(icon,(APP[0]*2-ICON,APP[1]*2-ICON),icon)
    except OSError: pass
    im.save(sys.argv[1])
