import re, shutil

p = '/root/uninsta/smali461/classes2/X/01jJ.smali'
s = open(p, encoding='utf-8').read()
if not s.startswith('#'):
    pass

if 'cond_clips_skip_tab' in s:
    print('tabs already patched')
else:
    shutil.copyfile(p, '/root/uninsta/01jJ.smali.orig')
    old_a01 = '''    sget-object v0, LX/03qf;->A0C:LX/03qf;

    sget-object v1, LX/03qf;->A0G:LX/03qf;

    sget-object v2, LX/03qf;->A08:LX/03qf;

    sget-object v3, LX/03qf;->A0A:LX/03qf;

    sget-object v4, LX/03qf;->A0E:LX/03qf;

    sget-object v5, LX/03qf;->A09:LX/03qf;

    sget-object v6, LX/03qf;->A0F:LX/03qf;

    filled-new-array/range {v0 .. v6}, [LX/03qf;'''
    new_a01 = '''    sget-object v0, LX/03qf;->A0C:LX/03qf;

    sget-object v1, LX/03qf;->A0G:LX/03qf;

    sget-object v2, LX/03qf;->A0A:LX/03qf;

    sget-object v3, LX/03qf;->A0E:LX/03qf;

    sget-object v4, LX/03qf;->A09:LX/03qf;

    sget-object v5, LX/03qf;->A0F:LX/03qf;

    filled-new-array/range {v0 .. v5}, [LX/03qf;'''
    assert old_a01 in s, 'A01 tab array pattern not found'
    s = s.replace(old_a01, new_a01, 1)

    old_loop = '''    invoke-static {v0}, LX/03qf;->A01(Ljava/lang/String;)LX/03qf;

    move-result-object v1

    if-eqz v1, :cond_38'''
    new_loop = '''    invoke-static {v0}, LX/03qf;->A01(Ljava/lang/String;)LX/03qf;

    move-result-object v1

    sget-object v0, LX/03qf;->A08:LX/03qf;

    if-eq v1, v0, :cond_38

    if-eqz v1, :cond_38'''
    assert old_loop in s, 'A05 loop pattern not found'
    s = s.replace(old_loop, new_loop, 1)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('tabs patched')
