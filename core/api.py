"""Módulo APIClient para consumir FakeStoreAPI."""

import requests


class APIClient:
    """Cliente para interactuar con FakeStoreAPI.

    Attributes:
        BASE_URL (str): URL base de la API.
    """

    BASE_URL = "https://fakestoreapi.com"

    def get_products(self):
        """Obtiene todos los productos de FakeStoreAPI.

        Realiza una petición GET al endpoint `/products` y devuelve
        una lista de diccionarios con la información de cada producto.
        Cada producto contiene los campos:
        - id (int): Identificador único.
        - title (str): Nombre o título del producto.
        - price (float): Precio del producto.
        - description (str): Descripción detallada.
        - category (str): Categoría a la que pertenece.
        - image (str): URL de la imagen del producto.

        Returns:
            list[dict]: Lista de productos obtenidos de la API.
            Si ocurre un error, devuelve una lista vacía.
        """
        try:
            # Petición HTTP GET al endpoint de productos
            response = requests.get(f"{self.BASE_URL}/products")

            # Genera excepción si ocurre error de status (404, 500, etc.)
            response.raise_for_status()

            # Convierte la respuesta JSON en lista de diccionarios (Python)
            return response.json()

        except requests.exceptions.RequestException as error:
            # Manejo de errores de red, timeouts o fallos de conexión
            print("❌ Error al conectar con la API:", error)
            return []
