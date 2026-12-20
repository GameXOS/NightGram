import pathlib, subprocess, re, os
root = pathlib.Path(__file__).resolve().parents[1]
dst = root / "upstream"
pin = "4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7"
api_id = os.environ.get("TELEGRAM_API_ID", "")
api_hash = os.environ.get("TELEGRAM_API_HASH", "")
if not re.fullmatch(r"[1-9][0-9]{0,9}", api_id) or int(api_id) > 2147483647 or not re.fullmatch(r"[0-9a-fA-F]{32}", api_hash):
    raise SystemExit("Missing or invalid Telegram API configuration")
if dst.exists():
    raise SystemExit("upstream already exists; preserve your changes and use a fresh checkout")
subprocess.run(["git","clone","--no-checkout","https://github.com/TelegramMessenger/Telegram-Android.git",str(dst)],check=True)
subprocess.run(["git","checkout","--detach",pin],cwd=dst,check=True)
subprocess.run(["git","submodule","update","--init","--recursive","--depth=1"],cwd=dst,check=True)
def patch(path, old, new):
    p = dst / path
    s = p.read_text()
    if old not in s:
        raise RuntimeError("Expected upstream text missing: "+path)
    p.write_text(s.replace(old,new))
patch("gradle.properties","APP_PACKAGE=org.telegram.messenger","APP_PACKAGE=org.nightx.nightgram")
p = dst / "TMessagesProj/src/main/java/org/telegram/messenger/BuildVars.java"
s = p.read_text()
s = re.sub(r'public static int APP_ID = \d+;', f'public static int APP_ID = {api_id};', s)
s = re.sub(r'public static String APP_HASH = "[^"]*";', f'public static String APP_HASH = "{api_hash}";', s)
for key in ["CHECK_UPDATES","USE_CLOUD_STRINGS","SUPPORTS_PASSKEYS","SUPPORTS_FPNV"]:
    s = s.replace("boolean "+key+" = true;", "boolean "+key+" = false;")
p.write_text(s)
for p in (dst/"TMessagesProj/src/main/res").glob("values*/strings.xml"):
    s=p.read_text()
    s=re.sub(r'(<string name="AppName">)[^<]*(</string>)',r'\g<1>NightGram\g<2>',s)
    p.write_text(s)
print("Source prepared. Configure own API credentials, Firebase, signing and original icons before building. Do not distribute this incomplete checkout.")
