import streamlit as st
from funcoes import buscar_piloto_por_numero, listar_pilotos_conhecidos, listar_todos_pilotos, salvar_dados_piloto

st.title("🏎 F1 - Consulta de Pilotos")
st.sidebar.header("Menu de Navegação")

opcao = st.sidebar.radio(
    "Escolha uma opção:",
    ["Buscar Piloto por Número", "Listar Pilotos Conhecidos", "Listar Todos os Pilotos", "Salvar Dados do Piloto"]
)

if opcao == "Buscar Piloto por Número":
    numero = st.number_input("Digite o número do piloto:", min_value=1, step=1)
    if st.button("Buscar"):
        buscar_piloto_por_numero(numero)

elif opcao == "Listar Pilotos Conhecidos":
    listar_pilotos_conhecidos()

elif opcao == "Listar Todos os Pilotos":
    listar_todos_pilotos()

elif opcao == "Salvar Dados do Piloto":
    numero = st.number_input("Digite o número do piloto para salvar:", min_value=1, step=1)
    if st.button("Salvar"):
        salvar_dados_piloto(numero)
        st.success("Piloto salvo com sucesso!")

