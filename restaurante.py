# ==========================================
# FASE 5 - EVALUACIÓN FINAL POA
# Problema 2: Promoción en menú de restaurante
# ==========================================

# Matriz de productos
productos = [
    ["Hamburguesa Especial", "Comida Rapida", 25000],
    ["Pizza Familiar", "Comida Rapida", 45000],
    ["Limonada Natural", "Bebidas", 8000],
    ["Jugo de Mora", "Bebidas", 12000],
    ["Lasaña", "Platos Fuertes", 30000],
    ["Pasta Alfredo", "Platos Fuertes", 28000]
]

# Categoría a la que se aplicará la promoción
categoria_objetivo = "Comida Rapida"

# Precio mínimo para aplicar descuento
umbral_precio = 20000

# Función para calcular el precio final
def calcular_precio_final(categoria, precio):
    if categoria == categoria_objetivo and precio > umbral_precio:
        descuento = precio * 0.15
        return precio - descuento
    else:
        return precio


# Mostrar resultados
print("PROMOCIÓN DEL RESTAURANTE")
print("-" * 60)

for producto in productos:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio base: $", precio_base)
    print("Precio final: $", round(precio_final, 2))
    print("-" * 60)
    