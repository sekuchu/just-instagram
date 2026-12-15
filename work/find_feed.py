import glob
res=[]
for f in glob.glob('/root/uninsta/smali461/**/*.smali', recursive=True):
    try:
        s=open(f,errors='ignore').read()
    except Exception:
        continue
    if 'RecyclerView$Adapter' in s and 'clips' in s.lower():
        res.append(f)
print(len(res))
for f in res[:40]:
    print(f)
