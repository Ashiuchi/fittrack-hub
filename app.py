import streamlit as st
from database.connection import supabase

st.title("💪 FitTrack Hub")

if supabase:
    st.success("Conexão com o Supabase estabelecida com sucesso!")
else:
    st.error("Falha na conexão.")