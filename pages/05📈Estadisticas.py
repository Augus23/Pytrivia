import pandas as pd
import paths
import streamlit as st
from datetime import datetime
import plotly.graph_objects as go
import plotly.express as px
import matplotlib.pyplot as plt

def cumple_dias(fila,fecha_actual):
    """Este modulo recibe 2 fechas en formato datetime, lo que hace
    es: extrae las fechas sin las horas, y hace la diferencia entre
    ambas, y retorna true si la diferencia entre ambas es menor
    o igual a 7"""
    ok = False
    fecha_fila = fila['date'] = pd.to_datetime(fila['date'])
    cant = fila.puntaje
    diferencia_dias = (fecha_actual - fecha_fila).days
    if int(diferencia_dias) <=7 and cant> 0:
        ok = True
    return ok


# Inciso 1

df_rankkk = pd.read_csv(paths.rank_route) 

st.subheader('Cantidad usuarios por genero que jugaron pytrivia:')

df_reduced_torta = df_rankkk.groupby('gen')['_email'].nunique()

labels = df_reduced_torta.index
values = df_reduced_torta.values

grafico_torta = go.Figure(data=[go.Pie(labels=labels,values=values,
                                       hole=0.4,hoverinfo='all')])

grafico_torta.update_layout(
            title='',
            title_font=dict(size=20),
            title_x=0.5,
            width=700,
            height=600,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=14)
            )

colores = ['gold', 'mediumturquoise', 'darkorange']
grafico_torta.update_traces( marker=dict(colors=colores),
            textposition='inside')

config = {
        'displayModeBar': False
        }

st.plotly_chart(grafico_torta, config=config)

# Inciso 3

df_reduced_barra = pd.DataFrame({'fecha':[],
                                 'Dia de la semana':[]}) #Creo df con las columnas fecha y dia de semana

df_reduced_barra['fecha'] = pd.to_datetime(df_rankkk['date']) #Paso los datos del ranking
df_reduced_barra['Dia de la semana'] = df_reduced_barra['fecha'].dt.day_name() #Convierto a dia

partidas_por_dia = df_reduced_barra['Dia de la semana'].value_counts().reindex(
    ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
)

# Crear el gráfico de barras
fig = px.bar(partidas_por_dia, x=partidas_por_dia.index, y=partidas_por_dia.values,
             labels={'x': 'Día de la semana', 'y': 'Cantidad de partidas'},
             title='Cantidad de partidas realizadas por día de la semana')

# Mostrar el gráfico en Streamlit
st.plotly_chart(fig)







route = paths.rank_route # Me traigo la ruta de mi archivo.csv
df_rank= pd.read_csv(route) 

# Inciso 8
generos = df_rank.groupby('dif') 



#Aqui hago uno de los incisos de imprimir estadisticas
# Inciso 9

groupo = df_rank.groupby('dif') # Agrupo por dificultad
df_nuevo = groupo.agg(
    cantidad=('cant', 'size'), #Contavilizo la cantidad por cada dificultad
    promedio=('puntaje', 'mean') # Calculo promedio por dificultad
)
st.subheader("En la siguiente tabla se ve la cantidad de jugadores que eligio cada dificultad")
st.subheader("Y a su vez, el promedio de puntaje por dificultad")
st.dataframe(df_nuevo) # Imprimo mi dataframe

# Inciso 10
st.subheader('🔥 Usuarios en racha 🔥')
mask = df_rank[['date','puntaje']].apply(cumple_dias,axis=1,fecha_actual=datetime.now())
df_reduced = df_rank.loc[mask]
df_reduced = df_reduced.sort_values(by='puntaje',ascending=False)
df_reduced = df_reduced.reset_index(drop=True)
df_reduced.index = df_reduced.index + 1
replace_columns = {
        '_email':'Usuario', 'date': 'Fecha de partida', 
        'tem': 'Tematica',
        'dif':'Dificultad',
        'cant':'Respuestas',
        'puntaje': 'Puntaje'}
df_final = df_reduced.rename(columns=replace_columns)
df_final = df_final.Usuario.unique()
st.dataframe(df_final)



# Inciso 2
df_ranking = pd.read_csv(paths.rank_route)

# Calculamos el porcentaje del puntaje
promedio = df_ranking['puntaje'].mean()

mayores = 0
menores = 0

# Calculamos la cantidad de puntajes sobre o debajo del promedio
for index,row in df_ranking.iterrows():
    if float(row['puntaje']) > promedio:
        mayores += 1
    elif float(row['puntaje']) < promedio:
        menores += 1


labels = ['Mayores' , 'Menores']
values = [mayores, menores]

# Creamos la figura
grafico_torta = go.Figure(data=[go.Pie(labels=labels, values=values, hole=0.4,
                                hoverinfo= 'all')] )

# Personalización de la figura
grafico_torta.update_layout(
    title="Porcentaje que superan el promedio",
    title_font=dict(size=20),
    title_x=0.5,  # Centrar el título horizontalmente
    width=700,
    height=600,
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    font=dict(size=14)
    )

# cambio de colores de la figura
colors = ['blueviolet', 'violetred', 'blue']
grafico_torta.update_traces(
    marker=dict(colors=colors),
    textposition='inside'
)

config = {
'displayModeBar': False  # Ocultar la barra de herramientas
}

# Mostrar torta en pantalla
st.plotly_chart(grafico_torta, config=config)


# Inciso 4

