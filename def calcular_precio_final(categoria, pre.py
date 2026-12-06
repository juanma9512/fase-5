def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de un producto aplicando un 15% de descuento
    si pertenece a la categoría objetivo y supera el umbral de precio.
    """
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
        
    return precio_final


def generar_reporte_menu(menu, categoria_objetivo, umbral_precio):
    """
    Recorre la matriz del menú y muestra el informe de precios.
    """
    print("=" * 65)
    print("REPORTE DE PROMOCIONES DEL MENÚ")
    print(f"Regla: 15% DCTO en '{categoria_objetivo}' mayores a ${umbral_precio:,.0f}")
    print("=" * 65)
    print(f"{'PRODUCTO':<25} | {'PRECIO BASE':<15} | {'PRECIO FINAL':<15}")
    print("-" * 65)

    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(
            categoria, precio_base, categoria_objetivo, umbral_precio
        )

        print(f"{nombre:<25} | ${precio_base:>13,.0f} | ${precio_final:>13,.0f}")
    print("=" * 65)


# --- BLOQUE PRINCIPAL ---
if __name__ == "__main__":
    # Matriz con al menos 6 productos de diferentes categorías:
    # Formato: [Nombre del producto, Categoría, Precio base]
    menu_restaurante = [
        ["Bandeja Paisa", "Platos Fuertes", 32000],
        ["Ajiaco Santafereño", "Platos Fuertes", 24000],
        ["Churrasco Argentino", "Platos Fuertes", 38000],
        ["Empanadas x4", "Entradas", 12000],
        ["Limonada de Coco", "Bebidas", 9500],
        ["Tiramisú", "Postres", 15000],
        ["Salmón a la Plancha", "Platos Fuertes", 40000]
    ]

    # Parámetros de la promoción
    CATEGORIA_PROMO = "Platos Fuertes"
    UMBRAL_MINIMO = 25000

    # Ejecución
    generar_reporte_menu(menu_restaurante, CATEGORIA_PROMO, UMBRAL_MINIMO)