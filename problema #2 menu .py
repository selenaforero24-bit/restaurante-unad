# =============================================================
# Fundamentos de Programación - Fase 5
# Problema 2: Gestión de precios con promociones - Menú Restaurante
# =============================================================

# --- DATOS INICIALES ---
# Matriz con formato: [Nombre del Producto, Categoría, Precio Base]
menu = [
    ["Pizza Margarita",      "Pizza",    32000],
    ["Pizza Hawaiana",       "Pizza",    38000],
    ["Hamburguesa Clásica",  "Burger",   25000],
    ["Hamburguesa BBQ",      "Burger",   29000],
    ["Limonada Natural",     "Bebida",    8000],
    ["Jugo de Naranja",      "Bebida",    9500],
    ["Ensalada César",       "Ensalada", 18000],
]

# --- CONFIGURACIÓN DE LA PROMOCIÓN ---
CATEGORIA_OBJETIVO = "Burger"   # Categoría a la que aplica el descuento
UMBRAL_PRECIO      = 20000      # Precio mínimo para que aplique el descuento
DESCUENTO          = 0.15       # 15% de descuento

# --- MÓDULO (FUNCIÓN) ---
def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de un producto recibiendo el registro completo.
    Aplica 15% de descuento si cumple la categoría objetivo Y supera el umbral.
    """
    categoria = producto[1]
    precio_base = producto[2]
    
    # Validación lógica normalizada en minúsculas para evitar fallos de digitación
    if categoria.strip().lower() == categoria_objetivo.strip().lower() and precio_base > umbral_precio:
        precio_final = precio_base * (1 - DESCUENTO)
    else:
        # AQUÍ SE CORRIGIÓ: Se removió la etiqueta de cita de texto anterior
        precio_final = precio_base
        
    return precio_final

# --- SALIDA DEL PROGRAMA ---
def generar_informe_menu():
    print("=================================================================")
    print("        MENÚ RESTAURANTE - PROMOCIÓN APLICADA")
    print("=================================================================")
    print(f"  Promoción: 15% de descuento en '{CATEGORIA_OBJETIVO}'")
    print(f"  Condición: Precio base mayor a ${UMBRAL_PRECIO:,}")
    print("=================================================================")
    print(f"{'Producto':<22} | {'Categoría':<10} | {'Precio Base':>11} | {'Precio Final':>13}")
    print("-" * 65)

    for producto in menu:
        nombre      = producto[0]
        categoria   = producto[1]
        precio_base = producto[2]

        # Se envía el elemento 'producto' completo (la fila de la matriz) al módulo
        precio_final = calcular_precio_final(producto, CATEGORIA_OBJETIVO, UMBRAL_PRECIO)

        # Indicar si se aplicó descuento
        if precio_final < precio_base:
            etiqueta = " ✓ DESCUENTO"
        else:
            etiqueta = ""

        print(f"{nombre:<22} | {categoria:<10} | ${precio_base:>10,} | ${precio_final:>13,.0f}{etiqueta}")

    print("=================================================================")
    print("  ✓ = Promoción del 15% aplicada de manera exitosa.")
    print("=================================================================")

# Ejecución del programa principal
if __name__ == "__main__":
    generar_informe_menu()
