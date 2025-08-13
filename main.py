import os
import logging
import requests
from supabase import create_client
from dotenv import load_dotenv

load_dotenv()

#Variaveis de ambiente

url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
zapi_instance = os.environ.get("ZAPI_INSTANCE")
zapi_token = os.environ.get("ZAPI_TOKEN")
client_token = os.environ.get("CLIENT_TOKEN")

print("ZAPI_INSTANCE =", zapi_instance)
print("ZAPI_TOKEN =", zapi_token)

#Conectando ao supabase

supabase = create_client(url,key)

#Função que Busca os Usuarios no Banco de Dados

def buscar_contatos():
    try:
        dados = supabase.table("contatos").select("*").execute()
        return dados.data
    except Exception as e:
        logging.error(f"Erro ao buscar contatos: {e}")
        return []

#Função que Envia a Mensagem para o Cliente que está Cadastrado no Banco de Dados
def enviar_mensagem(phone, name):
    
    """
    Envia uma mensagem personalizado via Z-API, para os numeros que está no banco de dados.
    Monta o payload e headers necessários, faz a requisição POST e imprime o resultado.
    Trata erros de conexão e exibe mensagens de sucesso ou falha.
    """
    
    url = f"https://api.z-api.io/instances/{zapi_instance}/token/{zapi_token}/send-text"
    payload = {
        "phone": phone,
        "message": f"Olá {name}, tudo bem com você?"
    }
    headers = {
        "Client-token": f"{client_token}",
        "Content-Type": "application/json"
    }
    try:
        req = requests.post(url, json=payload, headers=headers)
        print("Status:", req.status_code)
        print("Resposta da API:", req.text)
        if req.status_code == 200:
            print(f"Mensagem foi enviada com sucesso para {name} com o número {phone}")
        else:
            print(f"Mensagem não foi enviada para {name} com o número {phone}")
    except Exception as e:
        print(f"Erro de conexão com {name}:", e)

# Função responsável pela triagem e envio da mensagem via Z-API:    
def main():
    contatos = buscar_contatos()
    if not contatos:
        logging.warning("Nenhum contato encontrado.")
        return
    
    """
    Busca até 3 contatos no Supabase e para poder enviar uma mensagem personalizada para cada um via Z-API.
    Se não encontrar contatos, exibe um aviso e encerra.
    """

    for contato in contatos[:3]:
        name = contato.get("name")
        phone = contato.get("phone")
        enviar_mensagem(phone, name)

if __name__ == "__main__":
    main()