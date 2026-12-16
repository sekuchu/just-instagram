import zipfile, os, sys

base = '/root/uninsta/base461.apk'
outdir = '/root/uninsta/out'
out = '/mnt/c/Users/User/AppData/Local/Temp/uninsta_dl/patched_unaligned.apk'

dexes = {}
for name in ['classes.dex', 'classes2.dex', 'classes3.dex', 'classes4.dex',
             'classes5.dex', 'classes8.dex', 'classes23.dex']:
    p = os.path.join(outdir, name)
    if os.path.exists(p):
        dexes[name] = open(p, 'rb').read()

with zipfile.ZipFile(base, 'r') as zin:
    with zipfile.ZipFile(out, 'w', allowZip64=True) as zout:
        for zi in zin.infolist():
            data = zin.read(zi.filename)
            if zi.filename in dexes:
                data = dexes[zi.filename]
            zout.writestr(zi, data)
