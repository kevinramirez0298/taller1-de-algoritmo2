# Análisis comparativo: Listas de Python vs Arrays de NumPy

## 1. Diferencias en el tiempo de ejecución y sus causas

Al ejecutar una misma operación matemática (por ejemplo, multiplicar todos los elementos por un valor) sobre un gran volumen de datos, se observa que:

* **Los arrays de NumPy ejecutan la operación significativamente más rápido** que las listas de Python.
* **Las listas presentan mayor tiempo de ejecución**, especialmente cuando el tamaño de los datos aumenta.



**Listas de Python**

* Las operaciones matemáticas suelen ejecutarse mediante bucles (`for`).
* Se realiza una iteración elemento por elemento.
* Existe una mayor sobrecarga del intérprete de Python en cada operación.

**Arrays de NumPy**

* Las operaciones son **vectorizadas**.
* Se ejecutan en código optimizado en lenguaje C.
* Se procesan múltiples elementos en una sola instrucción.
* Se reduce drásticamente la intervención del intérprete de Python.

👉 **Resultado:** NumPy aprovecha mejor el hardware disponible y reduce el tiempo total de ejecución.

---

## 2. Influencia del almacenamiento en memoria en el rendimiento

La forma en que cada estructura maneja la memoria tiene un impacto directo en el rendimiento:

### Listas de Python

* Almacenan **referencias a objetos**, no los valores directamente.
* Cada número es un objeto independiente en memoria.
* Los datos no están almacenados de forma contigua.
* Mayor consumo de memoria.
* Peor aprovechamiento de la caché del procesador.

### Arrays de NumPy

* Almacenan los datos de forma **contigua y homogénea**.
* Todos los elementos son del mismo tipo de dato (por ejemplo, `int32`, `float64`).
* Menor consumo de memoria.
* Mejor acceso secuencial a los datos.
* Mayor eficiencia en el uso de la caché del procesador.

👉 Esto permite que NumPy procese grandes volúmenes de datos de forma mucho más eficiente.

---

## 3. Elección de estructura para grandes volúmenes de datos

Si el objetivo es procesar grandes cantidades de datos numéricos con operaciones matemáticas intensivas, la mejor elección es:

### ✅ Arrays de NumPy

**Justificación técnica:**

* Mejor rendimiento computacional.
* Menor consumo de memoria.
* Soporte para operaciones vectorizadas.
* Optimización a bajo nivel (C y BLAS).
* Alta escalabilidad para análisis de datos y computación científica.

### ¿Cuándo usar listas de Python?

* Cuando los datos son heterogéneos.
* Para volúmenes pequeños de información.
* Cuando la flexibilidad es más importante que el rendimiento.

---

## Conclusión

Desde una perspectiva de **Ingeniería de Sistemas**, la elección de la estructura de datos debe basarse en criterios técnicos como eficiencia, uso de recursos y escalabilidad. Para aplicaciones que requieren alto rendimiento en cálculos numéricos, **NumPy ofrece ventajas claras sobre las listas nativas de Python**, convirtiéndose en la opción más adecuada para sistemas orientados al análisis y procesamiento intensivo de datos.

