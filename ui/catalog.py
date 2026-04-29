import streamlit as st


def show_catalog(products, cart):
    # Verifica que se hayan cargado productos
    if products:
        # Crea 3 columnas para mostrar los productos en grid
        cols = st.columns(3)

        # Itera sobre todos los productos
        for idx, product in enumerate(products):
            # Asigna cada producto a una columna usando el módulo 3
            with cols[idx % 3]:
                # Muestra la imagen del producto
                st.image(product["image"], width=150)

                # Muestra el título del producto
                st.caption(product["title"])

                # Muestra el precio del producto
                # Usando Markdown con tamaño más grande
                st.markdown(f"## 💲 {product['price']}")


                # Botón para agregar el producto al carrito
                # La key es única por producto para evitar conflictos en Streamlit
                if st.button("Agregar al carrito", key=f"add_{product['id']}"):
                    cart.add_item(product)  # Agrega el producto al carrito
    else:
        # Mensaje de error si no se pudieron cargar los productos
        st.error("No se pudieron cargar los productos")
