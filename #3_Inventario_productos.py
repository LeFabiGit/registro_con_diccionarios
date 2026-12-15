"""Inventario de productos
Representa un inventario usando un diccionario anidado por código de producto
y calcula el valor total, el producto más caro, el más barato y los de stock bajo.
"""

inventario = {
    "P01": {"nombre": "Mouse", "precio": 250.0, "stock": 10},
    "P02": {"nombre": "Teclado", "precio": 550.0, "stock": 3},
    "P03": {"nombre": "Monitor", "precio": 3200.0, "stock": 2},
    "P04": {"nombre": "Cable HDMI", "precio": 120.0, "stock": 15},
    "P05": {"nombre": "Audífonos", "precio": 480.0, "stock": 4},
}

valor_total = 0

# Tomamos el primer producto como referencia inicial para caro y barato
codigos = list(inventario.keys())
mas_caro = inventario[codigos[0]]
mas_barato = inventario[codigos[0]]

print("--- Análisis del Inventario ---")

for codigo, datos in inventario.items():
  # 1. Sumamos al valor total (precio * stock)
  valor_total = valor_total + (datos["precio"] * datos["stock"])

  # 2. Comparamos para encontrar el más caro y el más barato
  if datos["precio"] > mas_caro["precio"]:
    mas_caro = datos
  if datos["precio"] < mas_barato["precio"]:
    mas_barato = datos

print(f"Valor total del inventario: ${valor_total}")
print(f"Producto más caro: {mas_caro['nombre']} (${mas_caro['precio']})")
print(
    f"Producto más barato: {mas_barato['nombre']} (${mas_barato['precio']})"
)

# 3. Mostramos productos con stock bajo (menos de 5)
print("\nProductos con stock bajo (menos de 5 unidades):")
for codigo, datos in inventario.items():
  if datos["stock"] < 5:
    print(f"- {datos['nombre']} (Código: {codigo}, Stock: {datos['stock']})")