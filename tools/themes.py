import colorsys, pathlib, zipfile
root = pathlib.Path(__file__).resolve().parents[1]
def color(h,s,v):
    r,g,b = (round(x*255) for x in colorsys.hsv_to_rgb(h%1,s,v))
    return (0xff000000 | r<<16 | g<<8 | b) - 2**32
def theme(i):
    h=(i%300)/300
    family=i//300
    dark=family%2==0
    v=.12 if dark else .96
    sat=.15+family//2*.035
    bg=color(h,sat,v)
    panel=color(h,sat*.7,.19 if dark else 1)
    ink=color(h,.08,.98 if dark else .12)
    accent=color(h,.65,.95 if dark else .55)
    out=color(h,sat,.29 if dark else .86)
    keys={"windowBackgroundWhite":panel,"windowBackgroundGray":bg,"windowBackgroundWhiteBlackText":ink,"actionBarDefault":panel,"actionBarDefaultTitle":ink,"actionBarDefaultIcon":ink,"chat_messagePanelBackground":panel,"chat_messagePanelText":ink,"chat_inBubble":panel,"chat_outBubble":out,"chat_messageTextIn":ink,"chat_messageTextOut":ink,"chat_wallpaper":bg,"chat_wallpaper_gradient_to1":color(h+.08,sat,v),"chat_wallpaper_gradient_to2":color(h+.16,sat,v),"chat_wallpaper_gradient_to3":color(h+.24,sat,v),"chat_outBubbleGradient1":color(h+.035,sat,.27 if dark else .88),"chat_messagePanelSend":accent,"chats_name":ink,"chats_message":ink,"chats_unreadCounter":accent}
    return "".join(f"{k}={v}\n" for k,v in keys.items())
def main():
    output=root/"NightGram-9000-Themes.zip"
    seen=set()
    with zipfile.ZipFile(output,"w",zipfile.ZIP_DEFLATED) as z:
        for i in range(9000):
            data=theme(i)
            if data in seen: raise RuntimeError("Duplicate theme")
            seen.add(data)
            z.writestr(f"Collection-{i//300+1:02}/NightGram-{i+1:04}.attheme",data)
    with zipfile.ZipFile(output) as z:
        assert len(z.namelist())==9000 and z.testzip() is None
if __name__=="__main__": main()
