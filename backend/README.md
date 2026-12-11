# Backend

Django REST Framework provides the HTTP API, PostgreSQL stores the data, and Django Channels broadcasts changes to connected dashboards.

## Run locally

Use Python 3.12+ and a running PostgreSQL server. The checked-in settings target a local database on `127.0.0.1:5432`.

1. Open `psql` as a PostgreSQL administrator, then create the local role and database. These credentials match the development settings.

   ```sql
   CREATE ROLE crd_hantering WITH LOGIN PASSWORD 'crd_user_123456';
   CREATE DATABASE crd_hantering OWNER crd_hantering;
   ```

2. From the repository root, create a Python virtual environment.

   ```sh
   python -m venv env
   ```

   Use `python3` if that is how your Python 3 installation is named. Activate the environment for your shell.

   | Shell | Command |
   | --- | --- |
   | Bash or Zsh | `source env/bin/activate` |
   | PowerShell | `env\Scripts\Activate.ps1` |
   | Windows Command Prompt | `env\Scripts\activate.bat` |

3. Install the dependencies, apply the checked-in migrations, and start the backend.

   ```sh
   python -m pip install "Django>=5.2,<5.3" daphne django-filter djangorestframework drf-spectacular channels django-cors-headers "psycopg[binary]"
   cd backend/src
   python manage.py migrate
   python manage.py runserver 127.0.0.1:8000
   ```

The application is configured for local development. Use a disposable database for the demo because the development seed and reset routes replace or clear its records. [Dashboard demo](../README.md#run-the-demo)

## API reference

| Resource | Local URL |
| --- | --- |
| Requirements | [`/api/requirements/`](http://127.0.0.1:8000/api/requirements/) |
| Products | [`/api/products/`](http://127.0.0.1:8000/api/products/) |
| Tags | [`/api/tags/`](http://127.0.0.1:8000/api/tags/) |
| Swagger UI | [`/api/schema/swagger/`](http://127.0.0.1:8000/api/schema/swagger/) |
| ReDoc | [`/api/schema/redoc/`](http://127.0.0.1:8000/api/schema/redoc/) |
| WebSocket | `ws://127.0.0.1:8000/ws/gateway/` |

The requirements endpoint accepts comma-separated IDs for `product`, `tag`, and `architecture`, and values such as `MUST,SHOULD` for `importance`.

## API tests

The tests cover requirement creation, validation, architecture links, product filtering, and deletion. From `backend/src`, with the virtual environment active and PostgreSQL running, run:

```sh
python manage.py test crd
```

Django creates a temporary PostgreSQL database for the tests. If the local role lacks permission to create it, run `ALTER ROLE crd_hantering CREATEDB;` as the PostgreSQL administrator.
