# Lab Hbr exercicio modulo 1 e 2  

# API REST Flask  Lab 1

API REST stateless implementada em Python com Flask. O projeto disponibiliza uma rota de verificação de saúde e uma rota para validar a atualização de um dispositivo identificado pelo código acadêmico `1619`.

## Identificação

- Identificador: `1619`
- Serviço: `api-rest-1619`
- Dispositivo: `device-1619`

## Tecnologias

- Python 3.12 ou compatível
- Flask 3.x
- pytest (testes automatizados)
- GitHub Actions (integração contínua)

## Execução

Criação e ativação do ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instalação das dependências e inicialização da API:

```bash
pip install Flask
python app.py
```

A aplicação inicia em `http://127.0.0.1:8080`.

## Endpoints

### Verificação de saúde

`GET /health`

Retorna HTTP 200 e um objeto JSON com o estado da API, o nome do serviço e o identificador `1619`.

### Atualização de dispositivo

`PUT /api/v1/devices/device-1619`

Recebe um objeto JSON com o campo obrigatório `nome`.

- Corpo inválido ou campo `nome` ausente, vazio ou inválido: HTTP 400.
- Campo `nome` válido: HTTP 200.

Exemplo de requisição válida:

```bash
curl -i -X PUT http://127.0.0.1:8080/api/v1/devices/device-1619 \
  -H "Content-Type: application/json" \
  -H "X-Student-ID: 1619" \
  -d '{"nome":"Sensor simulado 1619"}'
```

## Testes da API

Com a aplicação em execução, os comandos abaixo verificam a rota de saúde e a validação de uma requisição PUT sem o campo obrigatório `nome`:

```bash
curl -v http://127.0.0.1:8080/health 2>&1 | tee evidencia_curl_1619.txt
```

```bash
curl -v -X PUT \
  http://127.0.0.1:8080/api/v1/devices/device-1619 \
  -H "Content-Type: application/json" \
  -H "X-Student-ID: 1619" \
  -d '{"status":"ativo"}' \
  2>&1 | tee -a evidencia_curl_1619.txt
```

Resultados esperados: HTTP 200 para `GET /health` e HTTP 400 para o PUT sem `nome`. O arquivo `evidencia_curl_1619.txt` registra a saída dos comandos executados.

Os testes automatizados estão em `test_app.py` e são executados pelo fluxo definido em `.github/workflows/ci.yml` a cada push na branch `main` e em solicitações de pull request direcionadas a essa branch.

## Estrutura do repositório

- `app.py`: implementação dos endpoints da API.
- `test_app.py`: testes automatizados das respostas e validações.
- `.github/workflows/ci.yml`: configuração da integração contínua no GitHub Actions.
- `.gitignore`: exclusões de arquivos locais e ambientes virtuais.
- `evidencia_curl_1619.txt`: registro dos testes manuais com curl.
- `README.md`: documentação do projeto.

Ambientes virtuais, arquivos de configuração local e credenciais não fazem parte do versionamento.

## Escopo e segurança

A aplicação utiliza dados simulados e não depende de credenciais externas. A rota PUT valida a requisição e retorna a resposta correspondente, mas não persiste alterações em banco de dados. O servidor Flask embutido é utilizado para desenvolvimento e testes, não para implantação em produção.
