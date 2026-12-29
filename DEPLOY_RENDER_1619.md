# Publicação da API IoT — 1619

Este serviço publica o resumo do Lab 4 em `GET /api/v1/summary`. O Blueprint `render.yaml` configura a API Flask com Gunicorn e ativa um cenário demonstrativo determinístico usando o mesmo validador, processador idempotente e banco SQLite do projeto.

## Publicar

1. Envie a branch `feature/lab4-iot-pipeline-1619` para o GitHub e abra o repositório no Render.
2. No Render, escolha **New > Blueprint** e conecte `LeonardoCorreia08/lab1-api-rest-1619`.
3. Selecione a branch `feature/lab4-iot-pipeline-1619` (ou a `main` depois de integrar a implementação).
4. Revise o serviço `iot-lab4-1619` e aplique o Blueprint.
5. Após o deploy ficar saudável, consulte `https://SEU-SERVICO.onrender.com/api/v1/summary`.

O endereço final será fornecido pelo Render; ele não pode ser presumido antes da criação do serviço.

## Resposta esperada

O endpoint deve retornar os contadores do cenário: 6 mensagens recebidas, 4 eventos processados, 1 duplicado ignorado e 1 inválido em quarentena. O JSON deve ser obtido diretamente do endpoint publicado para compor a evidência da atividade.

## Pipeline MQTT completo no computador

A execução integrada com Mosquitto, simulador e consumidor é realizada com Docker Compose:

```bash
docker compose down -v
docker compose up --build -d

docker compose ps
docker compose logs --no-color simulator > logs_ingestao_1619.txt
docker compose logs --no-color consumer > logs_processamento_1619.txt
curl -sS http://localhost:8080/api/v1/summary
```

O comando `docker compose down -v` remove o volume SQLite anterior para que a demonstração comece limpa. Os dois arquivos de log são capturas diretas da saída dos containers. Preserve esses arquivos sem editar ao entregar.

A publicação no Render disponibiliza a API e o resumo demonstrativo. A mensageria MQTT ponta a ponta é executada no Docker Compose, com o broker acessível apenas pela rede interna do Compose; não exponha um broker anônimo à internet.
