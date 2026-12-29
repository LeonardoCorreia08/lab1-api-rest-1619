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

**Observação sobre o plano gratuito:** o sistema de arquivos local do serviço Render Free é efêmero e é perdido em reinicializações, redeploys e suspensão por inatividade. Por isso, esta publicação recria o cenário de demonstração na inicialização. Ela serve para conferir o JSON do Lab 4; não deve ser usada como armazenamento durável de produção.

## Pipeline MQTT completo no computador — Windows PowerShell

Use Docker Desktop com Docker Compose v2. Abra o PowerShell na pasta raiz do repositório e execute:

```powershell
docker compose down -v
docker compose up --build -d mosquitto consumer api

# Publica as seis mensagens uma única vez e guarda a saída original.
docker compose run --rm simulator *> logs_ingestao_1619.txt

# Espera o consumidor processar todas as mensagens (falha se não concluir).
python scripts/wait_for_summary.py

# Guarda os logs originais do consumidor.
docker compose logs --no-color consumer *> logs_processamento_1619.txt

# Guarda a resposta JSON da API local sem alterar seu conteúdo.
curl.exe -sS -H "X-Student-ID: 1619" http://localhost:8080/api/v1/summary -o resposta_api_local_1619.json

# Confere a resposta no terminal.
Get-Content resposta_api_local_1619.json
```

O comando `docker compose down -v` remove o volume SQLite anterior para que a demonstração comece limpa. Os arquivos de log são capturas diretas das saídas dos containers. Preserve esses arquivos sem editar ao entregar. O log de ingestão contém as seis publicações confirmadas; o log de processamento deve apresentar quatro linhas `PROCESSED`, uma `DUPLICATE_IGNORED` e uma `INVALID_QUARANTINED`.

Depois de publicar no Render, capture também a resposta real do endpoint público:

```powershell
curl.exe -sS -H "X-Student-ID: 1619" https://SEU-SERVICO.onrender.com/api/v1/summary -o resposta_api_publicada_1619.json
Get-Content resposta_api_publicada_1619.json
```

Substitua `SEU-SERVICO` pelo subdomínio criado pelo Render. Não entregue a URL ilustrativa.

A publicação no Render disponibiliza a API e o resumo demonstrativo. A mensageria MQTT ponta a ponta é executada no Docker Compose, com o broker acessível apenas pela rede interna do Compose; não exponha um broker anônimo à internet.
