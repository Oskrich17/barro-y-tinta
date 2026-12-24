"""Publicación con la API oficial de YouTube. Solo biblioteca estándar.
La clave del cliente OAuth la añade el proxy del entorno (cabecera Basic): nunca está en el código.
El permiso temporal se guarda fuera del repositorio, en el archivo que indica YT_TOKEN.
  python youtube.py codigo CLIENT_ID        pide el código que el propietario escribe en google.com/device
  python youtube.py permiso CLIENT_ID       recoge el permiso cuando ya se ha aceptado
  python youtube.py renovar                 alarga el permiso ya concedido
  python youtube.py canal                   muestra a qué canal da acceso (comprobar SIEMPRE antes de subir)
  python youtube.py subir video.mp4 datos.json     sube en PRIVADO y escribe el identificador
  python youtube.py estado ID
  python youtube.py miniatura ID imagen.jpg
  python youtube.py programar ID 2026-12-27T11:00:00Z   publica solo en esa fecha; con aprobación expresa
  python youtube.py visibilidad ID public   solo con aprobación expresa del propietario
Cada operación queda anotada en publicar/registro.md.
"""
import sys,os,json,time,urllib.request as u,urllib.parse as q,urllib.error,datetime,pathlib
TK=os.environ.get('YT_TOKEN') or sys.exit('Falta YT_TOKEN');A='https://www.googleapis.com';R=pathlib.Path(__file__).with_name('registro.md')
def pide(url,data=None,h={},m=None,t=300):
    try:
        with u.urlopen(u.Request(url,data,h,method=m),timeout=t) as r: return r.status,dict(r.headers),r.read()
    except urllib.error.HTTPError as e: return e.code,dict(e.headers),e.read()
def anota(s):
    with open(R,'a') as f: f.write(f'- {datetime.datetime.now(datetime.timezone.utc):%Y-%m-%d %H:%M} UTC: {s}\n')
def guarda(d):
    with os.fdopen(os.open(TK,os.O_WRONLY|os.O_CREAT|os.O_TRUNC,0o600),'w') as f: json.dump(d,f)
def tok(): return {'Authorization':'Bearer '+json.load(open(TK))['access_token']}
def js(r):
    if r[0]>=300: sys.exit(f'Error {r[0]}: {r[2].decode()[:800]}')
    return json.loads(r[2])
c,*a=sys.argv[1:]
if c=='codigo':
    d=js(pide('https://oauth2.googleapis.com/device/code',q.urlencode({'client_id':a[0],'scope':A+'/auth/youtube'}).encode()));guarda({'device_code':d['device_code']});print('Página:',d['verification_url'],'Código:',d['user_code'],'Caduca en',d['expires_in']//60,'min')
elif c=='permiso':
    d=js(pide('https://oauth2.googleapis.com/token',q.urlencode({'device_code':json.load(open(TK))['device_code'],'grant_type':'urn:ietf:params:oauth:grant-type:device_code'}).encode()));guarda(d);print('Permiso recibido. Caduca en',d['expires_in']//60,'min')
elif c=='renovar':
    v=json.load(open(TK));d=js(pide('https://oauth2.googleapis.com/token',q.urlencode({'refresh_token':v['refresh_token'],'grant_type':'refresh_token'}).encode()));guarda({**v,**d});print('Permiso renovado. Caduca en',d['expires_in']//60,'min')
elif c=='canal':
    for i in js(pide(A+'/youtube/v3/channels?part=snippet,status,statistics&mine=true',h=tok())).get('items',[]): print(i['id'],i['snippet']['title'],i['status'],i['statistics'])
elif c=='subir':
    v,d=a[0],json.load(open(a[1]));n=os.path.getsize(v);d.setdefault('status',{})['privacyStatus']='private'
    s,h,b=pide(A+'/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status',json.dumps(d).encode(),{**tok(),'Content-Type':'application/json; charset=UTF-8','X-Upload-Content-Length':str(n),'X-Upload-Content-Type':'video/mp4'})
    if s>=300: sys.exit(f'Error {s}: {b.decode()[:800]}')
    L={k.lower():x for k,x in h.items()}['location'];o=0;f=open(v,'rb');fallos=0
    while True:
        f.seek(o);p=f.read(16<<20)
        try: s,h,b=pide(L,p,{'Content-Range':f'bytes {o}-{o+len(p)-1}/{n}'},'PUT')
        except OSError: s=599
        if s in(200,201): break
        if s!=308:
            fallos+=1
            if s<500 or fallos>6: sys.exit(f'Error {s}: {b.decode()[:800]}')
            time.sleep(2**fallos);s,h,b=pide(L,b'',{'Content-Range':f'bytes */{n}'},'PUT')
            if s in(200,201): break
        r={k.lower():x for k,x in h.items()}.get('range');o=int(r.split('-')[1])+1 if r else 0;print(f'{o*100//n} %',flush=True)
    i=json.loads(b)['id'];anota(f'subido en privado {i} («{d["snippet"]["title"]}»)');print('ID',i)
elif c=='estado': print(json.dumps(js(pide(A+'/youtube/v3/videos?part=status,processingDetails,contentDetails&id='+a[0],h=tok())),indent=1))
elif c=='miniatura': js(pide(A+'/upload/youtube/v3/thumbnails/set?videoId='+a[0],open(a[1],'rb').read(),{**tok(),'Content-Type':'image/jpeg'}));anota('miniatura puesta en '+a[0]);print('Miniatura puesta')
elif c in('visibilidad','programar'):
    s=js(pide(A+'/youtube/v3/videos?part=status&id='+a[0],h=tok()))['items'][0]['status'];s={k:s[k] for k in('embeddable','license','publicStatsViewable','selfDeclaredMadeForKids') if k in s};s.update({'privacyStatus':'private','publishAt':a[1]} if c=='programar' else {'privacyStatus':a[1]})
    print(js(pide(A+'/youtube/v3/videos?part=status',json.dumps({'id':a[0],'status':s}).encode(),{**tok(),'Content-Type':'application/json'},'PUT'))['status']);anota(f'{a[0]} se publicará el {a[1]}' if c=='programar' else f'{a[0]} pasa a {a[1]}')
