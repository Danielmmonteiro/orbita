# Gera drone/ a partir do index.html. Rode depois de mudar o index.html.
import json,os,re
s=open('index.html').read()
for a in ('chave.js','b612-400.woff2','b612-700.woff2','icone-180.png','icone-192.png'):
    assert a in s,a
    s=s.replace(a,'../'+a)
s=s.replace("register('sw.js')","register('../sw.js')")
s=s.replace('<title>Órbita','<title>Órbita Drone').replace('content="Órbita','content="Órbita Drone')
os.makedirs('drone',exist_ok=True)
open('drone/index.html','w').write(s)
m=json.load(open('manifest.webmanifest'))
m.update(name='Órbita Drone',short_name='Órbita Drone')
for i in m['icons']:i['src']='../'+i['src']
json.dump(m,open('drone/manifest.webmanifest','w'),ensure_ascii=False,indent=1)
