"""Módulo SortStrategy: estrategias de ordenamiento para productos."""


class SortStrategy:
    """Interfaz para las estrategias de ordenamiento de productos."""

    def sort(self, items):
        """Ordena una lista de productos.

        Args:
            items: Lista de productos en formato diccionario.

        Returns:
            list: Lista de productos ordenados.
        """
        raise NotImplementedError("Debes implementar el método sort().")


class PriceLowToHigh(SortStrategy):
    """Estrategia: ordena productos por precio ascendente."""

    def sort(self, items):
        """Ordena los productos de menor a mayor precio.

        Args:
            items: Lista de productos en formato diccionario.

        Returns:
            list: Lista de productos ordenados.
        """
        return sorted(items, key=lambda x: x["price"])


class PriceHighToLow(SortStrategy):
    """Estrategia: ordena productos por precio descendente."""

    def sort(self, items):
        """Ordena los productos de mayor a menor precio.

        Args:
            items: Lista de productos en formato diccionario.

        Returns:
            list: Lista de productos ordenados.
        """
        return sorted(items, key=lambda x: x["price"], reverse=True)
