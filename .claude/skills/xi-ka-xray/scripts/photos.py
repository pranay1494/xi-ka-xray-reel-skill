# photos.py find "<name>" ["<name>" ...]          free photos on Wikimedia Commons, with licence, author, size and page
# photos.py cat "<Category name>" ...          the same list from the player's category. Use this when search says "too busy": categories keep working. A name shared with others needs the page title, e.g. "Cameron Green (cricketer)"
# photos.py get <folder> key="File name.jpg" ...   downloads them politely and writes <folder>/credits.json
# Wikimedia limits automated traffic: one request at a time, standard thumbnail sizes, and it waits as long as the site asks to.
import sys,json,os,re,time,hashlib,html,urllib.request,urllib.parse,urllib.error
OK=re.compile(r'^(CC BY(-SA)? [\d.]+|CC0|Public domain|GODL)',re.I)   # licences that allow commercial use with credit. NC, ND and fair use are out
# Wikimedia gives far lower limits to scripts that do not say who runs them. Use your page's name and link, never your email or your own name
UA=os.environ.get('PHOTO_UA') or sys.exit('First tell Wikimedia which page is asking: export PHOTO_UA="YourPageReels/1.0 (https://www.instagram.com/your.page/)"')
def fetch(u):
    for a in range(20):
        try:
            b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=40).read();time.sleep(12 if 'upload' in u else 5);return b
        except urllib.error.HTTPError as e:
            if e.code not in(429,503): raise
            s=max(int(e.headers.get('Retry-After') or 0),min(300,30*(a+1)));print('asked to wait',s,'s',flush=True);time.sleep(s)
    sys.exit('still rate limited, try again later')
def api(**k):
    for a in range(10):   # "no photos" and "the site is busy" look alike unless the error is read: a busy search once got reported as no free photo
        r=json.loads(fetch('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(k,action='query',format='json',formatversion=2,prop='imageinfo',iiprop='url|size|extmetadata'))))
        if 'error' not in r: return r.get('query',{}).get('pages',[])
        print('Wikimedia says:',r['error'].get('info'),flush=True);time.sleep(60)
    sys.exit('SEARCH FAILED. This does not mean there are no photos. Try later, or look in the category page of the player')
def info(p):
    i=p['imageinfo'][0];m=i['extmetadata'];g=lambda k:html.unescape(re.sub('<[^>]+>','',m.get(k,{}).get('value',''))).strip()
    return dict(file=p['title'][5:],w=i['width'],h=i['height'],licence=g('LicenseShortName'),licence_url=g('LicenseUrl'),author=g('Artist')[:80],date=g('DateTimeOriginal')[:10],page=i['descriptionurl'],url=i['url'],about=g('ImageDescription')[:110])
def show(ps):
    for p in ps:
        if not p.get('imageinfo'): continue
        d=info(p);print(' ','OK ' if OK.match(d['licence']) else 'NO ',d['file'],'|',d['w'],'x',d['h'],'|',d['licence'],'|',d['author'],'|',d['date'],'|',d['about'],flush=True)
if sys.argv[1]=='cat':
    for q in sys.argv[2:]:
        print('##',q,flush=True);ps=api(generator='categorymembers',gcmtitle='Category:'+q,gcmtype='file',gcmlimit=50)
        show(ps) if ps else print('  no such category, or no files in it',flush=True)
if sys.argv[1]=='find':
    for q in sys.argv[2:]:
        print('##',q);ps=api(generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=15)
        if not ps: print('  searched, nothing found')
        for p in ps:
            d=info(p);print(' ','OK ' if OK.match(d['licence']) else 'NO ',d['file'],'|',d['w'],'x',d['h'],'|',d['licence'],'|',d['author'],'|',d['date'],'|',d['about'])
else:
    out=sys.argv[2];os.makedirs(out,exist_ok=True);W=dict(a.split('=',1) for a in sys.argv[3:]);cf=out+'/credits.json';C=json.load(open(cf)) if os.path.exists(cf) else {}
    W={k:f for k,f in W.items() if not(k in C and os.path.exists(f"{out}/{C[k]['saved']}"))};nf=out+'/info.json';I=json.load(open(nf)) if os.path.exists(nf) else {}   # looked up once, then remembered
    new=[f for f in W.values() if f.replace('_',' ') not in I]
    if new: I.update({d['file'].replace('_',' '):d for d in map(info,(p for p in api(titles='|'.join('File:'+f for f in new)) if 'imageinfo' in p))});json.dump(I,open(nf,'w'))
    for k,f in W.items():
        d=I.get(f.replace('_',' '))
        if not d: print('not on Commons:',f);continue
        if not OK.match(d['licence']): print('REFUSED, licence is',d['licence'],f);continue
        o=f'{out}/{k}{os.path.splitext(f)[1].lower()}'
        if not os.path.exists(o):
            n=f.replace(' ','_');h=hashlib.md5(n.encode()).hexdigest();q=urllib.parse.quote(n);s=next((s for s in(1280,960) if d['w']>s),0)
            b=fetch(f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{s}px-{q}' if s else d['url'])
            if b[:3]!=b'\xff\xd8\xff' and b[:4]!=b'\x89PNG': print('not a picture:',f,b[:60]);continue
            open(o,'wb').write(b)
        C[k]=dict(d,saved=os.path.basename(o));json.dump(C,open(cf,'w'),indent=1,ensure_ascii=False);print('saved',o,d['licence'],flush=True)
