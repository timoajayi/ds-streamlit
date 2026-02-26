import streamlit as st
import pandas as pd
import numpy as np
from functions import navigation
import plotly.express as px
import plotly.graph_objects as go


st.set_page_config(page_title='Pokemon', 
                   page_icon=':smiley:', 
                   layout='wide'
                   )

navigation()
# Write title/header
st.title("Welcome to my Pokemon")

#st.markdown('Hi!!')
st.image('images/pokemon.png')
st.subheader('What is your favourite Pokemon?')
st.markdown('- EDA Visualizations / Dataset exploration \n - __Prediction:__ Is my Pokemon legendary? \n - Find our Pokemon in the map')

# Save variabale to session state
# Save variables in the session state
st.session_state.df = pd.read_csv('data/pokemon.csv')
st.session_state.stats_cols = ['hit_points', 'attack', 'defense', 'sp_attack', 'sp_defense', 'speed']




fig = px.scatter(
    st.session_state.df,
    x='height_m',
    y='weight_kg',
    color='type',
    size='speed',
    title='Height vs Weight (Plotly)',
    hover_data=['name']
)


fig.update_traces(
    hovertemplate=
    '<b>Name:</b> %{customdata[0]}<br>' +
    '<b>Height (m):</b> %{x}<br>' +
    '<b>Weight (kg):</b> %{y}<br>' +
    '<b>Type:</b> %{customdata[1]}<br>' +
    '<b>Speed:</b> %{customdata[2]}<br>' +
    '<extra></extra>', 
    customdata=st.session_state.df[['name', 'type', 'speed']].values)

st.plotly_chart(fig)

