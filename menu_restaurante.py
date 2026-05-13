# Programa: Menú del Restaurante
# Autor: Juan David Herrera Giraldo
# Curso: Fundamentos de Programación - Fase 5 Evaluación Final POA (UNAD)
# Descripción: Aplica un descuento del 15% a los productos de una categoría específica
#              cuyo precio base sea mayor al umbral ingresado por el usuario.

# Lista de productos [nombre, categoría, precio base]
menu = [
    ["Hamburguesa", "Comida Rápida", 12.00],
    ["Pizza", "Comida Rápida", 15.00],
    ["Ensalada", "Saludable", 8.00],
    ["Sopa", "Entrada", 6.00],
    ["Filete de Res", "Plato Fuerte", 25.00],
    ["Jugo Natural", "Bebida", 5.00]
]

# Solicitar datos al usuario
categoria_objetivo = input("Ingrese la categoría objetivo: ").strip()
umbral_precio = float(input("Ingrese el umbral de precio: "))

# Inicializar contador
contador_descuento = 0

print("\nMenú con promoción:\n")

# Recorrer el menú y aplicar descuento
for producto in menu:
    nombre, categoria, precio_base = producto

    # Verificar condición
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral_precio:
        precio_final = precio_base * 0.85  # Aplicar 15% de descuento
        contador_descuento += 1
    else:
        precio_final = precio_base  # Sin descuento

    # Mostrar resultados
    print(f"{nombre} ({categoria}) - Base: ${precio_base:.2f} | Final: ${precio_final:.2f}")

# Mostrar total de productos con descuento
print(f"\nProductos con descuento aplicado: {contador_descuento}")
