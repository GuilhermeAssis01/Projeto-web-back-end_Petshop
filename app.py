from flask import Flask
from flask_cors import CORS
from routes import api

app = Flask(__name__)
CORS(app)

app.register_blueprint(api, url_prefix='/api')


@app.route("/")
def home():
    return {"mensagem": "API Pet Shop rodando"}


if __name__ == '__main__':

    print("=== Pet Shop Manager - Backend ===")
    print("Servidor rodando em http://localhost:5000")
    print("Endpoints disponíveis:")
    print("  GET  /api/produtos       - Listar produtos")
    print("  POST /api/produtos       - Cadastrar produto")
    print("  GET  /api/produtos/<id>  - Buscar produto")
    print("  POST /api/vendas         - Registrar venda")
    print("  GET  /api/vendas         - Listar vendas")

    app.run(debug=True, port=5000)