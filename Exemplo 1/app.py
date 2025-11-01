# app.py

# 1. Importações
from flask import Flask, jsonify

# 2. Criação do Aplicativo (App)
app = Flask(__name__)

# 3. Nossos Dados
# Em um app real, isso viria de um Banco de Dados.
# Por enquanto, será apenas uma lista Python simples.
lista_de_frutas = [
    "Maçã",
    "Banana",
    "Uva",
    "Laranja",
    "Morango"
]

# Links

# 4. Rota "Homepage" (URL principal: /)
@app.route('/')
def home():
    return 'Minha primeira API está no ar! Tente acessar /frutas'

# 5. Rota da API (O "Endpoint" que entrega os dados)
@app.route('/frutas')
def listar_frutas():
    return jsonify(lista_de_frutas)

# 6. Comando para Rodar o App
if __name__ == '__main__':
    app.run(debug=True)