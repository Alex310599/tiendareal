import streamlit as st
from core.sort import PriceLowToHigh, PriceHighToLow


def show_sidebar(cart, products):
    """
    Muestra el sidebar con carrito, filtros por categoría, búsqueda y ordenamiento.
    Devuelve la lista de productos filtrados y ordenados.
    """

    # Título de la sección de carrito
    st.sidebar.header("🛒 Carrito")

    # Si hay productos en el carrito, los muestra
    if cart.items:
        for item in cart.items:
            st.sidebar.write(f"- {item['title']} | 💲 {item['price']}")
        total = round(cart.total(), 2)  # Calcula total del carrito
        st.sidebar.markdown(f"# Total: 💲 {total}")
        

        # Botón de pago: abre un link externo (PayPal sandbox)
        payment_url = "https://www.sandbox.paypal.com/signin"
        st.sidebar.markdown(
            f"""
            <a href="{payment_url}" target="_blank">
                <button style="
                    width:100%;
                    padding:10px;
                    background-color:#4CAF50;
                    color:white;
                    border:none;
                    border-radius:5px;
                    font-size:16px;
                    cursor:pointer;">
                    💳 Pagar ahora
                </button>
            </a>
            """,
            unsafe_allow_html=True,
        )

    else:
        # Si el carrito está vacío, muestra mensaje
        st.sidebar.write("Carrito vacío")

    # Línea divisoria
    st.sidebar.markdown("---")
    st.sidebar.subheader("🔎 Filtros y búsqueda")

    # -----------------------------
    # Filtrado por categoría
    # -----------------------------
    # Extrae todas las categorías únicas de los productos
    categories = list(set([p["category"] for p in products]))
    # Multiselect para elegir las categorías a mostrar
    selected_categories = st.sidebar.multiselect(
        "Categorías:", categories, default=categories
    )

    # -----------------------------
    # Búsqueda por título
    # -----------------------------
    search_text = st.sidebar.text_input("Buscar productos...")

    # -----------------------------
    # Ordenamiento de productos
    # -----------------------------
    sort_option = st.sidebar.radio(
        "Ordenar por:", ["Precio bajo-alto", "Precio alto-bajo"]
    )
    # Selecciona la estrategia de ordenamiento
    strategy = (
        PriceLowToHigh() if sort_option == "Precio bajo-alto" else PriceHighToLow()
    )

    # -----------------------------
    # Aplicar filtros y búsqueda
    # -----------------------------
    filtered = [
        p
        for p in products
        if (p["category"] in selected_categories)
        and (search_text.lower() in p["title"].lower())
    ]

    # -----------------------------
    # Aplicar ordenamiento
    # -----------------------------
    filtered = strategy.sort(filtered)

    # Devuelve productos filtrados y ordenados
    return filtered
