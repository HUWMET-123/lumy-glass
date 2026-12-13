import os, re
import xml.etree.ElementTree as ET

MANIFEST = "app/src/main/AndroidManifest.xml"
ANDROID_NS = "{http://schemas.android.com/apk/res/android}"
ET.register_namespace("android", "http://schemas.android.com/apk/res/android")

# 1. Detect app namespace from build.gradle(.kts) or AndroidManifest.xml
namespace = ""
for gf in ["app/build.gradle.kts", "app/build.gradle"]:
    if os.path.exists(gf):
        txt = open(gf, encoding="utf-8").read()
        m = re.search(r'namespace\s*=?\s*["\']([^"\']+)["\']', txt)
        if m:
            namespace = m.group(1)
            break

tree = ET.parse(MANIFEST)
root = tree.getroot()
if not namespace:
    namespace = root.get("package", "com.lumy.glass")

app_el = root.find("application")
target_activity = None
splash_already = False

for act in app_el.findall("activity"):
    aname = act.get(f"{ANDROID_NS}name", "")
    if aname.endswith("SplashActivity"):
        splash_already = True
        continue

    for ifilter in list(act.findall("intent-filter")):
        has_main = any(a.get(f"{ANDROID_NS}name") == "android.intent.action.MAIN" for a in ifilter.findall("action"))
        has_launcher = any(c.get(f"{ANDROID_NS}name") == "android.intent.category.LAUNCHER" for c in ifilter.findall("category"))
        if has_main and has_launcher:
            target_activity = aname
            for a in list(ifilter.findall("action")):
                if a.get(f"{ANDROID_NS}name") == "android.intent.action.MAIN":
                    ifilter.remove(a)
            for c in list(ifilter.findall("category")):
                if c.get(f"{ANDROID_NS}name") == "android.intent.category.LAUNCHER":
                    ifilter.remove(c)
            if len(list(ifilter)) == 0:
                act.remove(ifilter)
            act.set(f"{ANDROID_NS}exported", "true")

if not target_activity:
    target_activity = ".MainActivity"

if target_activity.startswith("."):
    full_target = namespace + target_activity
elif "." not in target_activity:
    full_target = namespace + "." + target_activity
else:
    full_target = target_activity

if not splash_already:
    splash_el = ET.Element("activity", {
        f"{ANDROID_NS}name": ".SplashActivity",
        f"{ANDROID_NS}exported": "true",
        f"{ANDROID_NS}theme": "@android:style/Theme.DeviceDefault.NoActionBar"
    })
    if_el = ET.SubElement(splash_el, "intent-filter")
    ET.SubElement(if_el, "action", {f"{ANDROID_NS}name": "android.intent.action.MAIN"})
    ET.SubElement(if_el, "category", {f"{ANDROID_NS}name": "android.intent.category.LAUNCHER"})
    app_el.insert(0, splash_el)

tree.write(MANIFEST, encoding="utf-8", xml_declaration=True)

# 2. Write SplashActivity.java with Liquid Glass "Yaduvanshi_jii.i" Intro
pkg_dir = os.path.join("app/src/main/java", *namespace.split("."))
os.makedirs(pkg_dir, exist_ok=True)

java_code = f"""package {namespace};

import android.app.Activity;
import android.content.Intent;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.view.Gravity;
import android.view.animation.AlphaAnimation;
import android.widget.LinearLayout;
import android.widget.TextView;

public class SplashActivity extends Activity {{
    @Override
    protected void onCreate(Bundle savedInstanceState) {{
        super.onCreate(savedInstanceState);

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setGravity(Gravity.CENTER);
        root.setPadding(64, 64, 64, 64);

        GradientDrawable bg = new GradientDrawable(
                GradientDrawable.Orientation.TL_BR,
                new int[]{{Color.parseColor("#070B14"), Color.parseColor("#132238"), Color.parseColor("#0A101D")}}
        );
        root.setBackground(bg);

        LinearLayout glassCard = new LinearLayout(this);
        glassCard.setOrientation(LinearLayout.VERTICAL);
        glassCard.setGravity(Gravity.CENTER);
        glassCard.setPadding(72, 84, 72, 84);

        GradientDrawable cardBg = new GradientDrawable(
                GradientDrawable.Orientation.TL_BR,
                new int[]{{Color.parseColor("#38FFFFFF"), Color.parseColor("#18DCEEFF")}}
        );
        cardBg.setCornerRadius(64f);
        cardBg.setStroke(3, Color.parseColor("#B8FFFFFF"));
        glassCard.setBackground(cardBg);

        TextView brand = new TextView(this);
        brand.setText("Yaduvanshi_jii.i");
        brand.setTextColor(Color.WHITE);
        brand.setTextSize(30f);
        brand.setTypeface(Typeface.DEFAULT_BOLD);
        brand.setGravity(Gravity.CENTER);
        brand.setLetterSpacing(0.04f);
        brand.setShadowLayer(14f, 0f, 4f, Color.parseColor("#9960A5FA"));
        glassCard.addView(brand);

        TextView sub = new TextView(this);
        sub.setText("iOS 26 Liquid Glass Edition");
        sub.setTextColor(Color.parseColor("#BAE6FD"));
        sub.setTextSize(13f);
        sub.setGravity(Gravity.CENTER);
        sub.setPadding(0, 18, 0, 0);
        glassCard.addView(sub);

        AlphaAnimation fadeIn = new AlphaAnimation(0.0f, 1.0f);
        fadeIn.setDuration(750);
        glassCard.startAnimation(fadeIn);

        root.addView(glassCard);
        setContentView(root);

        new Handler(Looper.getMainLooper()).postDelayed(() -> {{
            try {{
                Class<?> nextClass = Class.forName("{full_target}");
                startActivity(new Intent(SplashActivity.this, nextClass));
            }} catch (Exception e) {{
                e.printStackTrace();
            }}
            finish();
        }}, 2200);
    }}
}}
"""

with open(os.path.join(pkg_dir, "SplashActivity.java"), "w", encoding="utf-8") as f:
    f.write(java_code)

print("SUCCESS! Splash screen 'Yaduvanshi_jii.i' added -> launches:", full_target)
