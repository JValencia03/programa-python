# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 2: Promoción en el menú de un restaurante

Descripción:
    El menú del restaurante se guarda en una matriz donde cada fila tiene
    el formato [Nombre del producto, Categoría, Precio base].
    El programa aplica un 15 % de descuento a los productos que pertenecen
    a la categoría objetivo y cuyo precio base supera el umbral definido.
    Los demás productos conservan su precio base.
"""

# ---------------------------------------------------------------------------
# Constantes de la promoción
# ---------------------------------------------------------------------------
PORCENTAJE_DESCUENTO = 0.15      # 15 % de descuento

# Posiciones (columnas) de cada dato dentro de una fila de la matriz
COL_NOMBRE = 0
COL_CATEGORIA = 1
COL_PRECIO = 2

# ---------------------------------------------------------------------------
# Datos iniciales: matriz del menú (8 productos, 4 categorías)
# Formato de cada fila: [Nombre del producto, Categoría, Precio base]
# ---------------------------------------------------------------------------
menu = [
    ["Bandeja paisa",        "Plato fuerte", 32000],
    ["Ajiaco santafereño",   "Plato fuerte", 28000],
    ["Arroz con pollo",      "Plato fuerte", 22000],
    ["Empanadas x3",         "Entrada",       9000],
    ["Patacones con hogao",  "Entrada",      12000],
    ["Limonada de coco",     "Bebida",        8500],
    ["Jugo natural",         "Bebida",        6000],
    ["Postre de natas",      "Postre",       11000],
]


def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    """
    Calcula el precio final de un producto.

    Aplica el 15 % de descuento solo si se cumplen las DOS condiciones:
      1. La categoría del producto es la categoría objetivo.
      2. El precio base es mayor que el umbral establecido.
    Si alguna condición no se cumple, se mantiene el precio base.

    Retorna el precio final (float).
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base - (precio_base * PORCENTAJE_DESCUENTO)
    else:
        precio_final = precio_base
    return precio_final


def formatear_pesos(valor):
    """Devuelve el valor como texto en pesos, con separador de miles."""
    return "$" + format(round(valor), ",").replace(",", ".")


def obtener_categorias(matriz):
    """Recorre la matriz y devuelve una lista con las categorías sin repetir."""
    categorias = []
    for fila in matriz:
        if fila[COL_CATEGORIA] not in categorias:
            categorias.append(fila[COL_CATEGORIA])
    return categorias


def mostrar_reporte(matriz, categoria_objetivo, umbral):
    """
    Recorre la matriz del menú y muestra, para cada producto, su nombre,
    su precio base y su precio final después de aplicar la promoción.
    """
    print()
    print("=" * 72)
    print("REPORTE DE PRECIOS CON PROMOCIÓN".center(72))
    print("=" * 72)
    print(f"Categoría objetivo: {categoria_objetivo}   |   "
          f"Umbral: mayor a {formatear_pesos(umbral)}   |   "
          f"Descuento: {int(PORCENTAJE_DESCUENTO * 100)} %")
    print("-" * 72)
    print(f"{'Producto':<24}{'Categoría':<15}{'Precio base':>12}"
          f"{'Precio final':>14}  {'Promo':<5}")
    print("-" * 72)

    productos_con_descuento = 0
    ahorro_total = 0

    for fila in matriz:
        nombre = fila[COL_NOMBRE]
        categoria = fila[COL_CATEGORIA]
        precio_base = fila[COL_PRECIO]

        precio_final = calcular_precio_final(categoria, precio_base,
                                             categoria_objetivo, umbral)

        if precio_final < precio_base:
            marca = "Sí"
            productos_con_descuento += 1
            ahorro_total += precio_base - precio_final
        else:
            marca = "No"

        print(f"{nombre:<24}{categoria:<15}{formatear_pesos(precio_base):>12}"
              f"{formatear_pesos(precio_final):>14}  {marca:<5}")

    print("-" * 72)
    print(f"Productos con descuento: {productos_con_descuento} de {len(matriz)}")
    print(f"Ahorro total para el cliente (una unidad de cada uno): "
          f"{formatear_pesos(ahorro_total)}")
    print("=" * 72)


def pedir_categoria(categorias):
    """Muestra las categorías disponibles y pide al usuario elegir una."""
    print("\nCategorías disponibles:")
    for i in range(len(categorias)):
        print(f"  {i + 1}. {categorias[i]}")

    opcion = 0
    while opcion < 1 or opcion > len(categorias):
        texto = input(f"Elija la categoría objetivo (1-{len(categorias)}): ")
        if texto.isdigit():
            opcion = int(texto)
        if opcion < 1 or opcion > len(categorias):
            print("  Opción no válida, intente de nuevo.")
    return categorias[opcion - 1]


def pedir_umbral():
    """Pide al usuario un umbral de precio entero y positivo."""
    umbral = -1
    while umbral < 0:
        texto = input("Ingrese el nuevo umbral de precio (sin puntos): ")
        if texto.isdigit():
            umbral = int(texto)
        else:
            print("  Valor no válido, ingrese solo números enteros.")
    return umbral


def main():
    """Programa principal: menú de opciones que se repite hasta salir."""
    # Valores de la promoción definidos previamente
    categoria_objetivo = "Plato fuerte"
    umbral = 25000

    categorias = obtener_categorias(menu)

    opcion = ""
    while opcion != "4":
        print("\n--- RESTAURANTE: PROMOCIÓN DEL MENÚ ---")
        print(f"Promoción actual: {categoria_objetivo}, "
              f"precio mayor a {formatear_pesos(umbral)}")
        print("1. Ver reporte de precios")
        print("2. Cambiar categoría objetivo")
        print("3. Cambiar umbral de precio")
        print("4. Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            mostrar_reporte(menu, categoria_objetivo, umbral)
        elif opcion == "2":
            categoria_objetivo = pedir_categoria(categorias)
        elif opcion == "3":
            umbral = pedir_umbral()
        elif opcion == "4":
            print("Gracias por usar el sistema. ¡Hasta pronto!")
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
