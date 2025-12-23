# Backend Setup Guide

This guide provides step-by-step instructions to configure and run the Django backend server on Windows, macOS, or Linux.

## Prerequisites

Before you begin, ensure you have the following installed on your system:

- **Python 3.10+** - [Download Python](https://www.python.org/downloads/)
- **PostgreSQL 15 or higher** - [Download PostgreSQL](https://www.postgresql.org/download/)
- **Node.js and npm** (for frontend testing) - [Download Node.js](https://nodejs.org/)

---

## Step 1: PostgreSQL Database Setup

### 1.1 Install PostgreSQL
Download and install PostgreSQL 15 or higher for your operating system.

### 1.2 Create Database and User

#### Windows (Command Prompt or PowerShell)
```cmd
psql -U postgres
```

#### macOS and Linux (Terminal)
```bash
sudo -u postgres psql
```

Once inside the PostgreSQL prompt, run these commands:

```sql
CREATE DATABASE crd_hantering;
CREATE USER crd_hantering WITH PASSWORD 'crd_user_123456';
ALTER ROLE crd_hantering SET client_encoding TO 'utf8';
ALTER ROLE crd_hantering SET default_transaction_isolation TO 'read committed';
ALTER ROLE crd_hantering SET default_transaction_deferrable TO on;
ALTER ROLE crd_hantering SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE crd_hantering TO crd_hantering;
\c crd_hantering
CREATE SCHEMA IF NOT EXISTS public;
```

Exit the PostgreSQL prompt by typing `\q` and pressing Enter.

**Note:** Make sure PostgreSQL is accessible from your command line. You may need to add PostgreSQL to your system PATH.

---

## Step 2: Python Virtual Environment Setup

Navigate to the project root directory in your terminal/command prompt.

### 2.1 Create Virtual Environment

#### Windows
```cmd
python -m venv env
```

#### macOS and Linux
```bash
python3 -m venv env
```

### 2.2 Activate Virtual Environment

#### Windows (Command Prompt)
```cmd
env\Scripts\activate
```

#### macOS and Linux
```bash
source env/bin/activate
```

You should see `(env)` at the beginning of your terminal prompt when activated.

### 2.3 Install Python Dependencies

With the virtual environment activated, navigate to the backend directory:

```bash
cd backend/src
```

Install all required packages:

```bash
pip install daphne django-filter djangorestframework drf-spectacular channels django-cors-headers
```

Verify installation completed successfully before proceeding.

---

## Step 3: Django Database Migrations

Ensure you are in the `backend/src/` directory with the virtual environment activated.

### 3.1 Create Migrations
```bash
python manage.py makemigrations
```

### 3.2 Apply Migrations
```bash
python manage.py migrate
```

This will apply all database migrations to your PostgreSQL database.

---

## Step 4: Run the Django Development Server

With the virtual environment still activated and in the `backend/src/` directory, start the server:

```bash
python manage.py runserver
```

You should see output similar to:

```
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
December 23, 2025 - 15:07:20
Django version 5.2.8, using settings 'main.settings'
Starting ASGI/Daphne version 4.2.1 development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK (Windows) or CTRL-C (macOS/Linux).
```

---

## Step 5: Access the API

### 5.1 View API Documentation

With the backend server running, open your web browser and navigate to:

- **ReDoc Documentation:** http://127.0.0.1:8000/api/redoc
- **Swagger Documentation:** http://127.0.0.1:8000/api/swagger

These pages provide comprehensive API endpoint documentation.

### 5.2 Test with Frontend Demo (Optional)

To test the API with the Vue frontend demo:

1. **Open a new terminal window** (keep the backend server running)

2. **Navigate to the frontend directory:**
   ```bash
   cd frontend
   ```

3. **Install Node.js dependencies** (first time only):
   ```bash
   npm install
   ```

4. **Start the frontend development server:**
   ```bash
   npm run dev
   ```

5. You should see output similar to:
   ```
   VITE v7.2.2  ready in 1408 ms

   ➜  Local:   http://localhost:5173/
   ➜  Network: http://192.168.56.1:5173/
   ➜  Vue DevTools: Open http://localhost:5173/__devtools__/ as a separate window
   ```

6. **Access the frontend** at http://localhost:5173

---

## Troubleshooting

### PostgreSQL Connection Issues
- **Windows:** Ensure PostgreSQL is added to your system PATH environment variable
- **macOS/Linux:** If you see permission errors, use `sudo` when running `psql` commands
- Verify credentials match: username `crd_hantering`, password `crd_user_123456`

### Virtual Environment Not Activating
- Ensure the virtual environment was created successfully in the project root
- Check that you're using the correct activation script for your operating system

### Port Already in Use
- Backend server uses port 8000 by default
- Frontend server uses port 5173 by default
- If ports are unavailable, you can specify a different port: `python manage.py runserver 8001`

### Module Import Errors
- Ensure the virtual environment is activated
- Reinstall dependencies

---

## Next Steps

- Review API documentation at the ReDoc/Swagger endpoints
- Check the [main README](../../README.md) for project overview
- Consult [Django documentation](https://docs.djangoproject.com/) for framework-specific questions

Then you can open a new tab in the browser and enter the following path ` http://localhost:5173/test`. You should see a simple interface that allows adding new products, tags, and requirements. Feel free to look at the code to see how we use the different endpoints.
