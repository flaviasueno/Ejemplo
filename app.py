import streamlit as st
import random

st.set_page_config(page_title="Ecuaciones de primer grado", page_icon="🧮")

st.title("🧮 Resolver ecuaciones de primer grado")

# Generamos una ecuación simple: ax + b = c
if "a" not in st.session_state:
    st.session_state.a = random.randint(1, 10)
    st.session_state.b = random.randint(-10, 10)
    st.session_state.c = random.randint(-10, 10)
    st.session_state.x = (st.session_state.c - st.session_state.b) / st.session_state.a

a = st.session_state.a
b = st.session_state.b
c = st.session_state.c
solucion = st.session_state.x

st.write(f"Resuelve la siguiente ecuación para *x*:")
st.latex(f"{a}x + {b} = {c}")

respuesta = st.number_input("Tu respuesta (solo enteros):", step=1, format="%d")

if st.button("Verificar respuesta"):
    if respuesta == solucion and float(respuesta).is_integer():
        st.success("🎉 ¡Correcto! Bien hecho.")
        st.balloons()
        # Generar nueva ecuación para seguir practicando
        st.session_state.a = random.randint(1, 10)
        st.session_state.b = random.randint(-10, 10)
        st.session_state.c = random.randint(-10, 10)
        st.session_state.x = (st.session_state.c - st.session_state.b) / st.session_state.a
    else:
        st.error("❌ Incorrecto. Intenta de nuevo.")
