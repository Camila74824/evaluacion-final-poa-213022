# ==========================================
# Curso: Fundamentos de Programación - UNAD
# Fase 5: Evaluación Final POA
# Problema 3: Inventario y reabastecimiento de artículos
# ==========================================

INVENTARIO = [
    ["ART-01", "Cable UTP Cat6", 12, 25],
    ["ART-02", "Conector RJ45", 80, 50],
    ["ART-03", "Fuente de poder 500W", 4, 10],
    ["ART-04", "Memoria RAM DDR4 8GB", 15, 15],
    ["ART-05", "Disco SSD 480GB", 3, 8],
]


def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    """Calcula la cantidad exacta a pedir si el stock actual es menor al mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_reabastecimiento(matriz_inventario: list) -> None:
    """Muestra el nombre de cada artículo y la cantidad exacta a solicitar."""
    for articulo in matriz_inventario:
        _codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"Artículo: {nombre} | Cantidad a pedir: {cantidad_pedir}")


if __name__ == "__main__":
    mostrar_reabastecimiento(INVENTARIO)