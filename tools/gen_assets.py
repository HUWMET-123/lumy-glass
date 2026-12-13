import math
import os
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "app/src/main/res"
DRAW = RES / "drawable-nodpi"
XML = RES / "xml"
ASSETS = ROOT / "app/src/main/assets"

DRAW.mkdir(parents=True, exist_ok=True)
XML.mkdir(parents=True, exist_ok=True)
ASSETS.mkdir(parents=True, exist_ok=True)

rng = np.random.default_rng(42)

W, H = 1080, 2412

def noise(h, w, scale):
    sh = max(2, h // scale)
    sw = max(2, w // scale)
    a = rng.random((sh, sw)).astype(np.float32)
    im = Image.fromarray((a * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    return np.asarray(im).astype(np.float32) / 255.0

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
x = xx / W
y = yy / H

wx = x + 0.10 * (noise(H, W, 80) * 2.0 - 1.0) + 0.04 * (noise(H, W, 30) * 2.0 - 1.0)
wy = y + 0.10 * (noise(H, W, 90) * 2.0 - 1.0) + 0.04 * (noise(H, W, 35) * 2.0 - 1.0)

ridge = np.abs(np.sin((wx * 7.0 + wy * 3.0 + 0.8 * noise(H, W, 40)) * math.pi))
ridge = ridge ** 1.6

glow = np.exp(-(((wx - 0.5) ** 2 + (wy - 0.5) ** 2) / 0.18))
silver = np.clip(ridge * 0.85 + glow * 0.25, 0.0, 1.0)

r = 175 + 80 * silver
g = 205 + 50 * silver
b = 232 + 23 * silver

fold = (1.0 - ridge) * 0.35
r = np.clip(r * (0.58 + 0.42 * ridge) + 20, 0, 255)
g = np.clip(g * (0.62 + 0.38 * ridge) + 18, 0, 255)
b = np.clip(b * (0.68 + 0.32 * ridge) + 16, 0, 255)

r = np.clip(r - fold * 35, 0, 255)
g = np.clip(g - fold * 20, 0, 255)
b = np.clip(b + fold * 18, 0, 255)

wall = np.dstack([r, g, b]).astype(np.uint8)
wall_img = Image.fromarray(wall, "RGB").filter(ImageFilter.GaussianBlur(0.7))
wall_img.save(DRAW / "wallpaper.png", "PNG")

PACKAGES = sorted(set([
    "com.oplus.dialer", "com.oplus.camera", "com.oplus.gallery", "com.coloros.gallery3d",
    "com.heytap.browser", "com.oplus.browser", "com.android.settings", "com.coloros.calculator",
    "com.coloros.alarmclock", "com.coloros.filemanager", "com.heytap.market",
    "com.coloros.phonemanager", "com.oplus.games", "com.whatsapp", "org.telegram.messenger",
    "com.android.chrome", "com.google.android.gm", "com.google.android.apps.bard",
    "com.google.android.youtube", "com.spotify.music", "com.snapchat.android",
    "com.phonepe.app", "com.termux", "com.twitter.android", "com.facebook.katana",
    "com.dts.freefiremax", "com.instagram.android", "com.google.android.apps.photos",
    "com.google.android.apps.maps", "com.google.android.apps.docs",
    "com.google.android.apps.youtube.music", "com.google.android.apps.messaging",
    "com.google.android.dialer", "com.google.android.contacts", "com.google.android.calendar",
    "com.google.android.keep", "com.google.android.apps.walletnfcrel",
    "com.google.android.apps.translate", "com.google.android.apps.authenticator2",
    "com.google.android.googlequicksearchbox", "com.google.android.apps.nbu.files",
    "com.google.android.apps.tachyon", "com.google.android.videos",
    "com.google.android.apps.youtube.kids", "com.google.android.play.games",
    "com.google.android.apps.subscriptions.red", "com.google.android.apps.recorder",
    "com.google.android.apps.wellbeing", "com.google.android.apps.safety",
    "com.google.android.apps.healthdata", "com.google.android.apps.fitness",
    "com.google.android.apps.podcasts", "com.google.android.apps.books",
    "com.google.android.apps.news", "com.google.android.apps.chromecast.app",
    "com.google.android.apps.turbo", "com.google.android.apps.restore",
    "com.google.android.apps.docs.editors.sheets", "com.google.android.apps.docs.editors.slides",
    "com.google.android.apps.docs.editors.docs", "com.google.android.apps.pdfviewer",
    "com.google.android.apps.wallpaper", "com.google.android.apps.customization",
    "com.google.android.marvin.talkback", "com.google.android.deskclock",
    "com.google.android.calculator", "com.google.android.soundrecorder",
    "com.google.android.apps.mediasuite", "com.google.android.apps.magazines",
    "com.microsoft.office.outlook", "com.microsoft.teams", "com.linkedin.android",
    "com.netflix.mediaclient", "com.amazon.mShop.android.shopping", "com.ubercab",
    "com.olx.southasia", "com.flipkart.android", "com.myntra.android",
    "com.ajio.app", "com.swiggy.android", "com.application.zomato",
    "com.rapido.passenger", "com.ola.cabs", "com.paytm.app",
    "net.one97.paytm", "com.google.android.apps.nbu.paisa.user",
    "com.google.android.apps.walletnfcrel", "com.dreamplug.androidapp",
    "com.grofers.customerapp", "com.bigbasket.mobileapp", "com.dunzo.user",
    "com.urbanclap.customer", "com.cred.android", "com.axis.mobile",
    "com.hdfc.retailbanking", "com.sbi.lotusintouch", "com.icicibank.imobile",
    "com.kotak.mobile", "com.phonepe.app", "com.revolut.revolut",
    "com.paypal.android.p2pmobile", "com.venmo", "com.squareup.cash",
    "com.merpay.android", "com.rakuten.android", "com.linecorp.line",
    "jp.naver.line.android", "com.kakao.talk", "com.tencent.mm",
    "com.tencent.mobileqq", "com.zhiliaoapp.musically", "com.ss.android.ugc.trill",
    "com.bytedance.tiktok", "com.reddit.frontpage", "com.pinterest",
    "com.discord", "com.slack", "com.microsoft.office.word",
    "com.microsoft.office.excel", "com.microsoft.office.powerpoint",
    "com.adobe.reader", "com.evernote", "com.todoist",
    "com.notion.id", "com.trello", "com.atlassian.android.jira.core",
    "com.spotify.music", "com.deezer.android", "com.soundcloud.android",
    "com.shazam.android", "com.audible.application", "com.overdrive.mobile.android.mediaconsole",
    "com.duolingo", "com.memrise.android.memrisecompanion", "com.brainpop.brainpopfeaturedmovie",
    "com.quizlet.quizletandroid", "com.coursera.android", "com.edx.android"
]))

def squircle_mask(size, p=4.4, ss=4):
    s = size * ss
    yy2, xx2 = np.mgrid[0:s, 0:s]
    c = s / 2.0
    nx = (xx2 - c) / c
    ny = (yy2 - c) / c
    m = (np.abs(nx) ** p + np.abs(ny) ** p) <= 1.0
    im = Image.fromarray((m * 255).astype(np.uint8), "L").resize((size, size), Image.LANCZOS)
    return im

FONT = None
for fp in [
    "/system/fonts/Roboto-Bold.ttf",
    "/system/fonts/NotoSans-Bold.ttf",
    "/data/data/com.termux/files/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
]:
    if os.path.exists(fp):
        try:
            FONT = ImageFont.truetype(fp, 100)
            break
        except Exception:
            pass
if FONT is None:
    FONT = ImageFont.load_default()

def glyph_for(pkg):
    last = pkg.split(".")[-1]
    for ch in last:
        if ch.isalpha():
            return ch.upper()
    return "A"

def text_pos(draw, text, font, size):
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    return (size // 2 - tw // 2 - bbox[0], size // 2 - th // 2 - bbox[1])

def make_frame(size=256):
    mask = squircle_mask(size)
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))

    eroded = mask.filter(ImageFilter.MinFilter(11))
    inner_edge = ImageChops.subtract(mask, eroded)
    dark = Image.new("RGBA", (size, size), (16, 26, 40, 0))
    dark.putalpha(inner_edge.point(lambda v: int(v * 0.58)))
    img.alpha_composite(dark)

    rim_edge = ImageChops.subtract(mask, mask.filter(ImageFilter.MinFilter(3)))
    rim = Image.new("RGBA", (size, size), (255, 255, 255, 0))
    rim.putalpha(rim_edge.point(lambda v: int(v * 0.95)))
    img.alpha_composite(rim)

    rim2_edge = ImageChops.subtract(mask.filter(ImageFilter.MaxFilter(3)), mask)
    rim2 = Image.new("RGBA", (size, size), (210, 235, 255, 0))
    rim2.putalpha(rim2_edge.point(lambda v: int(v * 0.35)))
    img.alpha_composite(rim2)

    return img, mask

def make_overlay(size=256):
    mask = squircle_mask(size)
    layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for i in range(5):
        box = (18 + i * 9, 26 + i * 14, size - 18 - i * 7, size - 26 - i * 11)
        d.arc(box, 200, 340, fill=(255, 255, 255, 70), width=3 + i)
        d.arc(box, 20, 160, fill=(180, 220, 255, 50), width=2 + i)
    layer.putalpha(ImageChops.multiply(layer.getchannel("A"), mask))
    return layer

def make_icon(path, glyph):
    size = 256
    img, mask = make_frame(size)
    overlay = make_overlay(size)
    img.alpha_composite(overlay)

    if glyph:
        shadow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        sd = ImageDraw.Draw(shadow)
        pos = text_pos(sd, glyph, FONT, size)
        sd.text(
            (pos[0] + 4, pos[1] + 6),
            glyph,
            font=FONT,
            fill=(0, 0, 0, 120),
            stroke_width=6,
            stroke_fill=(0, 0, 0, 0),
        )
        shadow = shadow.filter(ImageFilter.GaussianBlur(4))
        img.alpha_composite(shadow)

        gl = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        gd = ImageDraw.Draw(gl)
        gd.text(
            pos,
            glyph,
            font=FONT,
            fill=(245, 250, 255, 235),
            stroke_width=6,
            stroke_fill=(10, 18, 30, 130),
        )
        img.alpha_composite(gl)

    img.save(path, "PNG")

frame, mask = make_frame(256)
frame.save(DRAW / "iconback.png", "PNG")
make_overlay(256).save(DRAW / "iconupon.png", "PNG")

mask_rgba = Image.new("RGBA", (256, 256), (255, 255, 255, 0))
mask_rgba.putalpha(mask)
mask_rgba.save(DRAW / "iconmask.png", "PNG")

make_icon(DRAW / "app_icon.png", "L")

for pkg in PACKAGES:
    name = pkg.replace(".", "_").lower()
    make_icon(DRAW / f"{name}.png", glyph_for(pkg))

CANDIDATES = [
    "MainActivity", "SplashActivity", "LauncherActivity", "HomeActivity",
    "ui.MainActivity", "activity.MainActivity", "app.MainActivity",
    "ui.activity.MainActivity", "WelcomeActivity", "StartActivity",
    "DefaultActivity", "EntryActivity"
]

def appfilter_xml():
    lines = ['<?xml version="1.0" encoding="utf-8"?>', '<resources>']
    for pkg in PACKAGES:
        name = pkg.replace(".", "_").lower()
        for act in CANDIDATES:
            lines.append(
                f'    <item component="ComponentInfo{{{pkg}/{pkg}.{act}}}" drawable="{name}" />'
            )
    lines.append('</resources>')
    return "\n".join(lines) + "\n"

def drawable_xml():
    lines = ['<?xml version="1.0" encoding="utf-8"?>', '<resources>']
    for pkg in PACKAGES:
        name = pkg.replace(".", "_").lower()
        lines.append(f'    <item name="{name}" />')
    for n in ["iconback", "iconupon", "iconmask", "app_icon", "wallpaper"]:
        lines.append(f'    <item name="{n}" />')
    lines.append('</resources>')
    return "\n".join(lines) + "\n"

appfilter = appfilter_xml()
drawables = drawable_xml()

(XML / "appfilter.xml").write_text(appfilter, encoding="utf-8")
(XML / "drawable.xml").write_text(drawables, encoding="utf-8")
(ASSETS / "appfilter.xml").write_text(appfilter, encoding="utf-8")
(ASSETS / "drawable.xml").write_text(drawables, encoding="utf-8")

print("Generated", len(PACKAGES), "icons + wallpaper + xml")
