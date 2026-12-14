import os, re
root='/root/uninsta/smali461'
files=[
 'classes22/com/instagram/url/UrlHandlerLauncherActivity.smali',
 'classes22/instagram/features/clips/urlhandlers/clips/ClipsUrlHandlerActivity.smali',
 'classes32/com/instagram/feed/urlhandler/ShortUrlReelLoadingFragment.smali',
]
for rel in files:
    p=os.path.join(root,rel)
    s=open(p,errors='ignore').read()
    lines=s.splitlines()
    print('=========',rel, len(lines))
    for i,l in enumerate(lines):
        if l.startswith('.method'):
            print(i+1,l)
    for i,l in enumerate(lines):
        if 'ClipsViewerSource' in l or '17eN' in l or 'ThirdParty' in l or 'const-string' in l and ('reel' in l.lower() or 'url' in l.lower()):
            print(i+1,l.strip())
