import os, re
root='/root/uninsta/smali461'
paths={
 '17eN': 'classes22/X/17eN.smali',
}
for k,rel in paths.items():
    p=os.path.join(root,rel)
    print('==',k, os.path.exists(p), p)
    if not os.path.exists(p):
        # search only classes22/X for file
        import glob
        hits=glob.glob(root+'/**/17eN.smali', recursive=True)
        print('glob hits', hits[:5])
        if hits:
            p=hits[0]; rel=p
    s=open(p,errors='ignore').read()
    lines=s.splitlines()
    print('lines', len(lines))
    for i,l in enumerate(lines):
        if l.startswith('.method'):
            print(i+1, l)
    print('--- ClipsViewerSource refs')
    for i,l in enumerate(lines):
        if 'ClipsViewerSource;->' in l:
            print(i+1, l.strip())
