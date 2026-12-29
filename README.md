<div align="center">
  <img src="assets/instituto-hardware-br.webp" alt="Instituto Hardware BR" width="250">
  <br><br>
  <img src="assets/simbolo-projeto.webp" alt="Símbolo do projeto" width="560">
  <h1>Lab 4 - Atividades práticas de Computação em Nuvem</h1>
  <p><strong>Identificação: 1619</strong></p>
</div>

## Módulo 4 - Computação em Nuvem

Este repositório reúne atividades práticas de quatro partes do Módulo 4:

| Módulo | Tema | O que é praticado neste projeto |
|---|---|---|
| **4.2** | Arquiteturas Distribuídas, Versionamento e APIs REST | Criação da API em Flask, uso de rotas HTTP e controle do código pelo GitHub. |
| **4.3** | VMs, Serverless e Estratégias de Deploy | Publicação da API na internet usando o Render. |
| **4.4** | Docker, Containerização de Aplicações e Registries | Montagem e execução dos serviços em containers com Docker Compose. |
| **4.6** | IoT, Mensageria e Pipelines de Dados em Nuvem | Envio de mensagens por MQTT, leitura pelo consumidor, validação e armazenamento dos resultados. |

A atividade de cada módulo tem um foco próprio. As seções abaixo mostram como essas partes aparecem no projeto.

## Como este Lab se diferencia do projeto final

Este repositório registra as atividades práticas dos módulos 4.2, 4.3, 4.4 e 4.6. O foco é mostrar como criar e publicar uma API, executar os serviços com Docker e receber mensagens de sensores usando MQTT.

O **HealthSense AI** é outro projeto: ele corresponde ao **Módulo 4.7 - Projeto Final Integrador**. Nele, os conhecimentos são reunidos em uma solução de acompanhamento ambiental com painel, API, banco de dados, processamento de mensagens e análise de medições.

- [Abrir o projeto final HealthSense AI](https://github.com/LeonardoCorreia08/HealthSense_AI)

## Sobre este Lab

O sistema recebe mensagens que simulam informações enviadas por sensores. Ele confere os dados, guarda as mensagens válidas e separa as que têm erro.

Também há uma API REST para consultar o funcionamento do serviço, ver o resultado do processamento e testar a atualização de um dispositivo.

## O que acontece com as mensagens

O teste envia seis mensagens:

- Quatro mensagens são aceitas e guardadas.
- Uma mensagem repetida é identificada e não é processada novamente.
- Uma mensagem com erro é separada para consulta.

O resultado esperado é: **6 recebidas, 4 processadas, 1 repetida e 1 inválida**.

## Tecnologias usadas

- **Python e Flask:** criam a API.
- **MQTT e Mosquitto:** recebem e enviam mensagens.
- **SQLite:** guarda os resultados.
- **Docker:** executa os serviços em containers.
- **GitHub Actions:** roda os testes quando o código muda.
- **Render:** publica a API na internet.

## Acessar a API publicada

[**Abrir a API no Render**](https://iot-lab4-1619.onrender.com)

Endereços disponíveis:

| Endereço | O que faz |
|---|---|
| <code>/</code> | Abre a página inicial. |
| <code>/health</code> | Informa se a API está funcionando. |
| <code>/api/v1/summary</code> | Mostra o resultado das mensagens recebidas. |
| <code>/api/v1/quarantine</code> | Lista as mensagens que tinham erro. |

Para testar a atualização de um dispositivo, use o endereço:

<code>PUT /api/v1/devices/device-1619</code>

Envie um JSON com o campo <code>nome</code>. Exemplo no PowerShell:

~~~powershell
$corpo = @{ nome = "Sensor simulado 1619" } | ConvertTo-Json
Invoke-RestMethod -Method Put -Uri "http://localhost:8080/api/v1/devices/device-1619" -Headers @{"X-Student-ID" = "1619"} -ContentType "application/json" -Body $corpo
~~~

## Executar no computador

É necessário ter o Docker Desktop instalado.

Abra o PowerShell na pasta do projeto e execute:

~~~powershell
docker compose down -v
docker compose up --build -d mosquitto consumer api
docker compose run --rm simulator
python scripts/wait_for_summary.py
~~~

O primeiro comando limpa os dados da execução anterior. Use-o quando quiser começar um teste do zero.

Para consultar o resultado:

~~~powershell
curl.exe http://localhost:8080/api/v1/summary
~~~

O resumo deve mostrar os números indicados acima.

## Testes

Com o Python instalado, execute:

~~~powershell
python -m pip install -r requirements.txt
python -m pytest -v
~~~

O GitHub Actions também executa os testes quando há alterações no projeto.

## Publicação no Render

A API está publicada em [https://iot-lab4-1619.onrender.com](https://iot-lab4-1619.onrender.com).

A versão gratuita pode ficar pausada quando não recebe acessos por algum tempo. Ao iniciar, ela prepara novamente os dados de demonstração. O teste completo com MQTT e Docker deve ser executado no computador.
