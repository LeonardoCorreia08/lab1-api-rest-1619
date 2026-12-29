import os
from flask import Flask, jsonify, request

from pipeline.database import get_quarantine_events, get_summary, initialize_database
from pipeline.demo import seed_demo_scenario

app = Flask("api-rest-1619")

STUDENT_ID = "1619"
DEVICE_ID = "device-1619"

initialize_database()
if os.getenv("IOT_SEED_DEMO", "false").strip().lower() == "true":
    seed_demo_scenario()



@app.get("/")
def index():
    """Apresenta a página inicial e os endpoints públicos do Lab 4."""
    return """
    <!doctype html>
    <html lang="pt-BR">
    <head>
      <meta charset="utf-8">
      <meta name="viewport" content="width=device-width, initial-scale=1">
      <meta name="theme-color" content="#10243b">
      <title>IoT Lab 4 | API REST</title>
      <style>
        :root { color-scheme: light; font-family: system-ui, sans-serif; }
        body { margin: 0; padding: 48px 20px; background: #f3f6fa; color: #172b43; }
        main { max-width: 760px; margin: auto; padding: 36px; background: #fff;
               border: 1px solid #e1e8f0; border-radius: 18px; }
        h1 { margin-top: 0; color: #10243b; }
        p { color: #607188; line-height: 1.6; }
        ul { padding-left: 20px; line-height: 2.1; }
        a { color: #1769aa; text-decoration: none; }
        a:hover { text-decoration: underline; }
        .status { display: inline-block; padding: 6px 11px; border-radius: 20px;
                  background: #e8f8f1; color: #147a55; font-size: 13px; }
        footer { margin-top: 28px; color: #8795a6; font-size: 12px; }
      </style>
    </head>
    <body>
      <main>
        <span class="status">API disponível</span>
        <h1>IoT Lab 4 — API REST</h1>
        <p>Serviço de demonstração de ingestão IoT, processamento idempotente
           e quarentena de eventos inválidos.</p>
        <h2>Endpoints disponíveis</h2>
        <ul>
          <li><a href="/health">Verificar saúde da API — GET /health</a></li>
          <li><a href="/api/v1/summary">Consultar resumo — GET /api/v1/summary</a></li>
          <li><a href="/api/v1/quarantine">Consultar quarentena — GET /api/v1/quarantine</a></li>
        </ul>
        <p>Para atualizar o dispositivo, utilize PUT
           /api/v1/devices/device-1619 com um JSON contendo o campo nome.</p>
        <footer>Lab 4 · Identificador 1619 · Demonstração acadêmica</footer>
      </main>
    </body>
    </html>
    """, 200, {"Content-Type": "text/html; charset=utf-8"}


@app.get("/health")
def health():
    return jsonify({
        "status": "ok",
        "service": "api-rest-1619",
        "student_id": STUDENT_ID
    }), 200


@app.put(f"/api/v1/devices/{DEVICE_ID}")
def update_device():
    payload = request.get_json(silent=True)

    if not isinstance(payload, dict):
        return jsonify({
            "erro": "Corpo da requisicao deve ser um objeto JSON.",
            "student_id": STUDENT_ID
        }), 400

    nome = payload.get("nome")
    if not isinstance(nome, str) or not nome.strip():
        return jsonify({
            "erro": "Campo obrigatorio ausente ou invalido: nome.",
            "device_id": DEVICE_ID,
            "student_id": STUDENT_ID
        }), 400

    return jsonify({
        "mensagem": "Dispositivo atualizado.",
        "device_id": DEVICE_ID,
        "nome": nome.strip(),
        "student_id": STUDENT_ID
    }), 200


@app.get("/api/v1/summary")
def iot_summary():
    """Retorna o resumo consolidado dos eventos recebidos pelo pipeline."""
    return jsonify(get_summary()), 200


@app.get("/api/v1/quarantine")
def iot_quarantine():
    """Lista eventos inválidos isolados, sem expor segredos ou credenciais."""
    events = get_quarantine_events()
    return jsonify({
        "student_id": STUDENT_ID,
        "device_id": DEVICE_ID,
        "total": len(events),
        "events": events,
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")), debug=False)
