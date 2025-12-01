from fastapi import FastAPI

app = FastAPI()

@app.get("/minha-function")
def minha_function():
    return {"mensagem": "Function em Python rodando no servidor com sucesso!"}
