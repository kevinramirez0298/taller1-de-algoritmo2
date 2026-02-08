import numpy as np
import random
from array_notas import procesar_notas_array

def main():
    n = 100000
    notas_array = np.array([random.uniform(0, 5) for _ in range(n)])

    resultado = procesar_notas_array(notas_array)

    print("Resultados del procesamiento (NumPy):")
    print(f"Promedio: {resultado['promedio']:.2f}")
    print(f"Nota máxima: {resultado['maxima']:.2f}")
    print(f"Nota mínima: {resultado['minima']:.2f}")
    print(f"Tiempo de ejecución: {resultado['tiempo']:.6f} segundos")

if __name__ == "__main__":
    main()

