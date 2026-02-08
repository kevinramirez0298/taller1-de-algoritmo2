import time
import random

# -------------------------------
# FUNCIÓN PARA PROCESAR NOTAS
# -------------------------------
def procesar_notas_lista(notas):
    """
    Función que procesa una lista de notas de estudiantes.
    Si la nota es menor a 3.0, se suma 0.5 sin superar 5.0.
    Devuelve un diccionario con promedio, nota máxima, nota mínima y tiempo de ejecución.
    """
    
    # Guardamos el tiempo de inicio para medir rendimiento
    inicio = time.time()

    # Recorrer la lista de notas y aplicar la regla:
    # si la nota es menor a 3.0, se incrementa en 0.5
    for i in range(len(notas)):
        if notas[i] < 3.0:
            # No permitir que la nota supere 5.0
            notas[i] = min(notas[i] + 0.5, 5.0)

    # Calcular promedio, nota máxima y mínima usando funciones de Python
    promedio = sum(notas) / len(notas)
    maxima = max(notas)
    minima = min(notas)

    # Guardamos el tiempo de fin
    fin = time.time()

    # Devolvemos los resultados en un diccionario
    return {
        "promedio": promedio,
        "maxima": maxima,
        "minima": minima,
        "tiempo": fin - inicio
    }

# -------------------------------
# EJECUCIÓN PRINCIPAL
# -------------------------------
if __name__ == "__main__":

    # Cantidad de notas a generar
    n = 100000

    # Crear lista de notas aleatorias entre 0 y 5
    notas_lista = [random.uniform(0, 5) for _ in range(n)]

    # Llamar a la función que procesa las notas
    resultado = procesar_notas_lista(notas_lista)

    # Imprimir resultados con formato, redondeando los decimales
    print("Resultados del procesamiento (Lista de Python):")
    print(f"Promedio: {resultado['promedio']:.2f}")  # Promedio de todas las notas
    print(f"Nota máxima: {resultado['maxima']:.2f}") # Nota más alta
    print(f"Nota mínima: {resultado['minima']:.2f}") # Nota más baja
    print(f"Tiempo de ejecución: {resultado['tiempo']:.6f} segundos") # Tiempo que tardó el procesamiento
