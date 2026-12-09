import pandas as pd
import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Hola mundo de Isaac", page_icon="👋")
st.title("Hola mundo de Isaac")

# 1. Saludo personalizado
st.header("1. Saludo")
nombre = st.text_input("Escribe tu nombre:")
if nombre:
    st.success(f"¡Hola, {nombre}! Bienvenido a mi primera app de Streamlit.")

# 2. Control deslizante que modifica una gráfica de barras
st.header("2. Gráfica de barras")
factor = st.slider("Multiplicador", min_value=1, max_value=10, value=3)
datos = pd.DataFrame(
    {"Ventas": [5, 8, 3, 6, 4]},
    index=["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"],
)
st.bar_chart(datos * factor)

# 3. Mapa con un punto en Plaza Galerías, Mérida, Yucatán
st.header("3. Mapa")
ubicacion = pd.DataFrame({"lat": [21.0217], "lon": [-89.6168]})
st.map(ubicacion, zoom=14)
st.caption("Plaza Galerías, Mérida, Yucatán")

# 4. Botón que lanza globos
st.header("4. Celebración")
if st.button("¡Lanzar globos! 🎈"):
    st.balloons()

# 5. Datos curiosos de Yucatán
st.header("5. Datos curiosos de Yucatán")
datos_curiosos = [
    "🦖 En la costa de Yucatán está el cráter de Chicxulub, que dejó hace "
    "unos 66 millones de años el asteroide relacionado con la extinción "
    "de los dinosaurios.",
    "💧 Yucatán casi no tiene ríos en la superficie: el agua corre bajo "
    "tierra y aflora en miles de cenotes.",
    "🏛️ Chichén Itzá fue elegida en 2007 como una de las Nuevas Siete "
    "Maravillas del Mundo.",
]
for dato in datos_curiosos:
    st.markdown(f"- {dato}")
