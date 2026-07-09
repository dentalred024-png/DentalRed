import streamlit as st

# Configuración de página con tus colores de marca
st.set_page_config(page_title="REDENTAL", page_icon="🦷")

st.markdown("""
    <style>
    .main {background-color: #FFFFFF;}
    h1 {color: #4B0082; text-align: center;} /* Morado */
    .stButton>button {background-color: #00008B; color: white;} /* Azul */
    </style>
    """, unsafe_allow_html=True)

st.title("🦷 REDENTAL")
st.subheader("Gestión Clínica - Dra. Gabriela Rueda")

paciente = st.text_input("Nombre del Paciente")
if st.button("Analizar Caso"):
    st.write(f"Evaluando a {paciente} con nuestra filosofía de trato suave.")