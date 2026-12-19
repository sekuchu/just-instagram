p='/root/uninsta/smali461/classes2/X/06ms.smali'
s=open(p, encoding='utf-8').read()
# make helper safe for non-LX/08AY items
old='''    invoke-interface {v1}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v2

    check-cast v2, LX/08AY;

    invoke-virtual {v2}, LX/08AY;->A0A()LX/06zt;'''
new='''    invoke-interface {v1}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v2

    instance-of v3, v2, LX/08AY;

    if-nez v3, :cond_is_08ay

    invoke-virtual {v0, v2}, Ljava/util/AbstractCollection;->add(Ljava/lang/Object;)Z

    goto :goto_loop

    :cond_is_08ay
    check-cast v2, LX/08AY;

    invoke-virtual {v2}, LX/08AY;->A0A()LX/06zt;'''
if old in s:
    s=s.replace(old,new,1)
    print('helper made safe')
elif 'cond_is_08ay' in s:
    print('helper already safe')
else:
    raise SystemExit('helper pattern not found')

if 'uninsta_filter_clips_feed_rows' in s:
    print('A1V already patched')
else:
    old_m='''.method public final A1V(Ljava/util/List;)Z
    .registers 37
'''
    new_m=old_m+'''
    invoke-static {p1}, LX/06ms;->A0P(Ljava/util/List;)Ljava/util/List;

    move-result-object p1

    # uninsta_filter_clips_feed_rows
'''
    assert old_m in s, 'A1V header not found'
    s=s.replace(old_m,new_m,1)
    print('A1V filter inserted')
open(p,'w',encoding='utf-8',newline='\n').write(s)
