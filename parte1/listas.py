
# INVENTARIO Y VENTAS DE LA TIENDA


# Listas de productos
productos = [
    "Arroz", "Azúcar", "Leche", "Huevos", "Pan",
    "Aceite", "Café", "Sal", "Galletas", "Jabón"
]

precios = [
    3500, 2800, 4200, 600, 500,
    9000, 7500, 1200, 3000, 2500
]

ventas = [
    120, 95, 80, 200, 150,
    60, 40, 110, 90, 70
]

# Mostrar información de los productos
print("INVENTARIO Y VENTAS DE LA TIENDA\n")

for i in range(len(productos)):
    print("Producto:", productos[i])
    print("Precio: $", precios[i])
    print("Cantidad vendida:", ventas[i])
    print("-" * 30)

# Calcular y mostrar el dinero generado por cada producto
print("\nINGRESOS GENERADOS POR PRODUCTO\n")

total_general = 0

for i in range(len(productos)):
    ingreso = precios[i] * ventas[i]
    total_general += ingreso

    print("Producto:", productos[i])
    print("Ingreso total: $", ingreso)
    print("-" * 30)

# Mostrar ingreso total de la tienda
print("\nTOTAL GENERAL DE LA TIENDA: $", total_general)


