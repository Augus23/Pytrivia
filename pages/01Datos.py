import streamlit as st
from graficos import mapas, barras, tortas, burbujas

st.markdown(
    """ 
    <style>
    .stApp {
        background-color: #5BA8A0;
        color: white;
    }
     .stMarkdown p {
        color: white;
    }
    </style>
    """, 
    unsafe_allow_html=True
)

st.sidebar.markdown("### Seccion Datos")

st.sidebar.markdown("""
   Aquí encontraras la informacion de los datos
   utilizados para el juego. Donde podrás interactuar
   con mapas, graficos y más
""")

st.header("Conociendo nuestros datos")

mapas.crear_mapas()

barras.crear_barra()
                    
tortas.crear_torta()

burbujas.crear_burbuja()
