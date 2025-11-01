# app.py

# 1. Importações
from flask import Flask, jsonify

# 2. Criação do Aplicativo (App)
app = Flask(__name__)

# 3. Nossos Dados
# Em um app real, isso viria de um Banco de Dados.
# Por enquanto, será apenas uma lista Python simples.
lista_de_filmes = [
    "Vingadores",
    "Homem-Formiga",
    "Interestelar",
    "Loki",
    "Dark"
]

# Links

# 4. Rota "Homepage" (URL principal: /)
@app.route('/')
def home():
    return 'API de Filmes no ar! Tente acessar /filmes'

# 5. Rota da API (O "Endpoint" que entrega os dados)
@app.route('/filmes')
def listar_filmes():
    return jsonify(lista_de_filmes)

# 6. Comando para Rodar o App
if __name__ == '__main__':
    app.run(debug=True)