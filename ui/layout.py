import streamlit as st


def setup_page():
    # Configura la página de Streamlit:
    # - page_title: título de la pestaña del navegador
    # - page_icon: ícono de la pestaña (emoji en este caso)
    # - layout: "wide" permite usar todo el ancho de la ventana
    st.set_page_config(page_title="FakeStore Cart", page_icon="🛍️", layout="wide")

    # Muestra el título principal en la página
    st.title("🛍️ FakeStore – Carrito de Compras")

    # Muestra una breve descripción de la app debajo del título
    st.write(
        "Explora productos, agrégalos al carrito y disfruta de una experiencia simple y visual."
    )
