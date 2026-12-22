package com.uninsta;

import android.app.Activity;
import android.app.Dialog;
import android.content.DialogInterface;
import android.content.res.TypedArray;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.ColorDrawable;
import android.graphics.drawable.Drawable;
import android.util.TypedValue;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import android.view.WindowManager;
import android.widget.CompoundButton;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.Switch;
import android.widget.TextView;
import android.widget.Toast;

/**
 * Full-screen, settings-styled page for the four Scroll Control switches.
 * It is opened from the Scroll Control navigation row in Settings and activity.
 */
public final class ScrollControlPage {
    private static final int THEME_INSTAGRAM = 0x7f140452; // Theme.Instagram
    private static final int ATTR_PRIMARY_BACKGROUND = 0x7f040829; // igds_color_primary_background
    private static final int ATTR_PRIMARY_TEXT = 0x7f040835; // igds_color_primary_text
    private static final int ATTR_SECONDARY_TEXT = 0x7f04086c; // igds_color_secondary_text
    private static final int ATTR_SEPARATOR = 0x7f040870; // igds_color_separator
    private static final int ICON_BACK = 0x7f080de6; // instagram_arrow_left_outline_24

    private static final String[] KEYS = {
            ScrollControl.KEY_TAB,
            ScrollControl.KEY_BLOCK,
            ScrollControl.KEY_SINGLE,
            ScrollControl.KEY_FEED
    };

    private static final String[] TITLES = {
            "Remove Reels tab",
            "Block Reels browsing",
            "Play only the linked Reel",
            "Hide Reels in feed"
    };

    private static final String[] DESCRIPTIONS = {
            "Hide the Reels tab from the bottom navigation. Restart Instagram to apply.",
            "Reels screens stay closed except when opened from a direct link.",
            "No swiping, auto-next, or pull-to-refresh when a Reel is opened from a link.",
            "Remove Reel posts and suggested Reels from your feed."
    };

    private static Dialog sDialog;

    private ScrollControlPage() {
    }

    public static void show(Activity activity) {
        if (activity == null || activity.isFinishing() || activity.isDestroyed()) {
            return;
        }
        if (sDialog != null && sDialog.isShowing()) {
            return;
        }

        int background = themeColor(activity, ATTR_PRIMARY_BACKGROUND, Color.BLACK);
        int primaryText = themeColor(activity, ATTR_PRIMARY_TEXT, Color.WHITE);
        int secondaryText = themeColor(activity, ATTR_SECONDARY_TEXT, 0xffa8a8a8);
        int separator = themeColor(activity, ATTR_SEPARATOR, 0xff262626);

        Dialog dialog = new Dialog(activity, THEME_INSTAGRAM);
        dialog.requestWindowFeature(Window.FEATURE_NO_TITLE);
        dialog.setCancelable(true);
        dialog.setCanceledOnTouchOutside(false);

        LinearLayout root = new LinearLayout(activity);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setBackgroundColor(background);
        root.setLayoutParams(new ViewGroup.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));

        root.addView(buildTopBar(activity, primaryText, background));
        root.addView(buildDivider(activity, separator, 0));

