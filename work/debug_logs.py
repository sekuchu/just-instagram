import os

BASE = '/root/uninsta/smali461/'


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def write(path, text):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def patch(path, old, new, label):
    text = read(path)
    if label in text:
        print('already', label)
        return
    if old not in text:
        raise AssertionError('not found: ' + label)
    write(path, text.replace(old, new, 1))
    print('patched', label)


log = '''    const-string v0, "Uninsta"
    const-string v1, "{}"
    invoke-static {{v0, v1}}, Landroid/util/Log;->d(Ljava/lang/String;Ljava/lang/String;)I

'''

patch(BASE + 'classes23/X/0l5u.smali',
      '.method public final onResume()V\n    .registers 3\n\n',
      '.method public final onResume()V\n    .registers 3\n\n' + log.format('0l5u resume'),
      'debug 0l5u resume')

patch(BASE + 'classes23/X/16FF.smali',
      '.method public static final A01(LX/0a5r;LX/1eza;LX/1eza;LX/1eza;LX/1eza;Lcom/instagram/settings2/core/viewmodel/SettingsScreenViewModel;LX/0m7X;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function2;Lkotlin/jvm/functions/Function3;III)V\n    .registers 97\n\n',
      '.method public static final A01(LX/0a5r;LX/1eza;LX/1eza;LX/1eza;LX/1eza;Lcom/instagram/settings2/core/viewmodel/SettingsScreenViewModel;LX/0m7X;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function1;Lkotlin/jvm/functions/Function2;Lkotlin/jvm/functions/Function3;III)V\n    .registers 97\n\n' + log.format('16FF A01'),
      'debug 16FF A01')

patch(BASE + 'classes23/X/1azO.smali',
      '.method public final bridge synthetic invoke(Ljava/lang/Object;)Ljava/lang/Object;\n    .registers 39\n\n',
      '.method public final bridge synthetic invoke(Ljava/lang/Object;)Ljava/lang/Object;\n    .registers 39\n\n' + log.format('1azO invoke'),
      'debug 1azO invoke')
