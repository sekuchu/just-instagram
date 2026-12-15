import os
root='/root/uninsta/smali461/'
for rel in ['classes2/X/06ms.smali','classes2/X/06nB.smali','classes2/X/06uR.smali','classes2/X/06uT.smali','classes2/X/06vX.smali','classes2/X/06kJ.smali','classes2/X/07lM.smali','classes2/X/07lN.smali','classes2/X/07lP.smali','classes2/X/07nP.smali','classes2/X/07nV.smali','classes2/X/00gM.smali','classes/X/03gv.smali','classes/X/06ub.smali','classes3/X/00G9.smali']:
    p=root+rel
    if not os.path.exists(p):
        print('MISSING', rel); continue
    s=open(p,errors='ignore').read()
    lines=s.splitlines()
    print('=====',rel, len(lines), lines[0] if lines else '')
    for l in lines:
        if l.startswith('.method'):
            print('  ',l)