        ScrollView scroll = new ScrollView(activity);
        scroll.setFillViewport(true);
        scroll.setLayoutParams(new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f));

        LinearLayout content = new LinearLayout(activity);
        content.setOrientation(LinearLayout.VERTICAL);
        content.setBackgroundColor(background);

        TextView sectionLabel = new TextView(activity);
        sectionLabel.setText("REELS");
        sectionLabel.setTextSize(TypedValue.COMPLEX_UNIT_SP, 12);
        sectionLabel.setLetterSpacing(0.08f);
        sectionLabel.setAllCaps(true);
        sectionLabel.setTextColor(secondaryText);
        sectionLabel.setPadding(dp(activity, 16), dp(activity, 18), dp(activity, 16), dp(activity, 6));
        content.addView(sectionLabel);

        for (int i = 0; i < KEYS.length; i++) {
            content.addView(buildRow(activity, KEYS[i], TITLES[i], DESCRIPTIONS[i],
                    primaryText, secondaryText, background));

            if (i != KEYS.length - 1) {
                content.addView(buildDivider(activity, separator, 16));
            }
        }

        TextView footer = new TextView(activity);
        footer.setText("Changes are saved automatically.");
        footer.setTextSize(TypedValue.COMPLEX_UNIT_SP, 13);
        footer.setTextColor(secondaryText);
        footer.setPadding(dp(activity, 16), dp(activity, 22), dp(activity, 16), dp(activity, 20));
        content.addView(footer);

        scroll.addView(content, new ScrollView.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));

        root.addView(scroll);

        dialog.setContentView(root);

        Window window = dialog.getWindow();
        if (window != null) {
            window.setBackgroundDrawable(new ColorDrawable(background));
            window.setLayout(WindowManager.LayoutParams.MATCH_PARENT, WindowManager.LayoutParams.MATCH_PARENT);
            window.clearFlags(WindowManager.LayoutParams.FLAG_DIM_BEHIND);
            window.setDimAmount(0f);
            window.setWindowAnimations(android.R.style.Animation_Activity);
        }

        dialog.setOnDismissListener(new DialogInterface.OnDismissListener() {
            @Override
            public void onDismiss(DialogInterface d) {
                sDialog = null;
            }
        });

        sDialog = dialog;
        try {
            dialog.show();
        } catch (RuntimeException e) {
            sDialog = null;
            throw e;
        }
    }

    private static View buildTopBar(Activity activity, int primaryText, int background) {
        LinearLayout bar = new LinearLayout(activity);
        bar.setOrientation(LinearLayout.HORIZONTAL);
        bar.setGravity(Gravity.CENTER_VERTICAL);
        bar.setBackgroundColor(background);
        bar.setLayoutParams(new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, dp(activity, 56)));
        bar.setPadding(dp(activity, 4), 0, dp(activity, 16), 0);

        ImageView back = new ImageView(activity);
        back.setImageResource(ICON_BACK);
        back.setColorFilter(primaryText);
        back.setScaleType(ImageView.ScaleType.CENTER_INSIDE);
        back.setPadding(dp(activity, 12), dp(activity, 12), dp(activity, 12), dp(activity, 12));
        back.setContentDescription("Back");
        Drawable backBackground = selectableBackground(activity, true);
        if (backBackground != null) {
            back.setBackground(backBackground);
        }
        back.setLayoutParams(new LinearLayout.LayoutParams(dp(activity, 48), dp(activity, 48)));
        back.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                if (sDialog != null) {
                    sDialog.dismiss();
                }
            }
        });
        bar.addView(back);

        TextView title = new TextView(activity);
        title.setText("Scroll Control");
        title.setTextSize(TypedValue.COMPLEX_UNIT_SP, 20);
        title.setTextColor(primaryText);
        title.setTypeface(title.getTypeface(), Typeface.BOLD);
        title.setSingleLine(true);
        title.setEllipsize(android.text.TextUtils.TruncateAt.END);
        LinearLayout.LayoutParams titleParams = new LinearLayout.LayoutParams(
                0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f);
        titleParams.leftMargin = dp(activity, 2);
        title.setLayoutParams(titleParams);
        bar.addView(title);

        return bar;
    }

    private static View buildDivider(Activity activity, int color, int startMarginDp) {
        View divider = new View(activity);
        divider.setBackgroundColor(color);
        LinearLayout.LayoutParams params = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, Math.max(1, dp(activity, 1)));
        params.leftMargin = dp(activity, startMarginDp);
        divider.setLayoutParams(params);
        return divider;
    }

    private static View buildRow(Activity activity, final String key, String titleText,
                                 String descriptionText, int primaryText, int secondaryText,
                                 int background) {
        LinearLayout row = new LinearLayout(activity);
        row.setOrientation(LinearLayout.HORIZONTAL);
        row.setGravity(Gravity.CENTER_VERTICAL);
        row.setMinimumHeight(dp(activity, 64));
        row.setPadding(dp(activity, 16), dp(activity, 12), dp(activity, 16), dp(activity, 12));
        row.setLayoutParams(new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        Drawable rowBackground = selectableBackground(activity, false);
        if (rowBackground != null) {
            row.setBackground(rowBackground);
        }

        LinearLayout texts = new LinearLayout(activity);
        texts.setOrientation(LinearLayout.VERTICAL);
        LinearLayout.LayoutParams textParams = new LinearLayout.LayoutParams(
                0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f);
        texts.setLayoutParams(textParams);

        TextView title = new TextView(activity);
        title.setText(titleText);
        title.setTextSize(TypedValue.COMPLEX_UNIT_SP, 16);
        title.setTextColor(primaryText);
        texts.addView(title);

        TextView description = new TextView(activity);
        description.setText(descriptionText);
        description.setTextSize(TypedValue.COMPLEX_UNIT_SP, 13);
        description.setTextColor(secondaryText);
        description.setLineSpacing(dp(activity, 2), 1f);
        LinearLayout.LayoutParams descriptionParams = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        descriptionParams.topMargin = dp(activity, 3);
        description.setLayoutParams(descriptionParams);
        texts.addView(description);

        row.addView(texts);

        final Switch toggle = new Switch(activity);
        toggle.setShowText(false);
        toggle.setText("");
        toggle.setChecked(ScrollControl.isOn(key));
        LinearLayout.LayoutParams switchParams = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        switchParams.leftMargin = dp(activity, 16);
        toggle.setLayoutParams(switchParams);
        toggle.setOnCheckedChangeListener(new CompoundButton.OnCheckedChangeListener() {
            @Override
            public void onCheckedChanged(CompoundButton buttonView, boolean isChecked) {
                ScrollControl.set(key, isChecked);
                if (ScrollControl.KEY_TAB.equals(key)) {
                    Toast.makeText(buttonView.getContext(),
                            "Restart Instagram to apply the tab change",
                            Toast.LENGTH_SHORT).show();
                }
            }
        });
        row.addView(toggle);

        row.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                toggle.toggle();
            }
        });

        row.setContentDescription(titleText);
        return row;
    }

    private static Drawable selectableBackground(Activity activity, boolean borderless) {
        int attr = borderless
                ? android.R.attr.selectableItemBackgroundBorderless
                : android.R.attr.selectableItemBackground;
        TypedArray array = activity.obtainStyledAttributes(new int[]{attr});
        try {
            return array.getDrawable(0);
        } finally {
            array.recycle();
        }
    }

    private static int themeColor(Activity activity, int attribute, int fallback) {
        TypedValue value = new TypedValue();
        if (!activity.getTheme().resolveAttribute(attribute, value, true)) {
            return fallback;
        }
        if (value.type >= TypedValue.TYPE_FIRST_COLOR_INT
                && value.type <= TypedValue.TYPE_LAST_COLOR_INT) {
            return value.data;
        }
        if (value.resourceId != 0) {
            try {
                return activity.getColor(value.resourceId);
            } catch (RuntimeException ignored) {
                // Fall through to the explicit fallback colour.
            }
        }
        return fallback;
    }

    private static int dp(Activity activity, int value) {
        return Math.round(value * activity.getResources().getDisplayMetrics().density);
    }
}
