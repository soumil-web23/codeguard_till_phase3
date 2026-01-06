# CodeGuard API (New Project)

## Prerequisites
- **Python 3.10+**
- **PostgreSQL** running locally on port `5432`.
- **Docker Desktop** running.

## Configuration
The application uses `pydantic-settings`. Default values are in `settings.py`.
To override, create a `.env` file in `new_project/` directory:
```env
DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASS=skPOSTGRES@23
DB_NAME=postgres
```

## Setup & Running

**1. Install Dependencies**
   ```powershell
   cd new_project
   pip install -r requirements.txt
   ```
   *Note: Ensure `docker` python library is installed.*

**2. Initialize Database**
   This script creates the `jobs` and `job_containers` tables.
   ```powershell
   # Run from the parent directory (fina)
   python -m new_project.db.init_db
   ```

**3. Run the API Server**
   ```powershell
   # Run from the parent directory (fina)
   python -m uvicorn new_project.main:app --reload
   ```
   The API will be available at [http://127.0.0.1:8000](http://127.0.0.1:8000).

**4. Run the Worker**
   The worker processes queued jobs using Docker.
   ```powershell
   # Run from the parent directory (fina)
   python -m new_project.worker.main
   ```

## Checking Results
- Use `POST /scan` to upload a zip.
- The Worker logs will show the job being processed.
- Use `GET /jobs/{job_id}` to see the final results.

---


**Current Status**:
- **Phase 1-3 Completed**: API, Database, and Worker are fully integrated.
- **Worker**: Runs `Trivy` in Docker containers with `network_mode="bridge"`.

** Startup Instructions**:
1.  Clone this repo.
2.  Install dependencies: `pip install -r requirements.txt`.
3.  Set up local DB: `python -m new_project.db.init_db`.
4.  Run API: `python -m uvicorn new_project.main:app --reload`.
5.  Run Worker: `python -m new_project.worker.main`.

