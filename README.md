# Fase 5 – Evaluación Final POA · Problema 2

Curso **Fundamentos de Programación (213022)** – UNAD.

## Problema

Un restaurante gestiona su menú en una matriz con el formato
`[Nombre del producto, Categoría, Precio base]`. El programa aplica un **15 % de descuento**
a los productos que pertenecen a una **categoría objetivo** y cuyo **precio base es mayor a un umbral**.
Los demás productos mantienen su precio base.

## Ejecución

Requiere Python 3.8 o superior.

```bash
python restaurante_promocion.py
```

Opciones del menú:

1. Ver reporte de precios (nombre, precio base y precio final de cada producto)
2. Cambiar la categoría objetivo
3. Cambiar el umbral de precio
4. Salir

Valores iniciales: categoría objetivo **Plato fuerte**, umbral **$25.000**.

## Estructura de la solución

| Función | Descripción |
|---|---|
| `calcular_precio_final()` | Aplica el 15 % si se cumplen ambas condiciones; si no, retorna el precio base. |
| `mostrar_reporte()` | Recorre la matriz e imprime el reporte de precios. |
| `obtener_categorias()` | Obtiene las categorías sin repetir. |
| `pedir_categoria()` / `pedir_umbral()` | Leen y validan los datos del usuario. |
| `main()` | Menú principal del programa. |
