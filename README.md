# 🌤️ Projeto ETL - Open Weather

Projeto de estudos focado no desenvolvimento de um pipeline de dados (ETL) utilizando Python, Apache Airflow, Docker e PostgreSQL. O objetivo é extrair dados meteorológicos da API do OpenWeather, transformá-los e carregá-los em um banco de dados relacional.

## 🚀 Arquitetura e Fluxo de Dados

O pipeline consiste nas seguintes etapas:
1. **Extract (`src/extract_data.py`)**: Consome a OpenWeather API para obter dados climáticos atuais (configurado para a cidade do Rio de Janeiro).
2. **Transform (`src/transform_data.py`)**: Utiliza a biblioteca `pandas` para converter e normalizar o JSON de resposta, descompactar dados aninhados (como o detalhamento do clima), remover colunas desnecessárias, renomear campos e tratar fusos horários para `America/Sao_Paulo`.
3. **Load (`src/load_data.py`)**: Carrega os dados transformados e salvos temporariamente em um banco de dados PostgreSQL local utilizando `SQLAlchemy`.

A orquestração e o agendamento de todo o fluxo são feitos pelo **Apache Airflow 3** através da DAG configurada em `dags/weather_dag.py`.

## 🛠️ Tecnologias Utilizadas
- **Linguagem**: Python 3.12+
- **Manipulação de Dados**: Pandas
- **Orquestração**: Apache Airflow 3 (Task Flow API)
- **Banco de Dados**: PostgreSQL
- **Infraestrutura**: Docker & Docker Compose

## 📂 Estrutura do Projeto
- `config/`: Arquivos de configuração e variáveis de ambiente (ex: `.env`).
- `dags/`: Contém o script de orquestração do Airflow (`weather_dag.py`).
- `data/`: Diretório persistido para armazenar dados intermediários em formato JSON e Parquet.
- `database-compose/`: Contém o `docker-compose.yml` para criar o banco de dados PostgreSQL de destino.
- `src/`: Módulos em Python com a lógica isolada de Extração, Transformação e Carga.
- `docker-compose.yaml`: Arquivo do Apache Airflow para subir toda a sua infraestrutura (Worker, Scheduler, Webserver, Redis, etc).
- `main.py`: Script para execução manual e direta do pipeline (standalone).

## ⚙️ Como Executar

### 1. Pré-requisitos
- Ter o **Docker** e **Docker Compose** instalados.
- Criar uma conta e obter uma **API Key** gratuita no OpenWeather.

### 2. Configuração de Variáveis de Ambiente
Crie um arquivo chamado `.env` na pasta `config/` contendo as seguintes credenciais:
```env
API_KEY=sua_chave_api_do_openweather
USERNAME_DB=seu_usuario
PASSWORD=sua_senha
DATABASE=nome_do_banco
```

### 3. Subindo o Banco de Dados Destino
Navegue até a pasta do banco de destino e inicie o contêiner:
```bash
cd database-compose
docker-compose up -d
```
*(O banco ficará disponível na sua máquina através da porta `5439`).*

### 4. Executando via Apache Airflow
Na raiz do projeto, inicialize e inicie os serviços do Airflow:
```bash
docker-compose up -d
```
Acesse a interface do Airflow pelo navegador (geralmente em `http://localhost:8080`), procure pela DAG `weather_dag` e ative-a (toggle) para iniciar as rodadas de ETL a cada 1 hora.

### 5. Executando Manualmente (Standalone)
Para debugar ou rodar o fluxo completo diretamente via linha de comando local sem o Airflow:
```bash
python main.py
```
