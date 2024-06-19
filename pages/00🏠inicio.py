import streamlit as st

st.markdown(
    """
    <style>
    .stApp {
        background-color: #3B5284;
        color: black;
    }
     .stMarkdown p {
        color: white;
    }
    .stMarkdown {
    color:white;
    }
    div.stButton > button {
        color: white ;
        background-color: #007BFF !important;  /* Cambia el color del fondo del botón */
        border-color: #007BFF !important;      /* Cambia el color del borde del botón */
        display: flex;
        justify-content: center;
    }
    </style>
    """,
    unsafe_allow_html=True
)
st.sidebar.markdown("### Seccion Inicio")
st.sidebar.markdown("""
   Aquí encontraras datos sobre la página, la información
   de cada sección y cómo navegar
""")
with st.container():
    st.subheader('Este juego consta de responder preguntas.La página cuenta con varias temáticas a la hora de jugar, siendo estas las siguientes:') 
    st.write('  • Lagos')
    st.write('  • Censo')
    st.write('  • Conectividad a Internet')
    st.write('  • Aeropuertos')
    st.write('  • Ciudades')

    st.write('''Todos estos poseen información únicamente de la 
             República Argentina. En el juego se le harán 5 preguntas 
             sobre la temática seleccionada, y deberá responder de una forma, 
             acorde a la dificultad elegida. Cada respuesta correcta suma 1 punto, 
             las incorrectas no suman ni restan.''')

    st.subheader('Los requisitos que se deben cumplir a la hora de jugar son los siguientes:')
    st.write('''  •	Registrarse en nuestro sistema 
             Si ya estas registrado solo debes seleccionar tu usuario''')
    st.write('''  •	Seleccionar una dificultad 
             ya estando con tu usuario seleccionado''')
    st.write('  •	Seleccionar la temática sobre la cual iniciar su partida')       

    st.subheader('¿Cómo se inicia una partida?')
    st.write('Si ya cuentas con un usuario en el sistema:')
    st.write('  1. Haz clic en la sección de Juegos') 
    st.write('''  2. Si deseas jugar con un nuevo usuario, haz click
              en Nuevo usuario. Si no, selecciona tu 
             usuario donde dice Usuario''')
    st.write('''  3. Seleccionar la temática con 
             la que quieres iniciar el juego donde dice Temática''')
    st.write('''  4. Seleccionar una de las 3 Dificultades posibles: 
             Fácil, Medio o Difícil.''')
    st.write('  5. Clickear el botón de Jugar')

    st.subheader('Funcionamiento de las Dificultades:')
    st.write('''Dependiendo de la dificultad seleccionada, 
             se le darán “Ayudas” y la cantidad de puntos al final de cada partida, 
             se calculará acorde a la dificultad.''')
    st.write('''Fácil: Para cada pregunta, se le mostraran 
             varias opciones, de las cuales 1 sola es correcta. 
             El puntaje no se verá afectado en esta dificultad.''')
    st.write('''Media: Se le mostrará el primer y ultima letra
              si la respuesta es una palabra, a su vez, 
              se mostrará la cantidad de letras que la conforman. 
              Y si es un número, se mostrará un rango de 
              valores en el cual se encuentra la respuesta. 
              Su puntaje valdrá un 1.50 mas de su valor normal.''')
    st.write('''Difícil: No se le dará ningún ayuda al usuario, 
             Se le hará ingresar una palabra u oración con la respuesta. 
             Su puntaje valdrá el doble de su valor normal. 
             Por ejemplo, si su puntaje fue 5, el valor final será 10.''')

    st.subheader('¿Que te gustaría hacer primero?')
    if st.button("Conocer datos de los lugares usados para el juego",args=(50,50)):
            st.switch_page("pages/01Datos.py")
    if st.button("Ver el ranking de los/as jugadores/as "):
            st.switch_page("pages/04Ranking.py") # acomodar link
    if st.button("Registrarte"):
            st.switch_page("pages/03Formulario_de_Registro.py")
    if st.button("Jugar"):
            st.switch_page("pages/02Juegos.py")
    if st.button("Ver estadisticas de jugadores"):
            st.switch_page("pages/05Estadisticas.py")
