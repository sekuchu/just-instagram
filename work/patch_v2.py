import re, shutil

root='/root/uninsta/smali461/'

def insert_return(rel, method_decl, token):
    p=root+rel
    s=open(p, encoding='utf-8').read()
    if token in s:
        print('already patched', rel)
        return
    lines=s.splitlines(keepends=True)
    idx=None
    for i,l in enumerate(lines):
        if l.startswith(method_decl):
            idx=i
            break
    if idx is None:
        raise SystemExit('method not found: '+method_decl+' in '+rel)
    # find .registers line
    j=idx+1
    while j < len(lines) and not lines[j].strip().startswith('.registers'):
        j+=1
    if j >= len(lines):
        raise SystemExit('no .registers after '+method_decl)
    lines.insert(j+1, '    return-void\n\n    # '+token+'\n\n')
    open(p,'w',encoding='utf-8',newline='\n').write(''.join(lines))
    print('patched', rel, method_decl)

# 1) disable Reels pull/refresh trigger in ClipsViewer RefreshViewController
insert_return('classes8/X/036T.smali', '.method public final A01(ZZ)V', 'uninsta_no_refresh')
# 2) remove ClipsNetego (suggested Reels) rows from home feed
insert_return('classes2/X/07iP.smali', '.method public final bridge synthetic buildRowViewTypes(LX/09VO;Ljava/lang/Object;Ljava/lang/Object;)V', 'uninsta_no_clips_netego')
