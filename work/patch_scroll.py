import os, re

BASE = '/root/uninsta/smali461/'

def read(p):
    return open(p, encoding='utf-8').read()

def write(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)

def replace_once(path, old, new, label):
    s = read(path)
    if label in s:
        print('already', label)
        return
    assert old in s, 'pattern not found: ' + label + ' in ' + path
    s = s.replace(old, new, 1)
    write(path, s)
    print('patched', label)

def replace_method(path, method_decl, new_body, label):
    s = read(path)
    if label in s:
        print('already', label)
        return
    m = re.search(r'^' + re.escape(method_decl) + r'\n.*?^\.end method\n', s, re.M | re.S)
    assert m, 'method not found: ' + method_decl + ' in ' + path
    s = s[:m.start()] + new_body + s[m.end():]
    write(path, s)
    print('patched method', label)

# ---------------------------------------------------------------------------
# 1) New helper class: com.uninsta.ScrollControl
# ---------------------------------------------------------------------------
scroll = '''.class public final Lcom/uninsta/ScrollControl;
.super Ljava/lang/Object;
.implements Landroid/view/View$OnClickListener;
.implements Landroid/content/DialogInterface$OnMultiChoiceClickListener;

# static fields
.field public static final KEYS:[Ljava/lang/String;

.field public static final LABELS:[Ljava/lang/String;

.field private static sCtx:Landroid/content/Context;


# direct methods
.method static constructor <clinit>()V
    .registers 3

    const/4 v0, 0x6

    new-array v0, v0, [Ljava/lang/String;

    const/4 v1, 0x0

    const-string v2, "tab"

    aput-object v2, v0, v1

    const/4 v1, 0x1

    const-string v2, "block"

    aput-object v2, v0, v1

    const/4 v1, 0x2

    const-string v2, "single"

    aput-object v2, v0, v1

    const/4 v1, 0x3

    const-string v2, "refresh"

    aput-object v2, v0, v1

    const/4 v1, 0x4

    const-string v2, "netego"

    aput-object v2, v0, v1

    const/4 v1, 0x5

    const-string v2, "feed"

    aput-object v2, v0, v1

    sput-object v0, Lcom/uninsta/ScrollControl;->KEYS:[Ljava/lang/String;

    const/4 v0, 0x6

    new-array v0, v0, [Ljava/lang/String;

    const/4 v1, 0x0

    const-string v2, "Remove Reels tab"

    aput-object v2, v0, v1

    const/4 v1, 0x1

    const-string v2, "Block Reels screen (direct links only)"

    aput-object v2, v0, v1

    const/4 v1, 0x2

    const-string v2, "Play one Reel only (no swipe or auto-next)"

    aput-object v2, v0, v1

    const/4 v1, 0x3

    const-string v2, "Block Reel pull-to-refresh"

    aput-object v2, v0, v1

    const/4 v1, 0x4

    const-string v2, "Hide suggested Reels in feed"

    aput-object v2, v0, v1

    const/4 v1, 0x5

    const-string v2, "Hide Reels in feed (keep posts and videos)"

    aput-object v2, v0, v1

    sput-object v0, Lcom/uninsta/ScrollControl;->LABELS:[Ljava/lang/String;

    return-void
.end method

.method public constructor <init>()V
    .registers 1

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method public static attachButton(Landroid/app/Activity;)V
    .registers 9

    if-eqz p0, :cond_ret

    invoke-virtual {p0}, Landroid/app/Activity;->getWindow()Landroid/view/Window;

    move-result-object v0

    if-eqz v0, :cond_ret

    invoke-virtual {v0}, Landroid/view/Window;->getDecorView()Landroid/view/View;

    move-result-object v0

    const-string v1, "uninsta_scroll_btn"

    invoke-virtual {v0, v1}, Landroid/view/View;->findViewWithTag(Ljava/lang/Object;)Landroid/view/View;

    move-result-object v2

    if-eqz v2, :cond_add

    return-void

    :cond_add
    new-instance v2, Landroid/widget/Button;

    invoke-direct {v2, p0}, Landroid/widget/Button;-><init>(Landroid/content/Context;)V

    const-string v3, "Scroll Control"

    invoke-virtual {v2, v3}, Landroid/widget/TextView;->setText(Ljava/lang/CharSequence;)V

    invoke-virtual {v2, v1}, Landroid/view/View;->setTag(Ljava/lang/Object;)V

    new-instance v3, Lcom/uninsta/ScrollControl;

    invoke-direct {v3}, Lcom/uninsta/ScrollControl;-><init>()V

    invoke-virtual {v2, v3}, Landroid/view/View;->setOnClickListener(Landroid/view/View$OnClickListener;)V

    new-instance v3, Landroid/widget/FrameLayout$LayoutParams;

    const/4 v4, -0x2

    invoke-direct {v3, v4, v4}, Landroid/widget/FrameLayout$LayoutParams;-><init>(II)V

    const/16 v5, 0x51

    iput v5, v3, Landroid/widget/FrameLayout$LayoutParams;->gravity:I

    const/16 v5, 0x60

    const/4 v6, 0x0

    invoke-virtual {v3, v6, v6, v6, v5}, Landroid/view/ViewGroup$MarginLayoutParams;->setMargins(IIII)V

    invoke-virtual {p0, v2, v3}, Landroid/app/Activity;->addContentView(Landroid/view/View;Landroid/view/ViewGroup$LayoutParams;)V

    :cond_ret
    return-void
.end method

.method public static init(Landroid/content/Context;)V
    .registers 1

    invoke-virtual {p0}, Landroid/content/Context;->getApplicationContext()Landroid/content/Context;

    move-result-object p0

    sput-object p0, Lcom/uninsta/ScrollControl;->sCtx:Landroid/content/Context;

    return-void
.end method

.method public static isOn(Ljava/lang/String;)Z
    .registers 4

    const/4 v0, 0x1

    sget-object v1, Lcom/uninsta/ScrollControl;->sCtx:Landroid/content/Context;

    if-nez v1, :cond_have

    return v0

    :cond_have
    const-string v2, "uninsta_scroll"

    const/4 v3, 0x0

    invoke-virtual {v1, v2, v3}, Landroid/content/Context;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;

    move-result-object v1

    invoke-interface {v1, p0, v0}, Landroid/content/SharedPreferences;->getBoolean(Ljava/lang/String;Z)Z

    move-result v0

    return v0
.end method

.method public static set(Ljava/lang/String;Z)V
    .registers 5

    sget-object v0, Lcom/uninsta/ScrollControl;->sCtx:Landroid/content/Context;

    if-nez v0, :cond_have

    return-void

    :cond_have
    const-string v1, "uninsta_scroll"

    const/4 v2, 0x0

    invoke-virtual {v0, v1, v2}, Landroid/content/Context;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;

    move-result-object v0

    invoke-interface {v0}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    invoke-interface {v0, p0, p1}, Landroid/content/SharedPreferences$Editor;->putBoolean(Ljava/lang/String;Z)Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    invoke-interface {v0}, Landroid/content/SharedPreferences$Editor;->commit()Z

    return-void
.end method

.method public static showDialog(Landroid/content/Context;)V
    .registers 9

    sget-object v0, Lcom/uninsta/ScrollControl;->KEYS:[Ljava/lang/String;

    array-length v1, v0

    new-array v2, v1, [Z

    const/4 v3, 0x0

    :goto_loop
    if-ge v3, v1, :cond_done

    aget-object v4, v0, v3

    invoke-static {v4}, Lcom/uninsta/ScrollControl;->isOn(Ljava/lang/String;)Z

    move-result v5

    aput-boolean v5, v2, v3

    add-int/lit8 v3, v3, 1

    goto :goto_loop

    :cond_done
    new-instance v3, Landroid/app/AlertDialog$Builder;

    invoke-direct {v3, p0}, Landroid/app/AlertDialog$Builder;-><init>(Landroid/content/Context;)V

    const-string v4, "Scroll Control"

    invoke-virtual {v3, v4}, Landroid/app/AlertDialog$Builder;->setTitle(Ljava/lang/CharSequence;)Landroid/app/AlertDialog$Builder;

    move-result-object v3

    sget-object v6, Lcom/uninsta/ScrollControl;->LABELS:[Ljava/lang/String;

    new-instance v5, Lcom/uninsta/ScrollControl;

    invoke-direct {v5}, Lcom/uninsta/ScrollControl;-><init>()V

    invoke-virtual {v3, v6, v2, v5}, Landroid/app/AlertDialog$Builder;->setMultiChoiceItems([Ljava/lang/CharSequence;[ZLandroid/content/DialogInterface$OnMultiChoiceClickListener;)Landroid/app/AlertDialog$Builder;

    move-result-object v3

    const-string v4, "Save"

    new-instance v5, Lcom/uninsta/ScrollControl$SaveListener;

    invoke-direct {v5, v2}, Lcom/uninsta/ScrollControl$SaveListener;-><init>([Z)V

    invoke-virtual {v3, v4, v5}, Landroid/app/AlertDialog$Builder;->setPositiveButton(Ljava/lang/CharSequence;Landroid/content/DialogInterface$OnClickListener;)Landroid/app/AlertDialog$Builder;

    move-result-object v3

    const-string v4, "Cancel"

    const/4 v5, 0x0

    invoke-virtual {v3, v4, v5}, Landroid/app/AlertDialog$Builder;->setNegativeButton(Ljava/lang/CharSequence;Landroid/content/DialogInterface$OnClickListener;)Landroid/app/AlertDialog$Builder;

    move-result-object v3

    invoke-virtual {v3}, Landroid/app/AlertDialog$Builder;->show()Landroid/app/AlertDialog;

    return-void
.end method

# virtual methods
.method public onClick(Landroid/content/DialogInterface;IZ)V
    .registers 4

    return-void
.end method

.method public onClick(Landroid/view/View;)V
    .registers 2

    invoke-virtual {p1}, Landroid/view/View;->getContext()Landroid/content/Context;

    move-result-object p1

    invoke-static {p1}, Lcom/uninsta/ScrollControl;->showDialog(Landroid/content/Context;)V

    return-void
.end method
'''

