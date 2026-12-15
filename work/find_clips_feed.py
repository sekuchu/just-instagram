import glob
res=[]
for f in glob.glob('/root/uninsta/smali461/**/com/instagram/feed/**/*.smali', recursive=True):
    try:
        s=open(f,errors='ignore').read()
    except Exception:
        continue
    if 'clips' in s.lower():
        res.append(f)
print(len(res))
for f in res[:40]:
    print(f)
