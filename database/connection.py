import streamlit as st
from supabase import create_client, Client

@st.cache_resource
def init_connection():
    """
    Inicializa a conexão com o Supabase. 
    O decorador @st.cache_resource garante que a conexão seja criada apenas uma vez.
    """
    try:
        url = st.secrets["supabase_url"]
        key = st.secrets["supabase_key"]
        return create_client(url, key)
    except Exception as e:
        st.error(f"Erro ao conectar ao Supabase: {e}")
        return None

# Instância global para ser usada nos outros arquivos
supabase = init_connection()