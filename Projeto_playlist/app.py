import streamlit as st
import json

with open("playlist.json", "r", encoding='utf-8') as f:
    dados = json.load(f)

# -----------------------------SIDEBAR
st.sidebar.title("Random Playlist")
st.sidebar.image("logo.png")

estilo = st.sidebar.selectbox("Escolha o estilo:", dados['Estilos'].keys())
artista = st.sidebar.selectbox("Escolha o artista:", dados['Estilos'][estilo]['Artistas'].keys())


# ------------------------------BODY
st.title(artista)

video, sobre = st.tabs(["Vídeo", "Sobre"])

with video:
    st.video(dados['Estilos'][estilo]['Artistas'][artista]['video'])

with sobre:
    nome_arquivo = dados['Estilos'][estilo]['Artistas'][artista]['sobre']
    with open(nome_arquivo, 'r', encoding='utf-8') as f:
        texto = f.read()

    st.markdown(texto)