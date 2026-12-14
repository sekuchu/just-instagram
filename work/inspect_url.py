import glob, os
root='/root/uninsta/smali461'
names=['UrlHandlerLauncherActivity.smali','ClipsUrlHandlerActivity.smali','ShortUrlReelLoadingFragment.smali']
for n in names:
    hits=glob.glob(root+'/**/'+n, recursive=True)
    print('==', n, hits)
    if hits:
        s=open(hits[0], errors='ignore').read()
        print(s[:3000])
