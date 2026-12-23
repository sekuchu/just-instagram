import os
import shutil

BASE = '/root/uninsta/smali461/'
PROJECT = '/mnt/c/Users/User/Desktop/Projects/uninsta/'


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def replace_once(path, old, new, label):
    text = read(path)
    if label in text:
        print('already', label)
        return False
    if old not in text:
        raise AssertionError('pattern not found: ' + label + ' in ' + path)
    write(path, text.replace(old, new, 1))
    print('patched', label)
    return True


def replace_all(path, old, new, label):
    text = read(path)
    if new in text:
        print('already', label)
        return
    if old not in text:
        raise AssertionError('pattern not found: ' + label + ' in ' + path)
    write(path, text.replace(old, new))
    print('patched', label)


# ---------------------------------------------------------------------------
# 1) Install the new Java-built settings classes and the two hand-written
#    helpers.  The old floating-button dialog class is removed.
# ---------------------------------------------------------------------------
dest = BASE + 'classes3/com/uninsta/'
os.makedirs(dest, exist_ok=True)

for directory in (PROJECT + 'work/java_smali/com/uninsta', PROJECT + 'work/newsmali'):
    for name in os.listdir(directory):
        if not name.endswith('.smali'):
            continue
        shutil.copyfile(os.path.join(directory, name), os.path.join(dest, name))

old_dialog = dest + 'ScrollControl$SaveListener.smali'
if os.path.exists(old_dialog):
    os.remove(old_dialog)
    print('removed old ScrollControl$SaveListener')

print('installed new ScrollControl classes')

# ---------------------------------------------------------------------------
# 2) Put the row into the root Settings screen, just before the section
#    titled "How you use Instagram".  The target list is built in
#    ScreenModelExtensionsKt$toUiState$5$1.
# ---------------------------------------------------------------------------
p = BASE + 'classes23/com/instagram/settings2/core/viewmodel/ScreenModelExtensionsKt$toUiState$5$1.smali'
old = '''    :goto_696
    or-int/lit8 v7, v7, 0x20

    invoke-static {v9}, LX/08Ha;->A0N(Ljava/lang/Object;)V

    or-int/lit8 v7, v7, 0x40

    new-instance v0, LX/0m74;
'''
new = '''    :goto_696
    or-int/lit8 v7, v7, 0x20

    invoke-static {v9}, LX/08Ha;->A0N(Ljava/lang/Object;)V

    or-int/lit8 v7, v7, 0x40

    # uninsta_scroll_entry
    iget-object v0, v8, Lcom/instagram/settings2/core/viewmodel/ScreenModelExtensionsKt$toUiState$5$1;->A0B:LX/0caK;

    invoke-static {v0, v9}, Lcom/uninsta/ScrollControlEntry;->inject(LX/0caK;LX/02b8;)LX/02b8;

    move-result-object v9

    new-instance v0, LX/0m74;
'''
replace_once(p, old, new, 'uninsta_scroll_entry')

# The visible settings state can come from a cached/priority UI state that
# bypasses the content-state builder above.  Also inject at the entry of the
# settings composable, before it derives its row lists.
p = BASE + 'classes23/X/16FF.smali'
old = '''.method public static final A01(LX/0a5r;LX/1eza;LX/1eza;LX/1eza;LX/1eza;Lcom/instagram/settings2/core/viewmodel/SettingsScreenViewModel;LX/0m7X;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function2;Lkotlin/jvm/functions/Function3;III)V
    .registers 97

    move-object/from16 v16, p12
'''
new = '''.method public static final A01(LX/0a5r;LX/1eza;LX/1eza;LX/1eza;LX/1eza;Lcom/instagram/settings2/core/viewmodel/SettingsScreenViewModel;LX/0m7X;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function2;Lkotlin/jvm/functions/Function3;III)V
    .registers 97

    # uninsta_ui_inject
    move-object/from16 v0, p6

    invoke-static {v0}, Lcom/uninsta/ScrollControlEntry;->injectState(LX/0m7X;)V

    move-object/from16 v16, p12
'''
if 'injectState' not in read(p):
    replace_once(p, old, new, 'uninsta_ui_inject')
else:
    print('already uninsta_ui_inject')

