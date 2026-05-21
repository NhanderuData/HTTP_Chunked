from flask import Flask, Response, request, send_from_directory
from flask_cors import CORS
import json
import time
import random
import string

app = Flask(__name__)
CORS(app)

NOMES = ["Alpha", "Beta", "Gamma", "Delta", "Epsilon", "Zeta", "Eta", "Theta", "Iota", "Kappa"]

def gerar_nome(i):
    return f"Registro_{NOMES[i % len(NOMES)]}_{i}"

@app.route("/api/stream/registros")
def stream_registros():
    def gerar():
        for i in range(1, 5001):
            registro = {
                "id": i,
                "nome": gerar_nome(i),
                "valor": round(random.uniform(1.0, 1000.0), 2)
            }
            yield json.dumps(registro) + "\n"
            time.sleep(0.001)
    return Response(
        gerar(),
        mimetype="application/x-ndjson",
        headers={"X-Accel-Buffering": "no"}
    )

@app.route("/api/stream/registros/bulk")
def stream_registros_bulk():
    registros = []
    for i in range(1, 5001):
        registros.append({
            "id": i,
            "nome": gerar_nome(i),
            "valor": round(random.uniform(1.0, 1000.0), 2)
        })
    return Response(
        json.dumps(registros),
        mimetype="application/json"
    )

@app.route("/api/stream/texto", methods=["GET", "POST"])
def stream_texto():
    DEFAULT = "O streaming de dados permite a transmissao progressiva de informacoes sem buffering total na memoria do servidor."
    if request.method == "POST":
        body = request.get_json(silent=True) or {}
        prompt = body.get("prompt", DEFAULT)
    else:
        prompt = request.args.get("prompt", DEFAULT)

    palavras = prompt.split()

    def gerar():
        for i, palavra in enumerate(palavras):
            if i == 0:
                yield palavra
            else:
                yield " " + palavra
            time.sleep(0.1)

    return Response(
        gerar(),
        mimetype="text/plain; charset=utf-8",
        headers={"X-Accel-Buffering": "no"}
    )

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

if __name__ == "__main__":
    app.run(debug=True)
