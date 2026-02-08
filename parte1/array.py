import numpy as np

# INVENTARIO Y VENTAS DE LA TIENDA (NUMPY)
# 25 PRODUCTOS CON NOMBRES


# Nombres de los productos
productos = [
    "Arroz", "Azúcar", "Leche", "Huevos", "Pan",
    "Aceite", "Café", "Sal", "Galletas", "Jabón",
    "Papel Higiénico", "Detergente", "Atún", "Pasta", "Harina",
    "Mantequilla", "Queso", "Yogur", "Cereal", "Chocolate",
    "Refresco", "Agua", "Jugo", "Avena", "Arvejas"
]

# Precios de los productos
precios = np.array([
    3500, 2800, 4200, 600, 500,
    9000, 7500, 1200, 3000, 2500,
    1800, 2200, 1600, 4100, 5300,
    2750, 6400, 7100, 3900, 4500,
    3200, 2800, 6000, 1500, 4800
])

# Cantidad vendida de cada producto
ventas = np.array([
    120, 95, 80, 200, 150,
    60, 40, 110, 90, 70,
    130, 85, 140, 55, 65,
    100, 45, 30, 75, 60,
    125, 90, 35, 160, 50
])

# CÁLCULO VECTORIAL DE INGRESOS

ingresos = precios * ventas
total_general = ingresos.sum()

# Mostrar resultados
print("INGRESOS GENERADOS POR PRODUCTO (NumPy)\n")

for i in range(len(productos)):
    print("Producto:", productos[i])
    print("Precio: $", precios[i])
    print("Cantidad vendida:", ventas[i])
    print("Ingreso total: $", ingresos[i])
    print("-" * 40)

print("\nTOTAL GENERAL DE LA TIENDA: $", total_general)
