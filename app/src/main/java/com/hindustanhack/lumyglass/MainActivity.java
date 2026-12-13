package com.hindustanhack.lumyglass;

import android.app.Activity;
import android.app.WallpaperManager;
import android.content.Intent;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.Color;
import android.os.Build;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.widget.Button;
import android.widget.GridLayout;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;

public class MainActivity extends Activity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(48, 48, 48, 48);
        root.setBackgroundColor(Color.rgb(8, 14, 24));

        TextView title = new TextView(this);
        title.setText("Lumy Liquid Glass");
        title.setTextColor(Color.WHITE);
        title.setTextSize(30);
        title.setGravity(Gravity.CENTER);
        root.addView(title);

        TextView sub = new TextView(this);
        sub.setText("OPPO Reno 10 5G • ColorOS 15 • iOS 26 Liquid Glass");
        sub.setTextColor(Color.LTGRAY);
        sub.setTextSize(14);
        sub.setGravity(Gravity.CENTER);
        sub.setPadding(0, 8, 0, 24);
        root.addView(sub);

        Button wall = new Button(this);
        wall.setText("4K Liquid Chrome Wallpaper लगाएँ (Home + Lock)");
        wall.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                applyWallpaper();
            }
        });
        root.addView(wall);

        Button home = new Button(this);
        home.setText("Stock Home Screen खोलें");
        home.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                openHome();
            }
        });
        root.addView(home);

        TextView hint = new TextView(this);
        hint.setText("Icon Pack: Home Screen → Pinch → Icons → Custom → Lumy Glass");
        hint.setTextColor(Color.LTGRAY);
        hint.setTextSize(16);
        hint.setPadding(0, 24, 0, 16);
        root.addView(hint);

        GridLayout grid = new GridLayout(this);
        grid.setColumnCount(4);
        grid.setPadding(0, 0, 0, 24);
        root.addView(grid);

        int[] icons = {
                R.drawable.com_whatsapp,
                R.drawable.org_telegram_messenger,
                R.drawable.com_android_chrome,
                R.drawable.com_google_android_gm,
                R.drawable.com_google_android_apps_bard,
                R.drawable.com_google_android_youtube,
                R.drawable.com_spotify_music,
                R.drawable.com_snapchat_android,
                R.drawable.com_phonepe_app,
                R.drawable.com_termux,
                R.drawable.com_twitter_android,
                R.drawable.com_facebook_katana
        };

        for (int id : icons) {
            ImageView iv = new ImageView(this);
            iv.setImageResource(id);
            GridLayout.LayoutParams lp = new GridLayout.LayoutParams();
            lp.width = 170;
            lp.height = 170;
            lp.setMargins(8, 8, 8, 8);
            iv.setLayoutParams(lp);
            grid.addView(iv);
        }

        ScrollView scroll = new ScrollView(this);
        scroll.addView(root);
        setContentView(scroll);
    }

    private void applyWallpaper() {
        try {
            Bitmap bm = BitmapFactory.decodeResource(getResources(), R.drawable.wallpaper);
            WallpaperManager wm = WallpaperManager.getInstance(this);
            wm.setBitmap(bm, null, true, WallpaperManager.FLAG_SYSTEM);
            if (Build.VERSION.SDK_INT >= 24) {
                wm.setBitmap(bm, null, true, WallpaperManager.FLAG_LOCK);
            }
            Toast.makeText(this, "Wallpaper लग गया", Toast.LENGTH_SHORT).show();
        } catch (Exception e) {
            Toast.makeText(this, "Wallpaper error: " + e.getMessage(), Toast.LENGTH_LONG).show();
        }
    }

    private void openHome() {
        Intent i = new Intent(Intent.ACTION_MAIN);
        i.addCategory(Intent.CATEGORY_HOME);
        i.setFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
        startActivity(i);
    }
}