save_listener = '''.class public final Lcom/uninsta/ScrollControl$SaveListener;
.super Ljava/lang/Object;
.implements Landroid/content/DialogInterface$OnClickListener;

# instance fields
.field private final A00:[Z


# direct methods
.method public constructor <init>([Z)V
    .registers 2

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, Lcom/uninsta/ScrollControl$SaveListener;->A00:[Z

    return-void
.end method


# virtual methods
.method public onClick(Landroid/content/DialogInterface;I)V
    .registers 9

    sget-object v0, Lcom/uninsta/ScrollControl;->KEYS:[Ljava/lang/String;

    iget-object v1, p0, Lcom/uninsta/ScrollControl$SaveListener;->A00:[Z

    const/4 v2, 0x0

    :goto_loop
    array-length v3, v0

    if-ge v2, v3, :cond_done

    aget-object v3, v0, v2

    aget-boolean v4, v1, v2

    invoke-static {v3, v4}, Lcom/uninsta/ScrollControl;->set(Ljava/lang/String;Z)V

    add-int/lit8 v2, v2, 0x1

    goto :goto_loop

    :cond_done
    return-void
.end method
'''

write(BASE + 'classes3/com/uninsta/ScrollControl.smali', scroll)
write(BASE + 'classes3/com/uninsta/ScrollControl$SaveListener.smali', save_listener)
print('wrote ScrollControl classes')

