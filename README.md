<div align="center">
  <img src="assets/instituto-hardware-br.webp" alt="Instituto Hardware BR" width="250">
  <br><br>
  <img src="assets/simbolo-projeto.webp" alt="Símbolo do projeto" width="560">
  <h1>Labs de Computação em Nuvem</h1>
  <p><strong>Identificação: 1619</strong></p>
</div>

# Módulo 4 - Computação em Nuvem

Este repositório reúne quatro atividades práticas. Cada Lab mostra uma parte do trabalho: primeiro a API, depois os testes, em seguida o Docker e, por último, a comunicação com sensores.

## Lab 1 — Criando a API (Módulo 4.2)

Neste primeiro Lab, foi criada uma API usando Python e Flask. Pense nela como uma porta de entrada: outro programa faz um pedido e a API responde.

O arquivo principal é o `app.py`. Nele estão os endereços que a aplicação atende:

- **`GET /health`**: informa se a API está funcionando e mostra o identificador `1619`.
- **`PUT /api/v1/devices/device-1619`**: recebe o nome de um dispositivo e confere se o pedido está correto.
- **`/`**: abre uma página simples com os endereços disponíveis.

Quando o pedido de atualização não contém um nome válido, a API responde **HTTP 400**. Quando os dados estão corretos, responde **HTTP 200**. Isso ajuda a perceber quando alguém enviou uma informação errada, em vez de mostrar que tudo deu certo.

**Arquivos usados nesta etapa**

- `app.py`: contém a API e as respostas de cada endereço.
- `.gitignore`: evita enviar para o GitHub arquivos locais, ambientes virtuais e configurações que não devem ser compartilhadas.
- `evidencia_curl_1619.txt`: guarda os resultados dos testes feitos com o comando `curl`.
- `requirements.txt`: lista as bibliotecas necessárias para executar o projeto.

## Lab 2 — Conferindo o código automaticamente (Módulo 4.3)

Depois de criar a API, foi preciso conferir se ela continuava funcionando quando o código recebia alterações.

O arquivo `test_app.py` faz testes automáticos. Ele verifica se a API responde, se recusa uma atualização sem o campo `nome` e se aceita uma atualização com esse campo preenchido. Também confere se a página inicial abre.

O arquivo `.github/workflows/ci.yml` diz ao GitHub Actions o que fazer quando há uma alteração no repositório: preparar o Python, instalar as bibliotecas, conferir os arquivos e executar os testes.

Na prática, isso evita depender apenas de uma conferência manual. Quando algum teste não passa, o GitHub mostra a execução com erro. Quando todos passam, a execução fica verde.

**Arquivos usados nesta etapa**

- `test_app.py`: contém os testes da API.
- `.github/workflows/ci.yml`: configura a verificação automática no GitHub.
- `render.yaml`: guarda as informações usadas para publicar a API no Render, como a instalação das bibliotecas, o comando que inicia o serviço e o endereço usado para verificar se ele está funcionando.

## Lab 3 — Colocando a API em um container (Módulo 4.4)

Neste Lab, a aplicação foi preparada para rodar dentro de um container Docker. Um container reúne o programa e o que ele precisa para funcionar, deixando a execução mais organizada e fácil de repetir em outro computador.

O `Dockerfile` começa com uma versão enxuta do Python, instala as bibliotecas e copia os arquivos necessários. Ele também cria o usuário `app1619` e configura a aplicação para rodar com esse usuário, sem usar o administrador do sistema (root).

O arquivo `.dockerignore` informa quais arquivos não precisam entrar na imagem, como a pasta do Git, ambientes virtuais, arquivos locais e bancos de dados de teste.

**Arquivos usados nesta etapa**

- `Dockerfile`: ensina o Docker a montar a imagem da aplicação.
- `.dockerignore`: deixa de fora arquivos que não precisam fazer parte da imagem.
- `docker-compose.yml`: reúne as configurações para iniciar os containers que trabalham juntos.
- `requirements.txt`: informa quais bibliotecas Python devem ser instaladas.

## Lab 4 — Recebendo e tratando mensagens dos sensores (Módulo 4.6)

Neste Lab, o projeto passa a receber mensagens que simulam dados enviados por sensores. A comunicação é feita por MQTT, uma forma leve de trocar mensagens entre equipamentos e programas.

O caminho da mensagem funciona assim:

1. O `simulator.py` cria e envia seis mensagens de teste.
2. O Mosquitto recebe essas mensagens pelo MQTT.
3. O `consumer.py` fica ouvindo o canal e recebe o que foi enviado.
4. O programa confere os dados antes de guardar o resultado.
5. A API mostra um resumo do que aconteceu.

Entre as seis mensagens, quatro são diferentes e válidas. Uma repete um evento que já foi recebido e a outra contém um valor inválido. A repetida não é contada como um novo evento processado. A mensagem com erro fica separada para consulta.

**Arquivos usados nesta etapa**

- `simulator.py`: cria e envia as mensagens de teste.
- `consumer.py`: recebe as mensagens pelo MQTT e chama o processamento.
- `mosquitto/mosquitto.conf`: contém a configuração do servidor MQTT.
- `pipeline/demo.py`: prepara as mensagens usadas na demonstração.
- `pipeline/validator.py`: confere se os campos, o dispositivo, o tipo e o valor da medição estão corretos.
- `pipeline/processor.py`: processa os eventos, reconhece repetições e separa os inválidos.
- `pipeline/database.py`: guarda as mensagens recebidas, os eventos processados e os que ficaram separados.
- `scripts/wait_for_summary.py`: espera o processamento terminar e confere se os números finais estão corretos.
- `docker-compose.yml`: inicia o Mosquitto, o consumidor, a API e o simulador.

No fim do teste, o resultado esperado é:

| Resultado | Quantidade |
|---|---:|
| Mensagens recebidas | 6 |
| Processadas | 4 |
| Repetida ignorada | 1 |
| Inválida separada | 1 |

## Consultar o resultado

A API também permite conferir o que aconteceu:

| Endereço | O que mostra |
|---|---|
| [Página inicial](https://iot-lab4-1619.onrender.com/) | Apresenta os endereços disponíveis. |
| [Saúde da API](https://iot-lab4-1619.onrender.com/health) | Informa se o serviço está funcionando. |
| [Resumo das mensagens](https://iot-lab4-1619.onrender.com/api/v1/summary) | Mostra quantas mensagens foram recebidas, processadas, repetidas e separadas. |
| [Mensagens separadas](https://iot-lab4-1619.onrender.com/api/v1/quarantine) | Mostra as mensagens que tinham algum problema. |

A publicação no Render usa dados de demonstração. O teste completo com MQTT, Docker e as seis mensagens é executado localmente.

## Como executar os testes no computador

É necessário ter o Docker Desktop instalado. Abra o PowerShell na pasta do projeto e execute:

~~~powershell
docker compose down -v
docker compose up --build -d mosquitto consumer api
docker compose run --rm simulator
python scripts/wait_for_summary.py
~~~

O primeiro comando apaga os dados da execução anterior. Isso permite começar o teste do zero. Depois, os serviços são iniciados, as seis mensagens são enviadas e o último comando espera o resultado.

Para consultar o resumo:

~~~powershell
curl.exe http://localhost:8080/api/v1/summary
~~~

Para rodar os testes automáticos da API e do processamento:

~~~powershell
python -m pip install -r requirements.txt
python -m pytest -v
~~~

## Identificação

O número `1619` aparece nos nomes dos serviços, nos dispositivos e nos testes deste projeto.
