# Lumy Glass — iOS 26 Liquid Glass x OPPO Reno 15 Pro

OPPO Reno 10 5G / ColorOS 15 (Android 15, CPH2531, 1080x2412) के लिए native theme companion APK.

## विशेषताएँ
- 130+ Liquid Glass crystal squircle icons (caustic refraction, specular rim, frosted glyphs)
- iconback / iconupon / iconmask — unmapped apps भी crystal frame में wrap
- 1080x2412 liquid silver-blue chrome wallpaper (NumPy domain-warped)
- 3 widgets — Lumy Solar Glass, Calendar Glass, Search Capsule
- Stock ColorOS 15 launcher intact — कोई 3rd-party launcher नहीं
- ADW / Nova / GO / Apex / TeslaUnread icon pack metadata

## Build
GitHub पर push → Actions → "Build Lumy Glass APK" → artifact `lumy-glass-debug-apk`

## Install
1. `app-debug.apk` डाउनलोड करें, install करें
2. ऐप खोलें → Wallpaper लगाएँ
3. Home Screen pinch → Icons → Custom → Lumy Glass
4. Long press → Widgets → Lumy Glass

## Local rebuild
```bash
bash tools/build_local.sh
