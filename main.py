import os
from pathlib import Path

import requests
from dotenv import load_dotenv
from supabase import create_client, Client

# Caminho absoluto para o .env na raiz do projeto
dotenv_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path)

#Conexão com Z-API
ZAPI_INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID")
ZAPI_TOKEN = os.getenv("ZAPI_TOKEN")

if not ZAPI_INSTANCE_ID or not ZAPI_TOKEN:
    print("❌ Erro: ZAPI_INSTANCE_ID ou ZAPI_TOKEN não foram carregados do .env")
    exit(1)

def enviar_mensagem(numero, mensagem):
    url = f"https://api.z-api.io/instances/{ZAPI_INSTANCE_ID}/token/{ZAPI_TOKEN}/send-text"


    payload = {
        "phone": numero,
        "message": mensagem
    }
    headers ={
        "Content-Type": "application/json",

    }
    try:
        res = requests.post(url, json=payload)
        res.raise_for_status()
        res_json = res.json()
        if res_json.get("message") == "Message scheduled":
            print(f"✅ Mensagem enviada para {numero}")
        else:
            print(f"⚠️ Resposta inesperada para {numero}: {res_json}")
    except requests.RequestException as e:
        print(f"❌ Erro de requisição para {numero}: {e}")

#Conexão com Supebase

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
supabase: Client = create_client(url, key)


#Fazendo a busca de contatos
def buscar_contatos():
    try:
        response = supabase.table("Contatos").select("*").limit(3).execute()
        return response.data
    except Exception as e:
        print(f"Erro ao buscar contatos: {e}")
        return []

#Prepara mensagens
def preparar_mensagens(contatos):
    mensagens =[]
    for contato in contatos:
        nome = contato.get("nome")
        telefone = contato.get("telefone")
        texto= f"Olá {nome}, tudo bem com você?"
        mensagens.append({"telefone": telefone, "mensagem":texto})
    return mensagens

#teste local
if __name__ == "__main__":
    contatos = buscar_contatos()
    mensagens = preparar_mensagens(contatos)

    for msg in mensagens:
        print(f"📤 Enviando para {msg['telefone']}: {msg['mensagem']}")
        enviar_mensagem(msg["telefone"], msg["mensagem"])