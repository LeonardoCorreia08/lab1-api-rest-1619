# Lab Hbr 1 — API REST Flask (identificação 1619)

API REST stateless desenvolvida em Flask para a Prática Guiada 2 (Lab 1).

## Identificação da atividade

- Identificação: `1619`
- Serviço: `api-rest-1619`
- Dispositivo: `device-1619`

## Requisitos

- Python 3.12 ou compatível
- Flask 3.x

## Executar no Google Cloud Shell

Na pasta do projeto:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install Flask
python app.py
```

A API inicia na porta `8080`. Mantenha esse terminal aberto e execute os testes em uma segunda aba do Cloud Shell.

## Endpoints

### Verificação de saúde

`GET /health`

Retorna HTTP 200 e um JSON com o estado do serviço e a identificação `1619`.

### Atualização de dispositivo

`PUT /api/v1/devices/device-1619`

O corpo JSON deve conter o campo obrigatório `nome`. Se o corpo não for um objeto JSON ou se o campo estiver ausente, vazio ou inválido, a API retorna HTTP 400. Com um nome válido, retorna HTTP 200.

## Testes com curl -v

Teste de saúde:

```bash
curl -v http://127.0.0.1:8080/health 2>&1 | tee evidencia_curl_1619.txt
```

Teste PUT inválido (omite intencionalmente o campo `nome`):

```bash
curl -v -X PUT \
  http://127.0.0.1:8080/api/v1/devices/device-1619 \
  -H "Content-Type: application/json" \
  -H "X-Student-ID: 1619" \
  -d '{"status":"ativo"}' \
  2>&1 | tee -a evidencia_curl_1619.txt
```

Resultados esperados:

- `GET /health`: HTTP 200 OK.
- `PUT` sem `nome`: HTTP 400 BAD REQUEST.

O arquivo `evidencia_curl_1619.txt` deve conter a saída bruta produzida pelos comandos no Cloud Shell. Não edite nem simule as respostas.

## Versionamento no GitHub

O repositório deve conter `app.py`, `.gitignore`, `README.md` e, para facilitar a conferência, o arquivo de evidências gerado nos testes. Não versionar ambientes virtuais, credenciais ou arquivos `.env`.

## Observação sobre segurança

Este projeto é uma demonstração acadêmica com dados simulados. O servidor Flask embutido é destinado a desenvolvimento e testes, não à implantação em produção.
