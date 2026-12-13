import re, sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
m = re.search(r'\.method[^\n]*<clinit>\(\)V(.*?)\.end method', s, re.S)
body = m.group(1)
blocks = []
cur = []
for line in body.splitlines():
    t = line.strip()
    if t.startswith('sput-object') and '->' in t:
        field = re.search(r'->(\w+):', t).group(1)
        blocks.append((field, cur))
        cur = []
    else:
        cur.append(t)
for field, lines in blocks:
    strs = []
    ints = []
    for t in lines:
        mm = re.match(r'const-string(?:/jumbo)? v\d+, "(.*)"$', t)
        if mm: strs.append(mm.group(1))
        mm = re.match(r'const(?:/4|/16)? (v\d+), (0x[0-9a-f]+|-?\d+)$', t)
        if mm: ints.append(mm.group(2))
    print(field, '| strings:', strs, '| ints:', ints[-6:])
