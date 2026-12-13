package com.hindustanhack.lumyglass;

import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.Context;
import android.widget.RemoteViews;

import java.util.Calendar;

public class LumyWidgetProvider extends AppWidgetProvider {

    @Override
    public void onUpdate(Context context, AppWidgetManager appWidgetManager, int[] appWidgetIds) {
        for (int id : appWidgetIds) {
            RemoteViews views = new RemoteViews(context.getPackageName(), R.layout.widget_lumy);

            Calendar cal = Calendar.getInstance();
            int now = cal.get(Calendar.HOUR_OF_DAY) * 60 + cal.get(Calendar.MINUTE);
            int sunrise = 6 * 60 + 32;
            int sunset = 18 * 60 + 30;
            int progress = (int) (((now - sunrise) * 100.0) / (sunset - sunrise));
            if (progress < 0) progress = 0;
            if (progress > 100) progress = 100;

            views.setTextViewText(R.id.lumy_ring, progress + "%");
            views.setProgressBar(R.id.lumy_progress, 100, progress, false);
            views.setTextViewText(R.id.lumy_first, "First Light 05:42");
            views.setTextViewText(R.id.lumy_golden, "Golden Hour 06:10");
            views.setTextViewText(R.id.lumy_sunrise, "Sunrise 06:32");

            appWidgetManager.updateAppWidget(id, views);
        }
    }
}