# ---------------------------------------------------------------------------
# 2) LX/00gI.A0P: block Reels screen toggle
# ---------------------------------------------------------------------------
p = BASE + 'classes3/X/00gI.smali'
old = '''.method public static final A0P(Lcom/instagram/clips/intf/ClipsViewerConfig;)Z
    .registers 3

    iget-object v0, p0, Lcom/instagram/clips/intf/ClipsViewerConfig;->A00:Lcom/instagram/clips/intf/ClipsViewerSource;'''
new = '''.method public static final A0P(Lcom/instagram/clips/intf/ClipsViewerConfig;)Z
    .registers 4

    const-string v0, "block"

    invoke-static {v0}, Lcom/uninsta/ScrollControl;->isOn(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_block_on

    const/4 v0, 0x1

    return v0

    :cond_block_on
    iget-object v0, p0, Lcom/instagram/clips/intf/ClipsViewerConfig;->A00:Lcom/instagram/clips/intf/ClipsViewerSource;'''
replace_once(p, old, new, 'cond_block_on')

# ---------------------------------------------------------------------------
# 3) LX/083m.getItemCount: single Reel toggle
# ---------------------------------------------------------------------------
p = BASE + 'classes5/X/083m.smali'
old = '''    move-result v1

    const/4 v0, 0x1

    if-le v1, v0, :cond_clamp_ok

    move v1, v0

    :cond_clamp_ok'''
