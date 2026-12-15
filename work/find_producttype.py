import glob
res=[]
for f in glob.glob('/root/uninsta/smali461/**/*.smali', recursive=True):
    try:
        s=open(f,errors='ignore').read()
    except Exception:
        continue
    if 'com/instagram/model/mediatype/ProductType' in s:
        res.append(f)
print(len(res))
for f in res[:60]:
    print(f)
