import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def charts():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    rows=list(csv.DictReader((ROOT/'results/resumen_experimental.csv').open()))
    for key,label,name in [('cpu_ms','CPU (ms)','comparacion_tiempo_cpu'),('peak_kib','Pico rastreado (KiB)','comparacion_memoria')]:
        fig,ax=plt.subplots(figsize=(7,3.3))
        for alg in 'ABC':
            r=[z for z in rows if z['kind']=='random' and z['algorithm']==alg]
            ax.plot([int(z['n']) for z in r],[float(z[key]) if z[key] else float('nan') for z in r],marker='o',label=alg)
        ax.set(xscale='log',yscale='log',xlabel='Longitud de cada cadena',ylabel=label,title='Serie aleatoria: ejecuciones completadas')
        ax.legend(); ax.grid(alpha=.2); fig.tight_layout(); fig.savefig(ROOT/f'figures/{name}.png',dpi=180); plt.close(fig)
if __name__=='__main__': charts()
