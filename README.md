#  Criação e Deploy de uma Function em Python em Servidor (Stack Tradicional)

Este projeto apresenta o processo completo de como criar, testar e subir
uma Function em um servidor, utilizando uma stack tradicional, com
publicação por meio de API HTTP.

------------------------------------------------------------------------

##  OBJETIVO

Demonstrar o ciclo completo de uma Function:

1.  Criação da Function em Python
2.  Testes locais
3.  Containerização com Docker
4.  Publicação em servidor Ubuntu (VPS)
5.  Acesso público via navegador

------------------------------------------------------------------------

##  STACK UTILIZADA

-   Python 3.11
-   FastAPI
-   Docker
-   Ubuntu Server 22.04
-   SSH
-   HTTP

------------------------------------------------------------------------

##  ESTRUTURA DO PROJETO

    meu_projeto/
     ├── main.py
     ├── requirements.txt
     └── Dockerfile

------------------------------------------------------------------------

##  EXECUÇÃO LOCAL

    pip install -r requirements.txt
    uvicorn main:app --reload

Acesse:

    http://localhost:8000/minha-function

------------------------------------------------------------------------

##  BUILD E DEPLOY

    docker build -t minha-function-python .
    docker run -d -p 80:8000 --name minha-function minha-function-python

------------------------------------------------------------------------

##  ACESSO FINAL

    http://IP_DO_SERVIDOR/minha-function

------------------------------------------------------------------------

##  CONCLUSÃO

Este projeto demonstra na prática como desenvolver e publicar uma
Function em Python usando FastAPI, Docker e um servidor Ubuntu.
