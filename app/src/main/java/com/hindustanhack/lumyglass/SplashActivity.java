package com.hindustanhack.lumyglass;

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

public class SplashActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setGravity(Gravity.CENTER);
        root.setPadding(64, 64, 64, 64);

        GradientDrawable bg = new GradientDrawable(
                GradientDrawable.Orientation.TL_BR,
                new int[]{Color.parseColor("#070B14"), Color.parseColor("#132238"), Color.parseColor("#0A101D")}
        );
        root.setBackground(bg);

        LinearLayout glassCard = new LinearLayout(this);
        glassCard.setOrientation(LinearLayout.VERTICAL);
        glassCard.setGravity(Gravity.CENTER);
        glassCard.setPadding(72, 84, 72, 84);

        GradientDrawable cardBg = new GradientDrawable(
                GradientDrawable.Orientation.TL_BR,
                new int[]{Color.parseColor("#38FFFFFF"), Color.parseColor("#18DCEEFF")}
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

        new Handler(Looper.getMainLooper()).postDelayed(() -> {
            try {
                Class<?> nextClass = Class.forName("com.hindustanhack.lumyglass.MainActivity");
                startActivity(new Intent(SplashActivity.this, nextClass));
            } catch (Exception e) {
                e.printStackTrace();
            }
            finish();
        }, 2200);
    }
}
