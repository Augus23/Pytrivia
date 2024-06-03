import pandas as pd
import paths
import streamlit as st

route = paths.rank_route
df_rank= pd.read_csv(route)
with st.form("Selecciona segun que dificultad te gustaría ver el Ranking"):
    Dificultad = st.selectbox("Dificultades",['Facil','Medio','Dificil'] )
    boton = st.form_submit_button("Solicitar")
if boton:
    mask = df_rank.dif==Dificultad
    df_reduced = df_rank[mask].copy()
    df_reduced = df_reduced.sort_values(by='cant',ascending=False)
    row_colu = df_reduced.shape
    if row_colu[0] > 15:
        st.dataframe(df_reduced).head(15)
    else:
        st.dataframe(df_reduced)