new = '''    move-result v1

    const-string v0, "single"

    invoke-static {v0}, Lcom/uninsta/ScrollControl;->isOn(Ljava/lang/String;)Z

    move-result v0

    if-eqz v0, :cond_clamp_ok

    const/4 v0, 0x1

    if-le v1, v0, :cond_clamp_ok

    move v1, v0

    :cond_clamp_ok'''
replace_once(p, old, new, 'single_clamp_toggle')

# ---------------------------------------------------------------------------
# 4) LX/0Cmx.A01: original when single toggle is off
# ---------------------------------------------------------------------------
p = BASE + 'classes5/X/0Cmx.smali'
new_a01 = '''.method public static final A01(LX/0Cmx;)V
    .registers 5

    const-string v1, "single"

    invoke-static {v1}, Lcom/uninsta/ScrollControl;->isOn(Ljava/lang/String;)Z

    move-result v1

    if-eqz v1, :cond_single_off

    iget-object v2, p0, LX/0Cmx;->A0H:Landroidx/viewpager2/widget/ViewPager2;

    if-eqz v2, :cond_end_A01_disabled

    const/4 v1, 0x0

    invoke-virtual {v2, v1}, Landroidx/viewpager2/widget/ViewPager2;->setUserInputEnabled(Z)V

    :cond_end_A01_disabled
    return-void

    :cond_single_off
    const v3, 0x76d40

    invoke-static {v3}, Lcom/facebook/redex/dynamicanalysis/DynamicAnalysis;->onMethodBeginBasicGated(I)V

    iget-object v2, p0, LX/0Cmx;->A0H:Landroidx/viewpager2/widget/ViewPager2;

    if-eqz v2, :cond_28

    const/4 v1, 0x1

    iget-boolean v0, p0, LX/0Cmx;->A0a:Z

    if-eqz v0, :cond_24

    const/4 v1, 0x3

    invoke-virtual {p0}, LX/0Cmx;->EfD()Z

    move-result v0

    if-nez v0, :cond_24

    const/16 v0, 0x23

    const/4 v1, 0x1

    :goto_19
    or-int/lit8 v0, v0, 0x8

    invoke-virtual {v2, v1}, Landroidx/viewpager2/widget/ViewPager2;->setUserInputEnabled(Z)V

    :goto_1e
    or-int/lit8 v0, v0, 0x10

    invoke-static {v3, v0}, Lcom/facebook/redex/dynamicanalysis/DynamicAnalysis;->onMethodExit(IS)Z

    return-void

    :cond_24
    or-int/lit8 v0, v1, 0x4

    const/4 v1, 0x0

    goto :goto_19

    :cond_28
    const/16 v0, 0x40

    goto :goto_1e
.end method
'''
replace_method(p, '.method public static final A01(LX/0Cmx;)V', new_a01, 'cond_single_off')

# LX/0Cmx.A06: restore programmatic pager move when single toggle is off
old = '''    or-int/lit16 v0, v2, 0x400

    :goto_5f'''
new = '''    or-int/lit16 v0, v2, 0x400

    const-string v4, "single"

    invoke-static {v4}, Lcom/uninsta/ScrollControl;->isOn(Ljava/lang/String;)Z

    move-result v4

    if-eqz v4, :uninsta_after_move

    invoke-virtual {v1, p1, p2}, Landroidx/viewpager2/widget/ViewPager2;->A07(IZ)V

    :uninsta_after_move
    :goto_5f'''
replace_once(p, old, new, 'uninsta_after_move')

