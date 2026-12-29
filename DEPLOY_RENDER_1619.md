# Publicação da API IoT — 1619

Este serviço publica o resumo do Lab 4 em `GET /api/v1/summary`. O Blueprint `render.yaml` configura a API Flask com Gunicorn e ativa um cenário demonstrativo determinístico usando o mesmo validador, processador idempotente e banco SQLite do projeto.

## Publicar

1. Abra o repositório `LeonardoCorreia08/lab1-api-rest-1619` no Render.
2. No Render, escolha **New > Blueprint** e conecte o repositório.
3. Selecione a branch `main`.
4. Revise o serviço `iot-lab4-1619` e aplique o Blueprint.
5. Após o deploy ficar saudável, consulte `https://SEU-SERVICO.onrender.com/api/v1/summary`.

O endereço final será fornecido pelo Render; ele não pode ser presumido antes da criação do serviço.

## Resposta esperada

O endpoint deve retornar os contadores do cenário: 6 mensagens recebidas, 4 eventos processados, 1 duplicado ignorado e 1 inválido em quarentena. O JSON deve ser obtido diretamente do endpoint publicado para compor a evidência da atividade.

**Observação sobre o plano gratuito:** o sistema de arquivos local do serviço Render Free é efêmero e é perdido em reinicializações, redeploys e suspensão por inatividade. Por isso, esta publicação recria o cenário de demonstração na inicialização. Ela serve para conferir o JSON do Lab 4; não deve ser usada como armazenamento durável de produção. Consulte as limitações do plano gratuito na documentação oficial do Render.

## Pipeline MQTT completo no computador

Use Docker Desktop/Engine com o plugin Docker Compose v2. No terminal, execute na raiz do repositório:

```bash
docker compose down -v
docker compose up --build -d mosquitto consumer api

# Executa o simulador uma única vez e preserva sua saída bruta.
docker compose run --rm simulator > logs_ingestao_1619.txt 2>&1

# Espera a API refletir as seis tentativas antes de salvar o log do consumidor.
python - <<'PY'
import json
import time
import urllib.request

url = "http://localhost:8080/api/v1/summary"
deadline = time.monotonic() + 30
while time.monotonic() < deadline:
    with urllib.request.urlopen(url, timeout=3) as response:
        summary = json.load(response)
    if summary["total_received"] == 6:
        break
    time.sleep(0.5)
else:
    raise SystemExit(f"Consumidor não concluiu seis mensagens: {summary}")
print(json.dumps(summary, indent=2, ensure_ascii=False))
PY

docker compose logs --no-color consumer > logs_processamento_1619.txt

# Confere o resumo e o isolamento de inválidos.
curl -sS -H "X-Student-ID: 1619" http://localhost:8080/api/v1/summary
curl -sS -H "X-Student-ID: 1619" http://localhost:8080/api/v1/quarantine
```

O comando `docker compose down -v` remove o volume SQLite anterior para que a demonstração comece limpa. Os dois arquivos de log são capturas diretas das saídas dos containers. Preserve esses arquivos sem editar ao entregar. O log de ingestão contém as seis publicações confirmadas; o log de processamento deve apresentar quatro linhas `PROCESSED`, uma `DUPLICATE_IGNORED` e uma `INVALID_QUARANTINED`.

A publicação no Render disponibiliza a API e o resumo demonstrativo. A mensageria MQTT ponta a ponta é executada no Docker Compose, com o broker acessível apenas pela rede interna do Compose; não exponha um broker anônimo à internet.
