def insert_after(path, anchor, snippet, token):
    s=open(path, encoding='utf-8').read()
    if token in s:
        print('already', token)
        return
    assert anchor in s, 'anchor not found in '+path
    s=s.replace(anchor, anchor+snippet, 1)
    open(path,'w',encoding='utf-8',newline='\n').write(s)
    print('patched', token)

root='/root/uninsta/smali461/'

# 0A5s.A06
f=root+'classes3/X/0A5s.smali'
s=open(f, encoding='utf-8').read()
anchor='''    iput-object v0, p0, LX/0A5s;->A01:Ljava/util/List;

    invoke-static {p0}, LX/0A5s;->A01(LX/0A5s;)V'''
snippet='''

    iget-object v0, p0, LX/0A5s;->A01:Ljava/util/List;

    invoke-static {v0}, LX/06ms;->A0P(Ljava/util/List;)Ljava/util/List;

    move-result-object v0

    invoke-static {v0}, Ljava/util/Collections;->unmodifiableList(Ljava/util/List;)Ljava/util/List;

    move-result-object v0

    iput-object v0, p0, LX/0A5s;->A01:Ljava/util/List;

    # uninsta_filter_clips_feed
'''
insert_after(f, anchor, snippet, 'uninsta_filter_clips_feed')

# 0A5s.A08
anchor2='''    iput-object v0, p0, LX/0A5s;->A01:Ljava/util/List;

    iget-object v4, p0, LX/0A5s;->A03:Ljava/util/Map;'''
insert_after(f, anchor2, snippet.replace('# uninsta_filter_clips_feed','# uninsta_filter_clips_feed_a08'), 'uninsta_filter_clips_feed_a08')

# 06yR.A02
f2=root+'classes2/X/06yR.smali'
anchor3='''    iput-object v0, v6, LX/0A5s;->A01:Ljava/util/List;

    invoke-static {v6}, LX/0A5s;->A01(LX/0A5s;)V'''
snippet3='''

    iget-object v0, v6, LX/0A5s;->A01:Ljava/util/List;

    invoke-static {v0}, LX/06ms;->A0P(Ljava/util/List;)Ljava/util/List;

    move-result-object v0

    invoke-static {v0}, Ljava/util/Collections;->unmodifiableList(Ljava/util/List;)Ljava/util/List;

    move-result-object v0

    iput-object v0, v6, LX/0A5s;->A01:Ljava/util/List;

    # uninsta_filter_clips_feed_06yr
'''
insert_after(f2, anchor3, snippet3, 'uninsta_filter_clips_feed_06yr')
