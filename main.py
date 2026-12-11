"""API mínima em FastAPI para o Fabroku. A documentação interativa fica em /docs."""
import platform

from fastapi import FastAPI

app = FastAPI(title='FastAPI no Fabroku')


@app.get('/')
def inicio():
    return {'mensagem': 'Olá, Fabroku 👋', 'python': platform.python_version(), 'docs': '/docs'}


@app.get('/saude')
def saude():
    return {'ok': True}


@app.get('/somar')
def somar(a: int, b: int):
    return {'resultado': a + b}