# ---------------------------------------------------------------------------
# 3) Intercept the navigation-row click.  The row is identified by the private
#    LX/0Jlb key object, so no title/text checks are needed.
# ---------------------------------------------------------------------------
p = BASE + 'classes23/X/1RDD.smali'
old = '''    iget-object v4, p0, LX/1RDD;->A02:LX/1E0J;

    iget-boolean v0, v4, LX/1E0J;->A08:Z
'''
new = '''    iget-object v4, p0, LX/1RDD;->A02:LX/1E0J;

    invoke-static {v4}, Lcom/uninsta/ScrollControlEntry;->isOurRow(LX/1E0J;)Z

    move-result v0

    if-eqz v0, :uninsta_not_our_row

    invoke-static {}, Lcom/uninsta/ScrollControl;->openPage()V

    const/4 v2, 0x1

    goto :goto_18

    :uninsta_not_our_row
    iget-boolean v0, v4, LX/1E0J;->A08:Z
'''
replace_once(p, old, new, 'uninsta_not_our_row')

p = BASE + 'classes23/X/1alD.smali'
old = '''    invoke-static {v6}, Lcom/facebook/redex/dynamicanalysis/DynamicAnalysis;->onMethodBeginBasicGated(I)V

    invoke-static {p1}, LX/08Ha;->A0N(Ljava/lang/Object;)V
'''
new = '''    invoke-static {v6}, Lcom/facebook/redex/dynamicanalysis/DynamicAnalysis;->onMethodBeginBasicGated(I)V

    # uninsta_scroll_entry_click
    iget-object v1, p0, LX/1alD;->A02:LX/1E0J;

    invoke-static {v1}, Lcom/uninsta/ScrollControlEntry;->isOurRow(LX/1E0J;)Z

    move-result v1

    if-eqz v1, :uninsta_al_not_our_row

    invoke-static {}, Lcom/uninsta/ScrollControl;->openPage()V

    const/4 v7, 0x1

    goto :cond_29

    :uninsta_al_not_our_row
    invoke-static {p1}, LX/08Ha;->A0N(Ljava/lang/Object;)V
'''
replace_once(p, old, new, 'uninsta_al_not_our_row')

for cls in ('1QNB', '1QND', '1QMy'):
    p = BASE + f'classes23/X/{cls}.smali'
    old = f'''    iget-object v4, p0, LX/{cls};->A00:LX/0l7H;

    iget-boolean v0, v4, LX/0l7H;->A0A:Z'''
    new = f'''    iget-object v4, p0, LX/{cls};->A00:LX/0l7H;

    invoke-static {{v4}}, Lcom/uninsta/ScrollControlEntry;->isOurRow(LX/0l7H;)Z

    move-result v0

    if-eqz v0, :uninsta_{cls}_not_our_row

    invoke-static {{}}, Lcom/uninsta/ScrollControl;->openPage()V

    const/4 v3, 0x1

    goto :goto_18

    :uninsta_{cls}_not_our_row
    iget-boolean v0, v4, LX/0l7H;->A0A:Z'''
    replace_once(p, old, new, f'uninsta_{cls}_not_our_row')

# ---------------------------------------------------------------------------
# 4) Remove the old floating button hook.
# ---------------------------------------------------------------------------
p = BASE + 'classes23/X/0l5u.smali'
if 'attachButton' in read(p):
    old = '''    invoke-virtual {p0}, Landroidx/fragment/app/Fragment;->getActivity()Landroidx/fragment/app/FragmentActivity;

    move-result-object v0

    invoke-static {v0}, Lcom/uninsta/ScrollControl;->attachButton(Landroid/app/Activity;)V

    invoke-super {p0}, LX/08cV;->onResume()V
'''
    new = '''    invoke-super {p0}, LX/08cV;->onResume()V
'''
    replace_once(p, old, new, 'uninsta_removed_floating_button')
else:
    print('already uninsta_removed_floating_button')

# ---------------------------------------------------------------------------
# 5) Two switches were merged into their natural parent options.
#    "Block Reel pull-to-refresh" -> the single-Reel switch.
#    "Hide suggested Reels in feed" -> the feed-Reels switch.
# ---------------------------------------------------------------------------
p = BASE + 'classes8/X/036T.smali'
replace_once(p, 'const-string v0, "refresh"', 'const-string v0, "single"', 'uninsta_refresh_to_single')

p = BASE + 'classes2/X/07iP.smali'
replace_once(p, 'const-string v0, "netego"', 'const-string v0, "feed"', 'uninsta_netego_to_feed')

print('PATCH SETTINGS UI DONE')
