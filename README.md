# `Sistema de Envio de Mensagem Simples`

Este projeto lê contatos cadastrados no Supabase e envia mensagens personalizadas pelo Z-API.

```bash
Olá {{nome_contato}}, tudo bem com você?
```
O código busca os dados do banco, substitui {{nome_contato}} pelo nome real e envia para até 3 números diferentes (ou 1, se não houver mais).

- Tecnologias Utilizadas
  - Python 3.10+
  - [Supabase Python Client](https://supabase.com)
  - [Z-API WhatsApp API](https://www.z-api.io)
  - [Python-dotenv](https://pypi.org/project/python-dotenv)
  - [Requests](https://pypi.org/project/requests)

## Configuração do Supabase

1. Crie um projeto no [Supabase](https://supabase.com).
2. Crie uma tabela "contatos" com as colunas:
   - id → inteiro, chave primária.
   - nome → texto.
   - telefone → texto (no formato internacional, ex.: 5511999999999).
3. Insira pelo menos 1 a 3 contatos para teste.

## Variáveis de Ambiente (.env)

Crie um arquivo .env na raiz do projeto com as variáveis:

```bash
SUPABASE_URL= https://SEU-PROJETO.supabase.co
SUPABASE_KEY= sua_chave_publica_do_supabase
ZAPI_INSTANCE= seu_instance_id
ZAPI_TOKEN= seu_token
CLIENT_TOKEN = seu_client_token
```

## Como Rodar o Projeto

```bash
pip install supabase 
pip install requests
pip install python-dotenv
```

## Executar o projeto

```bash
python main.py
```
