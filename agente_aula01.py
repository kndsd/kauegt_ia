import os 
import streamlit as st
from crewai import agent,task,crew,process,LLM

st.header("Agente para estudar")
st.write("informe o tema e gere um resumo do texto fornecido.")


tema = st.text_area("tema  de estudo:",placeholder="Insira o tema que deseja estudar aqui...")
objetivo = st.text_input("Objeto:",placeholder="Insira o objetivo do resumo aqui...")


execução = st.button("Executar Agente")
api_key = 

if execução:
    llm = LLM(
        model="grop/llma-3.3-70b-versatile ",
        api_key=api_key
        temperature=0.3

    )
