BASE = '/root/uninsta/smali461/'
p = BASE + 'classes23/X/16FF.smali'
s = open(p, encoding='utf-8').read()
old = '''    move-object/from16 v0, p6

    invoke-static {v0}, Lcom/uninsta/ScrollControlEntry;->injectState(LX/0m7X;)V
'''
new = '''    move-object/from16 v0, p6

    const-string v1, "Uninsta"

    if-nez v0, :uninsta_p6_not_null

    const-string v2, "p6 null"

    invoke-static {v1, v2}, Landroid/util/Log;->d(Ljava/lang/String;Ljava/lang/String;)I

    goto :uninsta_p6_logged

    :uninsta_p6_not_null
    invoke-virtual {v0}, Ljava/lang/Object;->getClass()Ljava/lang/Class;

    move-result-object v2

    invoke-virtual {v2}, Ljava/lang/Class;->getName()Ljava/lang/String;

    move-result-object v2

    invoke-static {v1, v2}, Landroid/util/Log;->d(Ljava/lang/String;Ljava/lang/String;)I

    :uninsta_p6_logged
    invoke-static {v0}, Lcom/uninsta/ScrollControlEntry;->injectState(LX/0m7X;)V
'''
if 'if-eqz v0, :uninsta_p6_not_null' in s:
    s = s.replace('if-eqz v0, :uninsta_p6_not_null', 'if-nez v0, :uninsta_p6_not_null', 1)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('fixed p6 condition')
elif 'uninsta_p6_not_null' in s:
    print('already patched')
else:
    assert old in s
    open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new, 1))
    print('patched p6 logging')
