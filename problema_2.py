# Problema 2 - Promociones en menú de restaurante

def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    """
    Aplica 15% de descuento si el producto cumple:
    - Categoría es igual a categoria_objetivo
    - Precio base > umbral_precio
    """
    nombre, categoria, precio_base = producto
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base * 0.85  # 15% descuento
        return precio_final
    else:
        return precio_base

def main():
    # Datos iniciales: matriz de productos
    menu = [
        ["Bandeja paisa", "Plato fuerte", 35000],
        ["Ensalada", "Entrada", 12000],
        ["Postre tres leches", "Postre", 15000],
        ["Lomo saltado", "Plato fuerte", 42000],
        ["Jugo natural", "Bebida", 8000],
        ["Pizza", "Plato fuerte", 29000]
    ]
    
    categoria_objetivo = "Plato fuerte"
    umbral_precio = 30000
    
    print("=== MENU RESTAURANTE LA BENDICION DE DIOS ===\n")
    print(f"Promoción: 15% de descuento en {categoria_objetivo} con precio mayor a ${umbral_precio}\n")
    
    for producto in menu:
        nombre, categoria, precio_base = producto
        precio_final = calcular_precio_final(producto, categoria_objetivo, umbral_precio)
        print(f"Producto: {nombre}")
        print(f"Categoría: {categoria}")
        print(f"Precio base: ${precio_base}")
        print(f"Precio final: ${precio_final:.2f}")
        print("-" * 30)

# Ejecutar el programa
if __name__ == "__main__":
    main()