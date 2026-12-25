BASE = '/root/uninsta/smali461/'


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def write(path, text):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


# 16FF.A01: keep only the injectState call at the top.
p = BASE + 'classes23/X/16FF.smali'
s = read(p)
start = s.index('.method public static final A01(LX/0a5r;')
reg = s.index('.registers 97', start)
reg_end = s.index('\n', reg) + 1
first = s.index('    move-object/from16 v16, p12', start)
prefix = s[:reg_end]
hook = '''
    move-object/from16 v0, p6

    invoke-static {v0}, Lcom/uninsta/ScrollControlEntry;->injectState(LX/0m7X;)V

'''
write(p, prefix + hook + s[first:])
print('cleaned 16FF.A01')

for name, method, message in (
        ('0l5u', 'onResume', '0l5u resume'),
        ('1azO', 'invoke', '1azO invoke')):
    p = BASE + 'classes23/X/' + name + '.smali'
    s = read(p)
    block = ('    const-string v0, "Uninsta"\n'
             '    const-string v1, "' + message + '"\n'
             '    invoke-static {v0, v1}, Landroid/util/Log;->d(Ljava/lang/String;Ljava/lang/String;)I\n\n')
    if block not in s:
        raise AssertionError('debug block not found in ' + p)
    write(p, s.replace(block, '', 1))
    print('cleaned', name)
