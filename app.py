import streamlit as st
from core.api import APIClient
from core.cart import Cart
from ui.layout import setup_page
from ui.catalog import show_catalog
from ui.sidebar import show_sidebar
from ui.login import show_login

# -----------------------------
# Configuración de la página
# -----------------------------
setup_page()  # Título, icono, layout

# -----------------------------
# Inicializar carrito en session_state
# -----------------------------
if "cart" not in st.session_state:
    st.session_state.cart = Cart()
cart = st.session_state.cart  # Acceso rápido al carrito

# -----------------------------
# Inicializar productos en session_state
# -----------------------------
if "products" not in st.session_state:
    client = APIClient()  # Cliente para consumir la FakeStoreAPI
    st.session_state.products = client.get_products()
products = st.session_state.products  # Lista de productos

# -----------------------------
# Manejo de login
# -----------------------------
if "user" not in st.session_state:
    # Si no hay usuario logueado, mostrar formulario de login
    show_login()
else:
    # Mostrar usuario logueado en la parte superior
    st.write(f"👤 Usuario: {st.session_state.user['username']}")

    # -----------------------------
    # Sidebar: filtros y carrito
    # -----------------------------
    filtered_products = show_sidebar(cart, products)

    # -----------------------------
    # Mostrar catálogo de productos
    # -----------------------------
    show_catalog(filtered_products, cart)
