from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]/"upstream"
res=root/"TMessagesProj/src/main/res"
drawable=res/"drawable"
drawable.mkdir(exist_ok=True)
(drawable/"nightgram_icon.xml").write_text("""<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
<path android:fillColor="#15172B" android:pathData="M0,0H108V108H0Z"/>
<path android:fillColor="#A78BFA" android:pathData="M64,19 A36,36 0,1 0,89 74 A32,32 0,0 1,64 19Z"/>
<path android:fillColor="#FFFFFF" android:pathData="M75,23 L79,33 L89,37 L79,41 L75,51 L71,41 L61,37 L71,33Z"/>
</vector>""")
for p in (root/"TMessagesProj/config").rglob("AndroidManifest*.xml"):
    s=p.read_text()
    s=re.sub(r'android:(icon|roundIcon)="@mipmap/ic_launcher[^"]*"',r'android:\1="@drawable/nightgram_icon"',s)
    p.write_text(s)
for p in res.glob("values*/strings.xml"):
    s=p.read_text()
    s=re.sub(r'(<string name="AppNameBeta">)[^<]*(</string>)',r'\g<1>NightGram Preview\g<2>',s)
    p.write_text(s)
