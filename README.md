# 📲 Desafio b2bflow — Python + Supabase + Z-API

Este projeto foi desenvolvido como parte do processo seletivo da **b2bflow** para estágio em Desenvolvimento Python.  
Ele busca contatos no **Supabase** e envia mensagens personalizadas via **Z-API** no WhatsApp.

---

## 🚀 Tecnologias Utilizadas
- **Python 3.10+**
- [Supabase Python Client](https://supabase.com/docs/guides/api)
- [Z-API](https://z-api.io/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)
- [Requests](https://pypi.org/project/requests/)

---

## 📋 Pré-requisitos
- Conta no **Supabase** (plano gratuito).
- Conta no **Z-API** (plano gratuito).
- Python 3.10+ instalado.

---

## 🗄️ Configuração da Tabela no Supabase
Crie uma tabela chamada `contatos` com as seguintes colunas:

| Coluna            | Tipo     | Observação                          |
|-------------------|----------|--------------------------------------|
| id                | int8   | Primary key, auto increment          |
| nome              | text     | Nome do contato                      |
| telefone          | text     | Número no formato internacional (ex: `5511999999999`) |

SQL para criação:
``sql
CREATE TABLE contatos (
    id bigint primary key generated always as identity,
    nome text,
    telefone text
);``

## 🔑 Configuração do .env
Crie um arquivo .env na raiz do projeto com as seguintes variáveis:

env
- SUPABASE_URL=https://seuprojeto.supabase.co
- SUPABASE_KEY=sua_chave_publica
- ZAPI_INSTANCE_ID=seu_instance_id
- ZAPI_TOKEN=seu_token 
- (essas informações se encontram dentro do arquivo ".env")



## 📦 Instalação das Dependências
pip install -r requirements.txt

## ▶️ Como Executar
python main.py


## O script irá:

1.Buscar até 3 contatos cadastrados no Supabase.

2.Personalizar a mensagem para cada contato.

3.Enviar via API da Z-API.


## 🛠️ Tratamento de Erros
- Validação de variáveis de ambiente ausentes.

- Mensagens de erro claras para falhas na conexão ou envio.

- Logs simples no terminal para cada contato processado.

## 📝 Licença
Este projeto foi desenvolvido exclusivamente para o processo seletivo b2bflow.
