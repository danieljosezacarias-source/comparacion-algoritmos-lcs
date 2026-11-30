# Actividad 1: comparación de algoritmos LCS

El proyecto compara tres formas de encontrar una subsecuencia común más larga: recursividad sin memoización (A), Hirschberg (B) y programación dinámica con una matriz completa (C). Las tres funciones devuelven una subsecuencia óptima, no solo su longitud. No se utilizan bibliotecas externas de LCS.

## Cómo ejecutar el proyecto

Se necesita Python 3.10 o posterior. Abre una terminal en la carpeta del proyecto y ejecuta:

```sh
python -m pip install -r requirements.txt
python main.py
```

Matplotlib solo se necesita para regenerar las gráficas. Las pruebas y las mediciones funcionan con la biblioteca estándar. En Windows puedes sustituir `python` por `py` si es necesario.

También se pueden ejecutar las partes por separado:

```sh
python main.py --mode test
python main.py --mode benchmark --timeout 5 --reps 3
python main.py --mode charts
```

## Experimentos

Cada algoritmo trabaja con las mismas cadenas. Se utiliza la semilla 42 y el alfabeto ABCD. Se hacen hasta tres repeticiones por tipo de medición y se aplica un límite de cinco segundos de reloj por subproceso, incluido su arranque. Si se supera, se registra TIMEOUT y se omiten las repeticiones restantes de ese grupo. No se asigna un tiempo de finalización ni un pico de memoria ficticio. La CPU se mide solo durante la función LCS; la memoria se mide en ejecuciones separadas. Las tablas utilizan medianas de las ejecuciones completadas.

Si vuelves a ejecutar las mediciones, los CSV se sobrescriben. Guarda una copia si necesitas conservar los resultados originales. Los tiempos dependen del equipo.

## Organización de los archivos

- `lcs/`: los tres algoritmos.
- `tests/`: pruebas automáticas y verificador por fuerza bruta.
- `datasets/inputs.json`: cadenas exactas utilizadas.
- `experiments/`: mediciones y generación de gráficas.
- `results/`: registros individuales, medianas, entorno, log y medición RSS complementaria.
- `figures/`: gráficas logarítmicas de las mediciones completadas.
- `docs/`: memoria en PDF, Word y texto, y material complementario.

## Limitaciones

Los resultados incluidos se obtuvieron en Linux con el comando `python main.py`. El sistema de subprocesos es portable, pero no se ha probado físicamente en Windows. El límite de profundidad de recursión se ajusta en cada proceso trabajador.

La medición principal de memoria usa tracemalloc, que no registra toda la memoria del proceso. En Linux se puede repetir la medición complementaria del pico RSS de B y C para R1000 con `python -m experiments.rss_linux`. Esta incluye el intérprete y no es equivalente a tracemalloc.

## Referencias

D. S. Hirschberg, Communications of the ACM 18(6), 341–343, 1975. https://doi.org/10.1145/360825.360861

Python: https://docs.python.org/3/library/time.html y https://docs.python.org/3/library/tracemalloc.html
