# Hubbi Task

## 1. Configuração e Execução do Ambiente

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

### 🧠 Observações
- Certifique-se de que o **Redis** esteja em execução antes de iniciar o projeto.  
- Utilize `python manage.py createsuperuser` para criar um usuário administrador.