st.subheader('Ingrese las fechas de las cuales quiere saber el promedio mensual')

# Pedimos al usuario que ingrese el rango de fechas que desea
fechamin = st.date_input('fecha inferior',
                         min_value=datetime(1900,1,1), max_value=datetime.today())
fechamax = st.date_input('fecha superior',
                         min_value=datetime(1900,1,1), max_value=datetime.today())

# Calculamos la diferencia de meses 
meses = (fechamax.month - fechamin.month)

# Me quedo con las fechas dentro del rango seleccionado por el usuario
fechas = df_ranking[(df_ranking.date > str(fechamin)) & (df_ranking.date < str(fechamax))]

# Calculo el promedio mensual
prom_mensual= fechas['cant'].sum() / meses if meses != 0 else 0 

st.subheader(f'El promedio mensual es {prom_mensual}')

#Inciso 5

st.subheader('Top 10 usuarios')

# Pedimos al usuario que ingrese el rango de fechas que desea
fechamin = st.date_input('fecha inferior ',
                         min_value=datetime(1900,1,1), max_value=datetime.today())
fechamax = st.date_input('fecha superior ',
                         min_value=datetime(1900,1,1), max_value=datetime.today())

# Me quedo con las fechas dentro del rango seleccionado por el usuario
fechas = df_ranking[(df_ranking.date > str(fechamin)) & (df_ranking.date < str(fechamax))]

# Agrupamos por mail y sumamos la cantidad de apariciones
df_usuarios = fechas.groupby('_email')['cant'].sum()

st.dataframe(df_usuarios.sort_values(ascending= False).head(10))

# Inciso 6

# Calculamos la cantidad de incorrectas
def calcular(valor):
    incorrectas = 5 - valor
    return incorrectas 

df_tematicas = df_ranking.copy()

# Aplicamos la función 
df_tematicas['Incorrectas'] = df_tematicas['cant'].apply(calcular)

# Agrupamos las tematicas por cantidad de incorrectas y las sumamos
df_reducido = df_tematicas.groupby('tem')['Incorrectas'].sum()

st.subheader('Tematicas ordenadas por dificultad')

# Ordenamos de forma descendente
st.dataframe(df_reducido.sort_values(ascending= False))

# Inciso 7

data = pd.read_csv(paths.rank_route)
data = data._email.unique()
usuarios = data.tolist()
st.subheader("Comparar 2 usuarios del sistema")
usuario1 = st.selectbox("Usuario",usuarios,index=None,
                        placeholder="Seleccione el primer usuario")
if usuario1 != None:
    usuarios.remove(usuario1)
    usuario2 = st.selectbox("Usuario",usuarios,index=None
                            ,placeholder="Seleccione el siguiente")
    if usuario2 != None:
        data = pd.read_csv(paths.rank_route)
        data_reducido = data[['_email','puntaje']]
        df_usuario1 = data.loc[data['_email'] == usuario1, ['puntaje']].reset_index(drop=True)
        df_usuario2 = data.loc[data['_email'] == usuario2, ['puntaje']].reset_index(drop=True)
        df_usuario1.index = df_usuario1.index + 1
        df_usuario2.index = df_usuario2.index + 1
        max_partidas = max(len(df_usuario1), len(df_usuario2))
        juegos = list(range(1,max_partidas + 1))
        data_nuevo = {
            'Partidas': juegos,
            str(usuario1): df_usuario1.squeeze(),  # Squeeze para convertir a Series si es necesario
            str(usuario2): df_usuario2.squeeze()   
        }
        df = pd.DataFrame(data_nuevo)
        # Establecer 'Partidas' como índice
        df.set_index('Partidas', inplace=True)

        # Mostrar el gráfico en Streamlit
        st.subheader("Puntajes de usuarios")
        st.line_chart(df,color=["#Ffff00", "#0000FF"])

# Inciso 8
tematicas = {'tem': ['Aeropuertos','Lagos','Censo','Conectividad a Internet']}

def filtrar_tem(df , tematica):
    
    """Esta funcion lo que hace es recibir el dataframe de ranking y
      una de las tematicas y devolver un diccionario el cual se tiene
      por tematica las respuestas acertadas por cada genero"""
    
    df_filtrado = df[df['tem'] == tematica]
    maximos_por_grupo = None
    if df_filtrado is not None:
        maximos_por_grupo = df_filtrado.groupby('gen').sum()
        maximos_por_grupo = maximos_por_grupo.sort_values(by='cant' , ascending = False)
        maximos_por_grupo = dict(maximos_por_grupo)
    return maximos_por_grupo

generos = {}
mostrar = {}

# para cada tematica agrupa la suma de respuestas 
# acertadas para cada genero

for tem in tematicas['tem']: 
    generos[tem] = filtrar_tem(df_ranking , tem)
    mostrar[tem] = generos[tem]['cant']
   
    # guarda en la columna tematica la cantidad de respuestas acertadas
    # por cada genero 


mostrar = pd.DataFrame(mostrar)

# cambia el nombre de la columna
nuevas_columnas = {'gen': 'Genero'}
mostrar = mostrar.rename(columns= nuevas_columnas)

# devuelve la tematica con mas aciertos para cada genero
mostrar = mostrar.idxmax(axis=1)

#cambia el nombre de la columna
mostrar.name = 'Tematicas'


st.subheader('Mejor tematica por genero')

st.dataframe(mostrar)
        
