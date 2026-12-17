import os, re, shutil, sys

BASE = '/root/uninsta/smali461'

def read(p):
    return open(p, encoding='utf-8').read()

def write(p, s):
    if not os.path.exists(p + '.orig'):
        shutil.copyfile(p, p + '.orig')
    open(p, 'w', encoding='utf-8', newline='\n').write(s)

def guard_block(call_class, cfg_reg, label):
    return (
        f"    move-object/from16 v0, {cfg_reg}\n\n"
        f"    invoke-static {{v0}}, {call_class}->A0P(Lcom/instagram/clips/intf/ClipsViewerConfig;)Z\n\n"
        f"    move-result v0\n\n"
        f"    if-eqz v0, :cond_guard_ok_{label}\n\n"
        f"    return-void\n\n"
        f"    :cond_guard_ok_{label}\n\n"
    )

def add_guard(path, name, cfg_reg):
    s = read(path)
    key = f".method"
    m = re.search(rf'^\.method[^\n]* {re.escape(name)}\([^\n]*\n', s, re.M)
    assert m, f'method {name} not found in {path}'
    header_end = m.end()
    r = re.match(r'\s*\.registers (\d+)\n', s[header_end:])
    assert r, f'no .registers after {name} in {path}'
    insert_at = header_end + r.end()
    marker = f':cond_guard_ok_{name}'
    if marker in s:
        print('guard already present', path, name)
        return
    s = s[:insert_at] + '\n' + guard_block('LX/00gI;', cfg_reg, name) + s[insert_at:]
    write(path, s)
    print('guard added', path, name, 'cfg', cfg_reg)

# 1) helper + guards in LX/00gI (classes3)
p = os.path.join(BASE, 'classes3/X/00gI.smali')
s = read(p)
if 'A0P(Lcom/instagram/clips/intf/ClipsViewerConfig;)Z' not in s:
    helper = '''
.method public static final A0P(Lcom/instagram/clips/intf/ClipsViewerConfig;)Z
    .registers 3

    iget-object v0, p0, Lcom/instagram/clips/intf/ClipsViewerConfig;->A00:Lcom/instagram/clips/intf/ClipsViewerSource;

    if-nez v0, :cond_nonnull

    const/4 v0, 0x0

    return v0

    :cond_nonnull
    sget-object v1, Lcom/instagram/clips/intf/ClipsViewerSource;->A18:Lcom/instagram/clips/intf/ClipsViewerSource;

    if-ne v0, v1, :cond_s1

    const/4 v0, 0x1

    return v0

    :cond_s1
    sget-object v1, Lcom/instagram/clips/intf/ClipsViewerSource;->A1A:Lcom/instagram/clips/intf/ClipsViewerSource;

    if-ne v0, v1, :cond_s2

    const/4 v0, 0x1

    return v0

    :cond_s2
    sget-object v1, Lcom/instagram/clips/intf/ClipsViewerSource;->A1B:Lcom/instagram/clips/intf/ClipsViewerSource;

    if-ne v0, v1, :cond_s3

    const/4 v0, 0x1

    return v0

    :cond_s3
    sget-object v1, Lcom/instagram/clips/intf/ClipsViewerSource;->A1C:Lcom/instagram/clips/intf/ClipsViewerSource;

    if-ne v0, v1, :cond_s4

    const/4 v0, 0x1

    return v0

    :cond_s4
    sget-object v1, Lcom/instagram/clips/intf/ClipsViewerSource;->A2X:Lcom/instagram/clips/intf/ClipsViewerSource;

    if-ne v0, v1, :cond_s5

    const/4 v0, 0x1

    return v0

    :cond_s5
    sget-object v1, Lcom/instagram/clips/intf/ClipsViewerSource;->A3I:Lcom/instagram/clips/intf/ClipsViewerSource;

    if-ne v0, v1, :cond_s6

    const/4 v0, 0x1

    return v0

    :cond_s6
    const/4 v0, 0x0

    return v0
.end method
'''
    s = s.rstrip('\n') + '\n' + helper
    write(p, s)
    print('helper added to', p)

add_guard(p, 'A0E', 'p2')
add_guard(p, 'A0G', 'p0')
add_guard(p, 'A0H', 'p0')
add_guard(p, 'A0M', 'p2')
add_guard(p, 'A0N', 'p2')

# 2) guards in LX/03in (classes) direct launcher helper
p = os.path.join(BASE, 'classes/X/03in.smali')
for name, reg in [('A0h', 'p2'), ('A0j', 'p1'), ('A0l', 'p1'), ('A0m', 'p1'),
                  ('A0n', 'p1'), ('A0o', 'p1'), ('A0p', 'p1'), ('A0q', 'p1')]:
    add_guard(p, name, reg)

# 3) adapter getItemCount clamp in LX/083m (classes5)
p = os.path.join(BASE, 'classes5/X/083m.smali')
s = read(p)
old = '''    invoke-interface {v0}, Ljava/util/List;->size()I

    move-result v1

    const v0, 0x4bf96a9f'''
new = '''    invoke-interface {v0}, Ljava/util/List;->size()I

    move-result v1

    const/4 v0, 0x1

    if-le v1, v0, :cond_clamp_ok

    move v1, v0

    :cond_clamp_ok

    const v0, 0x4bf96a9f'''
if 'cond_clamp_ok' in s:
    print('clamp already present')
else:
    assert old in s, 'getItemCount pattern not found'
    s = s.replace(old, new, 1)
    write(p, s)
    print('clamp added to', p)

# 4) LX/0Cmx (classes5): rewrite A01 to always disable pager input; drop A07 move in A06
p = os.path.join(BASE, 'classes5/X/0Cmx.smali')
s = read(p)
if 'cond_end_A01_disabled' not in s:
    m = re.search(r'^\.method public static final A01\(LX/0Cmx;\)V\n.*?^\.end method\n', s, re.M | re.S)
    assert m, 'A01 not found'
    new_a01 = '''.method public static final A01(LX/0Cmx;)V
    .registers 5

    iget-object v2, p0, LX/0Cmx;->A0H:Landroidx/viewpager2/widget/ViewPager2;

    if-eqz v2, :cond_end_A01_disabled

    const/4 v1, 0x0

    invoke-virtual {v2, v1}, Landroidx/viewpager2/widget/ViewPager2;->setUserInputEnabled(Z)V

    :cond_end_A01_disabled
    return-void
.end method
'''
    s = s[:m.start()] + new_a01 + s[m.end():]
    write(p, s)
    print('A01 rewritten')
else:
    print('A01 already patched')

if 'ViewPager2;->A07(IZ)V' in s:
    old_call = '    invoke-virtual {v1, p1, p2}, Landroidx/viewpager2/widget/ViewPager2;->A07(IZ)V\n\n'
    assert old_call in s, 'A07 call pattern not found'
    s = s.replace(old_call, '', 1)
    write(p, s)
    print('A06 pager move removed')
else:
    print('A06 already patched')

print('PATCH DONE')
