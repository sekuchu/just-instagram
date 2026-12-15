import re
files=[l.strip() for l in open('/root/uninsta/a07.txt') if l.strip()]
for f in files:
    try:
        s=open(f, errors='ignore').read()
    except Exception:
        continue
    if 'feed' not in s.lower():
        continue
    print('=====', f)
    methods=[l for l in s.splitlines() if l.startswith('.method')]
    print(' methods:', methods[:8])
    strs=[l.strip() for l in s.splitlines() if 'const-string' in l and ('feed' in l.lower() or 'clip' in l.lower() or 'reel' in l.lower())]
    for x in strs[:12]:
        print('  ', x)
