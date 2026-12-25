import zipfile, os, sys

base = '/root/uninsta/base461.apk'
outdir = '/root/uninsta/out'
out = '/mnt/c/Users/User/AppData/Local/Temp/uninsta_dl/patched_unaligned.apk'

dexes = {}
for name in ['classes.dex', 'classes2.dex', 'classes3.dex', 'classes4.dex',
             'classes5.dex', 'classes8.dex', 'classes23.dex']:
    p = os.path.join(outdir, name)
    if not os.path.exists(p):
        print('missing', p)
        continue
    dexes[name] = open(p, 'rb').read()

cloned_dir = '/mnt/c/Users/User/Desktop/Projects/uninsta/work/cloned_assets'
extra_files = {
    'AndroidManifest.xml': os.path.join(cloned_dir, 'AndroidManifest.xml'),
    'res/b6b.png': os.path.join(cloned_dir, 'b6b.png'),
    'res/khs.png': os.path.join(cloned_dir, 'khs.png'),
    'res/kht.png': os.path.join(cloned_dir, 'kht.png'),
}
for zname, path in extra_files.items():
    if os.path.exists(path):
        dexes[zname] = open(path, 'rb').read()
print('replacing entries:', sorted(dexes))

count = 0
replaced = []
with zipfile.ZipFile(base, 'r') as zin:
    with zipfile.ZipFile(out, 'w', allowZip64=True) as zout:
        for zi in zin.infolist():
            data = zin.read(zi.filename)
            if zi.filename in dexes:
                data = dexes[zi.filename]
                replaced.append(zi.filename)
            zout.writestr(zi, data)
            count += 1
print('entries', count, 'replaced', sorted(replaced))
missing = [d for d in dexes if d not in replaced]
if missing:
    print('ERROR: dex entries not present in APK:', missing)
    sys.exit(1)
print('size', os.path.getsize(out))
