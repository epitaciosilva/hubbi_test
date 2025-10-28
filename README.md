# Hubbi Task

## 📑 **Índice**

1. [Configuração e Execução do Ambiente](#configuração-e-execução-do-ambiente)  
   1.1 [Requisitos](#-requisitos)  
   1.2 [Baixando o repositório](#-baixando-o-repositório)  
   1.3 [Instalando dependências](#-instalando-dependências)  
   1.4 [Configuração do Banco de Dados](#️-configuração-do-banco-de-dados)  
   1.5 [Aplicando as migrações](#-aplicando-as-migrações)  
   1.6 [Iniciando o Servidor](#-iniciando-o-servidor)  

2. [Autenticação JWT](#-autenticação-jwt)

3. [Criação de Usuários de Teste](#-criação-de-usuários-de-teste)

4. [Execução dos Testes](#-execução-dos-testes)

5. [Execução das Tarefas Assíncronas](#️-execução-das-tarefas-assíncronas)

6. [Importação de Planilha CSV](#-importação-de-planilha-csv)

---

## Configuração e Execução do Ambiente

### 🧩 Requisitos
Certifique-se de ter os seguintes programas instalados:
- **Python 3.10**
- **PostgreSQL**
- **Poetry**
- **Redis**

---

### 📥 Baixando o repositório
```bash
git clone https://github.com/epitaciosilva/hubbi_test/
cd hubbi_test
```

---

### ⚙️ Instalando dependências
Ative o ambiente virtual e instale as dependências do projeto:
```bash
poetry shell
poetry install
```

---

### 🗄️ Configuração do Banco de Dados
Edite o arquivo `hubbi_task/settings.py` na seção `DATABASES` para configurar seu banco de dados PostgreSQL.

Exemplo de configuração:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'hubbi_django',
        'USER': 'postgres',
        'PASSWORD': 'password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

---

### 🔄 Aplicando as migrações
Crie as tabelas do banco de dados executando:
```bash
python manage.py migrate
```

---

### 🚀 Iniciando o Servidor
Para iniciar o servidor de desenvolvimento Django:
```bash
python manage.py runserver
```

O servidor estará disponível em:  
👉 [http://127.0.0.1:8000/api/schema/swagger-ui/](http://127.0.0.1:8000/api/schema/swagger-ui/)

---

## 🔐 Autenticação JWT

Para realizar a autenticação **JWT**, é necessário enviar uma requisição **POST** para o endpoint abaixo:

```
POST HOST/api/token/
```

### 📤 Exemplo de Retorno

```json
{
  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9",
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9"
}
```

O campo **`access`** é o token que deve ser utilizado para autenticar as requisições aos endpoints da API — desde que o usuário tenha permissão de acesso.

---

## 👥 Criação de Usuários de Teste

Para criar usuários de teste, execute o seguinte script:

```bash
python scripts/create_users.py --admin-password=admin_password --viewer-password=viewer_password --no-superuser
```

Esse script criará dois usuários:

| Usuário  | Tipo          | Senha configurada no script |
| -------- | ------------- | --------------------------- |
| `admin`  | Administrador | `--admin-password`          |
| `viewer` | Visualizador  | `--viewer-password`         |

---

## 🧪 Execução dos Testes

Para rodar os testes automatizados, execute o comando:

```bash
python manage.py test
```

### 🧾 Observação

Foram implementados testes automatizados para as seguintes funcionalidades:

* Listagem de autopeças
* Criação de autopeças
* Atualização de autopeças
* Remoção de autopeças
  
---

## ⚙️ Execução das Tarefas Assíncronas

Para que as tarefas assíncronas sejam executadas corretamente, é necessário que o **Redis** esteja rodando em sua máquina.

### 🧠 Passos:

1. Certifique-se de que o Redis está ativo:
   ```bash
   redis-server start
   ```

2. Execute o **Celery** com o seguinte comando:
   ```bash
   celery -A hubbi_task worker -B -l info
   ```

### ⏰ Agendamento Automático
Com o **Celery** em execução, o cron job configurado será executado **uma vez ao dia, à meia-noite**.

---

## 📥 Importação de Planilha CSV

Para importar uma planilha CSV com dados de peças automotivas, envie o arquivo através de uma requisição **HTTP (multipart/form-data)** para o endpoint abaixo:

```
POST HOST/api/autoparts/import_csv/
```

### 🧩 Exemplo de Requisição com `curl`

```bash
curl -X POST http://127.0.0.1:8000/api/autoparts/import_csv/   -F "file=@/caminho/para/arquivo.csv"
```

---

### ✅ Observações

- O arquivo deve estar no formato **CSV** válido.  
- Os dados precisam estar configurados na seguinte ordem: nome, preço, quantidade, descrição (os nomes podem ser diferentes, mas a ordem não).
- Na pasta `dataload` contém um arquivo de exemplo para teste.
- O processo de importação é assíncrono — o Celery tratará a tarefa em segundo plano.
