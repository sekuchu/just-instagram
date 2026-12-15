import glob, re, os
root='/root/uninsta/smali461'
hits=[]
for f in glob.glob(root+'/**/*.smali', recursive=True):
    try:
        s=open(f, errors='ignore').read()
    except Exception:
        continue
    if 'ProductType;->A07' in s:
        # count and sample lines
        lines=[(i+1,l.strip()) for i,l in enumerate(s.splitlines()) if 'ProductType;->A07' in l]
        hits.append((f, lines[:5]))
print(len(hits))
for f, ls in hits[:80]:
    print(f.replace(root+'/',''))
    for n,l in ls:
        print('   ', n, l)
