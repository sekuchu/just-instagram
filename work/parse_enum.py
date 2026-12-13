import re, sys

path = sys.argv[1]
src = open(path, encoding='utf-8').read()
m = re.search(r'\.method[^\n]*<clinit>\(\)V(.*?)\.end method', src, re.S)
body = m.group(1)
lines = [l.strip() for l in body.splitlines() if l.strip() and not l.strip().startswith('#')]
out = {}
pending_strings = []
for l in lines:
    mm = re.match(r'const-string(?:/jumbo)? (v\d+), "(.*)"$', l)
    if mm:
        pending_strings.append(mm.group(2))
        continue
    mm = re.match(r'sput-object v\d+, L[^;]+;->([A-Za-z0-9_]+):', l)
    if mm:
        field = mm.group(1)
        names = [s for s in pending_strings if re.fullmatch(r'[A-Z][A-Z0-9_]*', s)]
        out[field] = names[-1] if names else (pending_strings[-1] if pending_strings else None)
        pending_strings = []
for k in sorted(out, key=lambda x: (out[x] or '')):
    print(f"{k} = {out[k]}")
print('total', len(out))
