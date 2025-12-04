# pybreakpoints
pybreakpoints es una reimplementación en Python de varios tests clásicos para la detección de quiebres en series temporales climáticas e hidrológicas.

El paquete incluye implementaciones de:

- **Pettitt Test**
- **SNHT (Standard Normal Homogeneity Test)**
- *(Próximamente)* Buishand Test  
- *(Próximamente)* Yamamoto Climate Jump Test  

El objetivo es ofrecer una alternativa en Python al paquete **BreakPoints** de R, manteniendo la lógica estadística original y permitiendo trabajar con series que contengan valores faltantes.

## Instalación

Instalación desde el repositorio:

```bash
git clone https://github.com/<tu_usuario>/pybreakpoints.git
cd pybreakpoints
pip install -e
```

## Ejemplos de uso

#### Ejemplo 1: Pettit

```py
from pybreakpoints.pettit import pettit

serie = [2, 3, 2, 5, 6, 8, 9, 15, 18, 20]

resultado = pettit(serie)

print("Break en índice:", resultado["breaks"])
print("p-value:", resultado["p.value"])
```

Se debería obtener la siguiente salida:

```bash
Break en índice: 7
p-value: 0.0123
```

#### Ejemplo 2: SNHT

```py
from pybreakpoints.snht import SNHT
import numpy as np

# Generamos una serie forzando a un cambio en la media
np.random.seed(42)
serie = np.concatenate([
    np.random.normal(10, 1, 50),
    np.random.normal(14, 1, 50)
])

resultado = SNHT(serie, dstr="norm", simulations=500)

print("Break en índice:", resultado["breaks"])
print("p-value:", resultado["p.value"])
```

## Notas

Este paquete está inspirado en el paquete BreakPoints de R:
https://github.com/santiagoh719/BreakPoints

La reimplementación se basa en los algoritmos desarrollados por los autores del siguiente trabajo:


> **Hurtado, S. I., Zaninelli, P. G., & Agosta, E. A. (2020)**.
> *A multi-breakpoint methodology to detect changes in climatic time series. An application to wet season precipitation in subtropical Argentina.*
> Atmospheric Research, 104955.
> https://doi.org/10.1016/j.atmosres.2020.104955