# ---------------------------------------------------------------------------
# 5) LX/01jJ: Reels tab toggle
# ---------------------------------------------------------------------------
p = BASE + 'classes2/X/01jJ.smali'
new_a01_tabs = '''.method public static final A01()Ljava/util/List;
    .registers 8
    .annotation build Ldalvik/annotation/optimization/NeverInline;
    .end annotation

    const v0, 0x22843

    invoke-static {v0}, Lcom/facebook/redex/dynamicanalysis/DynamicAnalysis;->onMethodBeginBasicGated(I)V

    const-string v0, "tab"

    invoke-static {v0}, Lcom/uninsta/ScrollControl;->isOn(Ljava/lang/String;)Z

    move-result v7

    if-eqz v7, :cond_tab_off

    sget-object v0, LX/03qf;->A0C:LX/03qf;

    sget-object v1, LX/03qf;->A0G:LX/03qf;

    sget-object v2, LX/03qf;->A0A:LX/03qf;

    sget-object v3, LX/03qf;->A0E:LX/03qf;

    sget-object v4, LX/03qf;->A09:LX/03qf;

    sget-object v5, LX/03qf;->A0F:LX/03qf;

    filled-new-array/range {v0 .. v5}, [LX/03qf;

    move-result-object v0

    goto :cond_tab_list

    :cond_tab_off
    sget-object v0, LX/03qf;->A0C:LX/03qf;

    sget-object v1, LX/03qf;->A0G:LX/03qf;

    sget-object v2, LX/03qf;->A08:LX/03qf;

    sget-object v3, LX/03qf;->A0A:LX/03qf;

    sget-object v4, LX/03qf;->A0E:LX/03qf;

    sget-object v5, LX/03qf;->A09:LX/03qf;

    sget-object v6, LX/03qf;->A0F:LX/03qf;

    filled-new-array/range {v0 .. v6}, [LX/03qf;

    move-result-object v0

    :cond_tab_list
    invoke-static {v0}, Ljava/util/Arrays;->asList([Ljava/lang/Object;)Ljava/util/List;

    move-result-object v0

    return-object v0
.end method
'''
replace_method(p, '.method public static final A01()Ljava/util/List;', new_a01_tabs, 'cond_tab_off')

old = '''.method public final A05(Lcom/instagram/common/session/UserSession;Z)Ljava/util/List;
    .registers 9'''
new = '''.method public final A05(Lcom/instagram/common/session/UserSession;Z)Ljava/util/List;
    .registers 10'''
replace_once(p, old, new, 'tab_a05_regs')

old = '''    sget-object v0, LX/03qf;->A08:LX/03qf;

    if-eq v1, v0, :cond_38

    if-eqz v1, :cond_38'''
new = '''    sget-object v0, LX/03qf;->A08:LX/03qf;

    if-eq v1, v0, :cond_uninsta_null_check

    const-string v6, "tab"

    invoke-static {v6}, Lcom/uninsta/ScrollControl;->isOn(Ljava/lang/String;)Z

    move-result v6

    if-nez v6, :cond_uninsta_null_check

    goto :cond_38

    :cond_uninsta_null_check
    if-eqz v1, :cond_38'''
replace_once(p, old, new, 'uninsta_null_check')

# ---------------------------------------------------------------------------
# 6) LX/036T.A01: Reels refresh toggle
# ---------------------------------------------------------------------------
p = BASE + 'classes8/X/036T.smali'
old = '''.method public final A01(ZZ)V
    .registers 9
    return-void

    # uninsta_no_refresh
'''
new = '''.method public final A01(ZZ)V
    .registers 9

    const-string v0, "refresh"

    invoke-static {v0}, Lcom/uninsta/ScrollControl;->isOn(Ljava/lang/String;)Z

    move-result v0

    if-eqz v0, :uninsta_refresh_continue

    return-void

    :uninsta_refresh_continue
    # uninsta_no_refresh
'''
replace_once(p, old, new, 'uninsta_refresh_continue')

