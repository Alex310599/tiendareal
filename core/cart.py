class Cart:
    """Clase que representa un carrito de compras."""

    def __init__(self):
        # Inicializa el carrito como una lista vacía de productos
        self.items = []

    def add_item(self, product):
        """Agrega un producto al carrito.

        Args:
            product (dict): Producto en formato diccionario con al menos
            las claves 'id', 'title' y 'price'.
        """
        self.items.append(product)

    def total(self):
        """Calcula el total de todos los productos en el carrito.

        Returns:
            float: Suma de los precios de los productos.
        """
        return sum(item["price"] for item in self.items)
