import streamlit as st
import random

letras = [chr(i) for i in range(ord('a'), ord('z') + 1)] + \
         [chr(i) for i in range(ord('A'), ord('Z') + 1)]
numeros = ['0','1','2','3','4','5','6','7','8','9']
simbolos = ['!','@','#','$','%','^','&','*','?']

st.title("🔐 Generador de Contraseñas Seguras")

longitud = st.slider("Selecciona la longitud de la contraseña:", 4, 30, 12)
incluir_simbolos = st.checkbox("¿Incluir símbolos?", value=True)
incluir_numeros = st.checkbox("¿Incluir números?", value=True)

if st.button("Generar contraseña"):
    lista_final = letras.copy()
    if incluir_simbolos:
        lista_final += simbolos
    if incluir_numeros:
        lista_final += numeros

    if longitud > len(lista_final):
        st.error("La longitud es mayor que la cantidad de caracteres únicos disponibles.")
    else:
        contraseña = ''.join(random.sample(lista_final, longitud))
        st.success(f"Tu contraseña generada es:\n\n`{contraseña}`")
