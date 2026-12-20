def patch(path, reg, anchor, token):
    s=open(path, encoding='utf-8').read()
    if token in s:
        print('already', token); return
    assert anchor in s, 'anchor not found in '+path+' '+token
    snippet=f'''    iget-object v0, {reg}, LX/0A5s;->A01:Ljava/util/List;

    invoke-static {{v0}}, LX/06ms;->A0P(Ljava/util/List;)Ljava/util/List;

    move-result-object v0

    invoke-static {{v0}}, Ljava/util/Collections;->unmodifiableList(Ljava/util/List;)Ljava/util/List;

    move-result-object v0

    iput-object v0, {reg}, LX/0A5s;->A01:Ljava/util/List;

    # {token}

'''
    s=s.replace(anchor, anchor.replace('\n\n', '\n\n'+snippet, 1), 1)
    # Actually place snippet after anchor's iput line and before following code
    # anchor structure: iput line + blank + next line; insert after iput line
    s=s.replace(anchor, anchor, 1)
    open(path,'w',encoding='utf-8',newline='\n').write(s)
    print('patched', token)

root='/root/uninsta/smali461/'

def patch_after_iput(path, iput_line, following, reg, token):
    s=open(path, encoding='utf-8').read()
    if token in s:
        print('already', token); return
    anchor=iput_line+'\n\n'+following
    assert anchor in s, 'anchor not found in '+path+' '+token
    snippet=f'''iput-placeholder'''
    # replace iput line with iput line + filter block
    block=f'''    iget-object v0, {reg}, LX/0A5s;->A01:Ljava/util/List;

    invoke-static {{v0}}, LX/06ms;->A0P(Ljava/util/List;)Ljava/util/List;

    move-result-object v0

    invoke-static {{v0}}, Ljava/util/Collections;->unmodifiableList(Ljava/util/List;)Ljava/util/List;

    move-result-object v0

    iput-object v0, {reg}, LX/0A5s;->A01:Ljava/util/List;

    # {token}'''
    new=iput_line+'\n\n'+block+'\n\n'+following
    s=s.replace(anchor,new,1)
    open(path,'w',encoding='utf-8',newline='\n').write(s)
    print('patched', token)

f=root+'classes2/X/06ms.smali'
patch_after_iput(f, '    iput-object v0, v8, LX/0A5s;->A01:Ljava/util/List;', '    iget-object v4, v8, LX/0A5s;->A03:Ljava/util/Map;', 'v8', 'uninsta_filter_clips_feed_a08b')
patch_after_iput(f, '    iput-object v0, v5, LX/0A5s;->A01:Ljava/util/List;', '    invoke-static {v5}, LX/0A5s;->A01(LX/0A5s;)V\n\n    sget-object v1, LX/0007;->A04:Ljava/lang/Integer;', 'v5', 'uninsta_filter_clips_feed_a1h')
patch_after_iput(f, '    iput-object v0, v5, LX/0A5s;->A01:Ljava/util/List;', '    invoke-static {v5}, LX/0A5s;->A01(LX/0A5s;)V\n\n    sget-object v1, LX/0007;->A09:Ljava/lang/Integer;', 'v5', 'uninsta_filter_clips_feed_a1s')

f2=root+'classes2/X/06yN.smali'
patch_after_iput(f2, '    iput-object v0, v7, LX/0A5s;->A01:Ljava/util/List;', '    invoke-static {v7}, LX/0A5s;->A01(LX/0A5s;)V\n\n    sget-object v1, LX/0007;->A05:Ljava/lang/Integer;', 'v7', 'uninsta_filter_clips_feed_06yn')

f3=root+'classes4/X/05FL.smali'
patch_after_iput(f3, '    iput-object v0, v6, LX/0A5s;->A01:Ljava/util/List;', '    invoke-static {v6}, LX/0A5s;->A01(LX/0A5s;)V\n\n    sget-object v1, LX/0007;->A06:Ljava/lang/Integer;', 'v6', 'uninsta_filter_clips_feed_05fl')
