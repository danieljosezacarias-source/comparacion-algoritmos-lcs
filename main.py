import argparse,unittest
from experiments.benchmark import run
from experiments.generate_charts import charts
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--mode',choices=['all','test','benchmark','charts'],default='all'); p.add_argument('--timeout',type=float,default=5); p.add_argument('--reps',type=int,default=3); a=p.parse_args()
    if a.timeout<=0 or a.reps<1: p.error('Parámetros positivos requeridos')
    if a.mode in ('all','test'):
        result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.discover('tests'))
        if not result.wasSuccessful(): raise SystemExit(1)
    if a.mode in ('all','benchmark'): run(a.timeout,a.reps)
    if a.mode in ('all','charts'):
        try: charts()
        except ImportError: print('Instala matplotlib para generar gráficas; CSV disponible.')
