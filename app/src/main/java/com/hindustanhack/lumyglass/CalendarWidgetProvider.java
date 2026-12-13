package com.hindustanhack.lumyglass;

import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.Context;
import android.widget.RemoteViews;

import java.text.SimpleDateFormat;
import java.util.Calendar;
import java.util.Locale;

public class CalendarWidgetProvider extends AppWidgetProvider {

    @Override
    public void onUpdate(Context context, AppWidgetManager appWidgetManager, int[] appWidgetIds) {
        Calendar cal = Calendar.getInstance();
        Locale locale = Locale.getDefault();

        String day = new SimpleDateFormat("EEEE", locale).format(cal.getTime()).toUpperCase(locale);
        String month = new SimpleDateFormat("MMMM", locale).format(cal.getTime()).toUpperCase(locale);
        String date = new SimpleDateFormat("d", locale).format(cal.getTime());

        for (int id : appWidgetIds) {
            RemoteViews views = new RemoteViews(context.getPackageName(), R.layout.widget_calendar);
            views.setTextViewText(R.id.cal_day, day);
            views.setTextViewText(R.id.cal_month, month);
            views.setTextViewText(R.id.cal_date, date);
            appWidgetManager.updateAppWidget(id, views);
        }
    }
}
