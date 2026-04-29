"""Módulo Auth para manejo de autenticación con FakeStoreAPI."""

import requests


class Auth:
    """Clase para autenticación de usuarios en FakeStoreAPI."""

    def __init__(self, base_url="https://fakestoreapi.com"):
        """
        Inicializa la clase Auth con la URL base de la API.

        Args:
            base_url (str): URL base de la API (por defecto "https://fakestoreapi.com")
        """
        self.base_url = base_url

    def login(self, username, password):
        """
        Verifica credenciales de un usuario contra FakeStoreAPI.

        Args:
            username (str): Nombre de usuario.
            password (str): Contraseña del usuario.

        Returns:
            dict or None: Diccionario con datos del usuario si las credenciales
            son correctas, o None si no coinciden o hay error.
        """
        try:
            # Solicitar lista de usuarios desde la API
            response = requests.get(f"{self.base_url}/users")
            response.raise_for_status()
            users = response.json()

            # Buscar usuario que coincida con username y password
            for user in users:
                if (
                    user.get("username") == username
                    and user.get("password") == password
                ):
                    return user

            return None  # No se encontró usuario válido

        except requests.exceptions.RequestException as error:
            # Manejo de errores de conexión, timeout, etc.
            print("❌ Error al conectar con la API:", error)
            return None
