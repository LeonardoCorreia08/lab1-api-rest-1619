# Lab 1 — API REST Flask (identificação 1619)

API REST stateless de demonstração, com identificação `1619`.

## Requisitos
- Python 3
- Flask

## Executar no Cloud Shell

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install Flask
python app.py
```

Mantenha esse terminal aberto. Em outra aba do Cloud Shell, execute os testes abaixo.

## Testes `curl -v`

```bash
curl -v http://127.0.0.1:8080/health 2>&1 | tee evidencia_curl_1619.txt

curl -v -X PUT   http://127.0.0.1:8080/api/v1/devices/device-1619   -H "Content-Type: application/json"   -H "X-Student-ID: 1619"   -d '{"status":"ativo"}'   2>&1 | tee -a evidencia_curl_1619.txt
```

O segundo teste omite intencionalmente o campo `nome` e deve retornar HTTP 400.
Guarde o arquivo `evidencia_curl_1619.txt` gerado no próprio Cloud Shell; não
substitua a saída por texto digitado manualmente.


