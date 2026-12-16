import json,re,subprocess,sys,time
from concurrent.futures import ThreadPoolExecutor
D=json.load(open(sys.argv[1]));out=sys.argv[2]
try: done=json.load(open(out))
except: done={}
def get(u):
    for i in range(3):
        r=subprocess.run(["curl","-s","-L","-m","30","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124",u],capture_output=True,text=True).stdout
        if r and 'emlakjet' in r:
            m=re.search(r'coordinates\\?":\{\\?"lat\\?":([0-9.]+),\\?"lng\\?":([0-9.]+)',r)
            f=sorted(set(n for n,v in re.findall(r'LocationFeatureSpecification\\?",\\?"name\\?":\\?"([^"\\]+)\\?",\\?"value\\?":(true|false)',r) if v=='true'))
            return {'c':[float(m.group(1)),float(m.group(2))] if m else None,'f':f}
        time.sleep(2)
    return None
urls=[d['url'] for d in D if d['url'] not in done]
print(len(urls),'kaldı',flush=True)
n=0
with ThreadPoolExecutor(4) as ex:
    for u,c in zip(urls,ex.map(get,urls)):
        done[u]=c;n+=1
        if n%250==0:
            json.dump(done,open(out,'w'));print(n,sum(1 for v in done.values() if v),flush=True)
json.dump(done,open(out,'w'));print('bitti',len(done),sum(1 for v in done.values() if v),flush=True)
