import time
import numpy as np

def procesar_notas_array(notas):
    inicio = time.time()

    notas = np.where(notas < 3.0, np.minimum(notas + 0.5, 5.0), notas)

    promedio = np.mean(notas)
    maxima = np.max(notas)
    minima = np.min(notas)

    fin = time.time()

    return {
        "promedio": promedio,
        "maxima": maxima,
        "minima": minima,
        "tiempo": fin - inicio
    }
