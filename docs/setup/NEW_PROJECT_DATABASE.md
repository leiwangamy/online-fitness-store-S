# New Project: Update Database Name and Password

After copying this project to a new folder, use a **new database name and password** so this copy does not conflict with the original. Follow the steps below.

---

## 1. Create your `.env` file

In the **project root** (same folder as `docker-compose.yml` and `ec2.env.example`):

**Windows (PowerShell):**
```powershell
Copy-Item ec2.env.example .env
```

**Or manually:** Copy `ec2.env.example` to a new file named `.env` in the project root.

---

## 2. Set your new database name and password

Edit `.env` and change these lines to **your own** values:

```env
# Pick a new database name (e.g. my_fitness_store_db)
POSTGRES_DB=my_fitness_store_db

# Pick a new database user (e.g. my_fitness_user)
POSTGRES_USER=my_fitness_user

# Pick a strong password (replace with your own)
POSTGRES_PASSWORD=YourNewSecurePassword123!

# Keep as-is for Docker; use localhost if running PostgreSQL on your machine
DB_HOST=db
POSTGRES_PORT=5432
```

Use a **different** database name and user than the original project so the two do not share the same database.

---

## 3. Apply the configuration

### Option A: Using Docker (recommended)

1. **If you had run Docker before** with the old project’s DB name/password, remove the old database volume so PostgreSQL starts with your new credentials:

   ```powershell
   docker compose down -v
   ```

   (`-v` removes the `postgres_data` volume so the DB is recreated.)

2. Start the stack (creates the new DB and runs migrations):

   ```powershell
   docker compose up -d
   ```

3. Check that the app and DB are running:

   ```powershell
   docker compose ps
   ```

### Option B: Running without Docker (local PostgreSQL)

1. Create the **database and user** in PostgreSQL (psql or pgAdmin):

   ```sql
   CREATE DATABASE my_fitness_store_db;
   CREATE USER my_fitness_user WITH PASSWORD 'YourNewSecurePassword123!';
   GRANT ALL PRIVILEGES ON DATABASE my_fitness_store_db TO my_fitness_user;
   ALTER DATABASE my_fitness_store_db OWNER TO my_fitness_user;
   ```

   Use the same names and password you put in `.env` for `POSTGRES_DB`, `POSTGRES_USER`, and `POSTGRES_PASSWORD`.

2. In `.env`, set:

   ```env
   DB_HOST=localhost
   ```

3. Run migrations from the project root:

   ```powershell
   python manage.py migrate
   ```

---

## 4. Verify

- **Docker:** Open http://localhost:8000 and confirm the site loads.
- **Connection test:** From project root:

  ```powershell
  python tools/test_db_connection.py
  ```

  You should see a success message and the **current database name** matching your `POSTGRES_DB` in `.env`.

---

## Summary

| What to change | Where |
|----------------|--------|
| Database name  | `POSTGRES_DB` in `.env` |
| Database user  | `POSTGRES_USER` in `.env` |
| Database password | `POSTGRES_PASSWORD` in `.env` |

Create `.env` from `ec2.env.example`, set **new** values for `POSTGRES_DB`, `POSTGRES_USER`, and `POSTGRES_PASSWORD`, then start Docker (or create the DB in local PostgreSQL and run migrations). The app will use the new database for this copy of the project.
