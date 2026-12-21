package com.uninsta;

import android.app.Activity;
import android.app.Application;
import android.content.Context;
import android.content.SharedPreferences;
import android.content.res.Resources;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;

import java.lang.ref.WeakReference;

/**
 * Shared state for the locally added Scroll Control settings.
 *
 * The four keys are the only switches the UI exposes. Two older keys ("netego"
 * and "refresh") were folded into "feed" and "single" so the UI has no
 * redundant or overlapping options.
 */
public final class ScrollControl {
    public static final String KEY_TAB = "tab";
    public static final String KEY_BLOCK = "block";
    public static final String KEY_SINGLE = "single";
    public static final String KEY_FEED = "feed";

    private static final String PREFS = "uninsta_scroll";

    private static Context sContext;
    private static WeakReference<Activity> sActivity;
    private static boolean sActivityTrackerRegistered;

    private ScrollControl() {
    }

    public static void init(Context context) {
        if (context == null) {
            return;
        }
        Context app = context.getApplicationContext();
        sContext = app != null ? app : context;
        if (!sActivityTrackerRegistered && sContext instanceof Application) {
            ((Application) sContext).registerActivityLifecycleCallbacks(new ActivityTracker());
            sActivityTrackerRegistered = true;
        }
    }

    public static Context getContext() {
        return sContext;
    }

    public static Resources getResources() {
        return sContext != null ? sContext.getResources() : null;
    }

    public static boolean isOn(String key) {
        Context context = sContext;
        if (context == null) {
            return true;
        }
        SharedPreferences prefs = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE);
        return prefs.getBoolean(key, true);
    }

    public static void set(String key, boolean value) {
        Context context = sContext;
        if (context == null) {
            return;
        }
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
                .edit()
                .putBoolean(key, value)
                .apply();
    }

    public static void openPage() {
        final Activity activity = sActivity != null ? sActivity.get() : null;
        if (activity == null || activity.isFinishing() || activity.isDestroyed()) {
            return;
        }
        if (Looper.myLooper() != Looper.getMainLooper()) {
            new Handler(Looper.getMainLooper()).post(new Runnable() {
                @Override
                public void run() {
                    openPage();
                }
            });
            return;
        }
        ScrollControlPage.show(activity);
    }

    private static final class ActivityTracker implements Application.ActivityLifecycleCallbacks {
        @Override
        public void onActivityCreated(Activity activity, Bundle savedInstanceState) {
        }

        @Override
        public void onActivityStarted(Activity activity) {
        }

        @Override
        public void onActivityResumed(Activity activity) {
            sActivity = new WeakReference<Activity>(activity);
        }

        @Override
        public void onActivityPaused(Activity activity) {
        }

        @Override
        public void onActivityStopped(Activity activity) {
        }

        @Override
        public void onActivitySaveInstanceState(Activity activity, Bundle outState) {
        }

        @Override
        public void onActivityDestroyed(Activity activity) {
            Activity current = sActivity != null ? sActivity.get() : null;
            if (current == activity) {
                sActivity = null;
            }
        }
    }
}
