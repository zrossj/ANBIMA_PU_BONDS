Projeto de webscraping utilizando selenium para consultar as cotações de títulos da dívida pública brasileira (NTN-B e LTN) e armazenar em banco de dados. 


TAGS:
- Webscraping
- Docker
- Postgres
- Python
- Bash

Bibliotecas:
- pandas
- selenium 
- bs4
- SQLAlchemy
- psycopg2
- requests
- Flask
- jproperties
 

COMO FUNCIONA:

Esse projeto possui 2 serviços rodando em Docker - o primeiro é um Python que mantem ativo uma API (Flask) com exposição ao Host. O segundo é um banco de dados em Postgres para armazenamento. 
Quando a Flask API recebe um POST devido, o container em Python executa um script de webscraping com Selenium, captura os dados, trata e armazena no Postgres. 


COMO RODAR:

1. pip install -r requirements.txt --> para instalar as dependencias locais.
2. Configure os arquivos .env para especificar as seguintes variaveis (banco de dados e driver do selenium): 

/DockerPy/.env
    selenium_path = /usr/local/bin/geckodriver 
    user = 
    password = 
    db = 
    host = 
    port = 5432

.env root:
    db_host = localhost
    db_port = 
    POSTGRES_USER = 
    POSTGRES_PASSWORD = 
    db_database = 
    db_port_localhost_to_container = 5444

3. Use o comando <docker-compose up --build -d> para construir as images do python e inicializar os containers (Python e Postgres); 
4. Com os containers inicializados, chame o script 'post.py' -> ele enviará um post para o webhook no container para executar o script principal;
5. Após a execução, você pode acessar o banco de dados no container para verificar se a tabela foi criada: use <docker exec -it tesourdireto_postgres psql -U foo> para acessar o container do Postgres ou execute o notebook 'query_db' que irá ler da base de dados e transformar em um DataFrame.
6. Em caso de falha, os logs do script podem ser lidos no container do python ("app.log" file): <docker exec -it anbima_python cat app.log>. O script 'post.py' também gera um log com a mensagem de retorno da API e salva no arquivo 'post-return.txt'.



Documentação suporte:

    https://docs.sqlalchemy.org/en/20/core/engines.html
    https://www.docker.com/
    https://flask.palletsprojects.com/en/stable/
    https://airflow.apache.org/docs/apache-airflow/stable/index.html

