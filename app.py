from flask import Flask, jsonify, request

app = Flask("api-rest-1619")

STUDENT_ID = "1619"
DEVICE_ID = "device-1619"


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


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=False)
