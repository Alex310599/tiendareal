import streamlit as st
from core.auth import Auth


def show_login():
    """Muestra el formulario de inicio de sesión para el usuario."""

    # Título de la sección de login
    st.subheader("🔑 Iniciar Sesión")

    # Campo de texto para el nombre de usuario
    username = st.text_input("Usuario")

    # Campo de texto para la contraseña (oculta los caracteres)
    password = st.text_input("Contraseña", type="password")

    # Botón para intentar iniciar sesión
    if st.button("Ingresar"):
        # Crear instancia de Auth
        auth = Auth()
        # Llama al método login de Auth para validar credenciales
        user = auth.login(username, password)

        if user:
            # Si las credenciales son correctas, guarda el usuario en session_state
            st.session_state.user = user
            st.success(f"Bienvenido {user['username']}!")
        else:
            # Si las credenciales son incorrectas, muestra mensaje de error
            st.error("Usuario o contraseña incorrectos")
