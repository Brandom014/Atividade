import streamlit as st
import requests
import json

# Função 1 – Buscar informações do piloto

def buscar_piloto_por_numero(numero_piloto):
    url = f"https://api.openf1.org/v1/drivers?driver_number={numero_piloto}&session_key=9158"
    try:
        response = requests.get(url)
        response.raise_for_status()
        dados = response.json()

        if dados:
            piloto = dados[0]
            st.subheader("Informações do Piloto")
            st.write(f"Nome: {piloto.get('full_name', 'Desconhecido')}")
            st.write(f"Equipe: {piloto.get('team_name', 'Não disponível')}")
            st.write(f"Nacionalidade: {piloto.get('country_code', 'Não informada')}")
            st.write(f"Número: {piloto.get('driver_number', 'N/A')}")
            st.write(f"URL da foto: {piloto.get('headshot_url', 'Sem imagem disponível')}\n")
        else:
            print("Piloto não encontrado para essa sessão.")
    except requests.exceptions.RequestException as e:
        print(f"Erro ao acessar a API: {e}")

# Função 2 – Listar pilotos conhecidos
def listar_pilotos_conhecidos():
    st.subheader("""Pilotos conhecidos e seus números:
                 Max Verstappen:    #1
                 Lando Norris:      #4
                 Gabriel Bortoleto: #5
                 Isack Hadjar:      #6
                 Jack Doohan:       #7
                 Oscar Piastri:     #8
                 Pierre Gastly:     #10
                 Kimi Antonelli:    #12
                 Charles Leclerc:   #16
                 Liam Lawson:       #30
                 Lewis Hamilton:    #44
                 Oliver Bearman:    #87
                 """)


# Função 3 – Listar todos os pilotos
def listar_todos_pilotos():
    url = "https://api.openf1.org/v1/drivers?session_key=9158"
    try:
        response = requests.get(url)
        response.raise_for_status()
        dados = response.json()
        st.subheader("Lista de pilotos da sessão 9158")
        for piloto in dados:
            nome = piloto.get("full_name", "Desconhecido")
            numero = piloto.get("driver_number", "N/A")
            equipe = piloto.get("team_name", "Equipe desconhecida")
            st.write(f"{nome} | Número: {numero} | Equipe: {equipe}")
    except requests.exceptions.RequestException as e:
        print(f"Erro ao acessar a API: {e}")

# Função 4 – Salvar dados de um piloto em JSON
def salvar_dados_piloto(numero_piloto):
    url = f"https://api.openf1.org/v1/drivers?driver_number={numero_piloto}&session_key=9158"
    try:
        response = requests.get(url)
        response.raise_for_status()
        dados = response.json()
        if dados:
            piloto = dados[0]
            with open(f"piloto_{numero_piloto}.json", "w", encoding="utf-8") as arquivo:
                json.dump(piloto, arquivo, indent=4, ensure_ascii=False)
            print(f"Dados salvos com sucesso em piloto_{numero_piloto}.jason")
        else:
            print("Nenhum dado encontrado para esse piloto.")
    except requests.exceptions.RequestException as e:
        print("Erro ao acessar a API: {e}")

