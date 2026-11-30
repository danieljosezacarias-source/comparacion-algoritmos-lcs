import csv,json,random,sys,time,tracemalloc,subprocess,statistics,platform
from pathlib import Path
from lcs import ALGORITHMS,is_subsequence
ROOT=Path(__file__).resolve().parents[1]
def worker():
    alg,mode,x,y=json.load(sys.stdin)
    sys.setrecursionlimit(max(3000,len(x)+len(y)+100))
    try:
        if mode=='memory': tracemalloc.start()
        wall=time.perf_counter_ns(); cpu=time.process_time_ns()
        z=ALGORITHMS[alg](x,y)
        cpu=time.process_time_ns()-cpu; wall=time.perf_counter_ns()-wall
        peak=tracemalloc.get_traced_memory()[1] if mode=='memory' else None
        if mode=='memory': tracemalloc.stop()
        assert is_subsequence(z,x) and is_subsequence(z,y)
        print(json.dumps(dict(status='OK',lcs=len(z),cpu_ns=cpu if mode=='cpu' else None,wall_ns=wall if mode=='cpu' else None,peak_bytes=peak)))
    except (RecursionError,MemoryError) as e: print(json.dumps(dict(status=type(e).__name__)))
def run(limit=5,reps=3):
    rng=random.Random(42); data=[]
    for n in [5,10,15,20,50,100,1000]:
        x=''.join(rng.choices('ABCD',k=n)); y=''.join(rng.choices('ABCD',k=n)); data.append(dict(id=f'R{n}',kind='random',x=x,y=y))
    for n in [5,10,15,100,1000]:
        x=''.join(rng.choices('ABCD',k=n)); data.append(dict(id=f'I{n}',kind='identical',x=x,y=x))
    (ROOT/'datasets/inputs.json').write_text(json.dumps(data,indent=2),encoding='utf8')
    rows=[]
    for d in data:
        lengths=set()
        for alg in ALGORITHMS:
            for mode in ['cpu','memory']:
                for rep in range(1,reps+1):
                    row=dict(dataset=d['id'],kind=d['kind'],n=len(d['x']),m=len(d['y']),algorithm=alg,mode=mode,rep=rep,limit_s=limit,status='',lcs='',cpu_ns='',wall_ns='',peak_bytes='')
                    try:
                        p=subprocess.run([sys.executable,'-m','experiments.benchmark','worker'],input=json.dumps([alg,mode,d['x'],d['y']]),text=True,capture_output=True,timeout=row['limit_s'],cwd=ROOT,check=True)
                        row.update(json.loads(p.stdout))
                    except subprocess.TimeoutExpired: row['status']='TIMEOUT'
                    rows.append(row)
                    if row['status']=='OK': lengths.add(row['lcs'])
                    else: break
        assert len(lengths)==1,(d['id'],lengths)
        print(d['id'],flush=True)
    with (ROOT/'results/resultados_experimentales.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]); w.writeheader(); w.writerows(rows)
    summary=[]
    for d in data:
        for alg in ALGORITHMS:
            r=[z for z in rows if z['dataset']==d['id'] and z['algorithm']==alg]
            c=[z['cpu_ns']/1e6 for z in r if z['status']=='OK' and z['mode']=='cpu']; m=[z['peak_bytes']/1024 for z in r if z['status']=='OK' and z['mode']=='memory']
            summary.append(dict(dataset=d['id'],kind=d['kind'],n=len(d['x']),algorithm=alg,cpu_ms=statistics.median(c) if c else '',peak_kib=statistics.median(m) if m else '',cpu_reps=len(c),memory_reps=len(m),cpu_status=','.join(sorted({z['status'] for z in r if z['mode']=='cpu'})),memory_status=','.join(sorted({z['status'] for z in r if z['mode']=='memory'})),lcs=next((z['lcs'] for z in r if z['status']=='OK'),'')))
    with (ROOT/'results/resumen_experimental.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=summary[0]); w.writeheader(); w.writerows(summary)
    (ROOT/'results/environment.txt').write_text(f'Python {sys.version}\n{platform.platform()}\n{platform.machine()}\nFecha (reloj del entorno): {time.strftime("%Y-%m-%d")}\nSemilla 42; alfabeto ABCD; repeticiones {reps}; límite uniforme {limit}s.\n',encoding='utf8')
if __name__=='__main__' and sys.argv[-1]=='worker': worker()