# ---------------------------------------------------------------------------
# 7) LX/07iP.buildRowViewTypes: ClipsNetego toggle
# ---------------------------------------------------------------------------
p = BASE + 'classes2/X/07iP.smali'
old = '''.method public final bridge synthetic buildRowViewTypes(LX/09VO;Ljava/lang/Object;Ljava/lang/Object;)V
    .registers 14
    return-void

    # uninsta_no_clips_netego
'''
new = '''.method public final bridge synthetic buildRowViewTypes(LX/09VO;Ljava/lang/Object;Ljava/lang/Object;)V
    .registers 14

    const-string v0, "netego"

    invoke-static {v0}, Lcom/uninsta/ScrollControl;->isOn(Ljava/lang/String;)Z

    move-result v0

    if-eqz v0, :uninsta_netego_continue

    return-void

    :uninsta_netego_continue
    # uninsta_no_clips_netego
'''
replace_once(p, old, new, 'uninsta_netego_continue')

# ---------------------------------------------------------------------------
# 8) LX/06ms.A0P: feed filter by product_type clips + toggle
# ---------------------------------------------------------------------------
p = BASE + 'classes2/X/06ms.smali'
new_filter = '''.method public static final A0P(Ljava/util/List;)Ljava/util/List;
    .registers 6

    const-string v0, "feed"

    invoke-static {v0}, Lcom/uninsta/ScrollControl;->isOn(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_feed_on

    return-object p0

    :cond_feed_on
    new-instance v0, Ljava/util/ArrayList;

    invoke-direct {v0}, Ljava/util/ArrayList;-><init>()V

    invoke-interface {p0}, Ljava/util/List;->iterator()Ljava/util/Iterator;

    move-result-object v1

    :goto_loop
    invoke-interface {v1}, Ljava/util/Iterator;->hasNext()Z

    move-result v2

    if-eqz v2, :cond_done

    invoke-interface {v1}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v2

    instance-of v3, v2, LX/08AY;

    if-nez v3, :cond_is_08ay

    invoke-virtual {v0, v2}, Ljava/util/AbstractCollection;->add(Ljava/lang/Object;)Z

    goto :goto_loop

    :cond_is_08ay
    move-object v3, v2

    check-cast v3, LX/08AY;

    iget-object v4, v3, LX/08AY;->A0v:LX/1ZUA;

    if-eqz v4, :cond_keep

    invoke-virtual {v3}, LX/08AY;->A0A()LX/06zt;

    move-result-object v4

    if-eqz v4, :cond_keep

    iget-object v4, v4, LX/06zt;->A09:LX/07A3;

    if-eqz v4, :cond_keep

    iget-object v4, v4, LX/07A3;->A7e:Ljava/lang/String;

    if-eqz v4, :cond_keep

    const-string v3, "clips"

    invoke-virtual {v4, v3}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v3

    if-eqz v3, :cond_keep

    goto :goto_loop

    :cond_keep
    invoke-virtual {v0, v2}, Ljava/util/AbstractCollection;->add(Ljava/lang/Object;)Z

    goto :goto_loop

    :cond_done
    return-object v0
.end method
'''
replace_method(p, '.method public static final A0P(Ljava/util/List;)Ljava/util/List;', new_filter, 'cond_feed_on')

# ---------------------------------------------------------------------------
# 9) Application init + Settings screen entry button
# ---------------------------------------------------------------------------
p = BASE + 'classes3/com/instagram/app/InstagramAppShell.smali'
old = '''.method public final onCreate()V
    .registers 75
'''
new = '''.method public final onCreate()V
    .registers 75

    invoke-static {p0}, Lcom/uninsta/ScrollControl;->init(Landroid/content/Context;)V
'''
replace_once(p, old, new, 'ScrollControl;->init')

p = BASE + 'classes23/X/0l5u.smali'
old = '''    invoke-static {v0}, LX/05UP;->A02(I)I

    move-result v1

    invoke-super {p0}, LX/08cV;->onResume()V'''
new = '''    invoke-static {v0}, LX/05UP;->A02(I)I

    move-result v1

    invoke-virtual {p0}, Landroidx/fragment/app/Fragment;->getActivity()Landroidx/fragment/app/FragmentActivity;

    move-result-object v0

    invoke-static {v0}, Lcom/uninsta/ScrollControl;->attachButton(Landroid/app/Activity;)V

    invoke-super {p0}, LX/08cV;->onResume()V'''
replace_once(p, old, new, 'ScrollControl;->attachButton')

print('PATCH SCROLL DONE')
