# FastAPI Project Scaffold
![alt text](image-1.png)

```
app/
│
├── main.py
├── core/
│   ├── config.py
│   ├── security.py
│   └── dependencies.py
│
├── routes/                ← mirip “routes/” Laravel
│   ├── web.py
│   └── api_v1.py
│
├── controllers/           ← Controller (HTTP-facing)
│   ├── user_controller.py
│   └── auth_controller.py
│
├── models/                ← Model domain (DB schemas)
│   ├── user.py
│   └── base.py
│
├── schemas/               ← Pydantic (request/response DTO)
│   ├── user_schema.py
│   └── auth_schema.py
│
├── services/              ← Business logic (Service Layer)
│   ├── user_service.py
│   └── auth_service.py
│
├── repositories/          ← DB abstraction (like Laravel Repositories)
│   ├── user_repo.py
│   └── base_repo.py
│
├── database/
│   ├── session.py
│   └── migrations/
│
├── views/                 ← Optional: render template (Jinja2)
│   └── dashboard.html
│
└── utils/
    └── helpers.py

```

## Install the Lib/Frameworks
- run venv first
  - windows : `.venv\Scripts\Activate.ps1`
  - unix : `source .venv/bin/activate`
- `pip install -r requirements.txt`
## Run The Program
- windows : 
  - `.\run.ps1 `
  - `.\run.ps1 -port 9000`
- unix :
  - `chmod +x run.sh`
    - `./run.sh        # port 8000`
    - `./run.sh 9000   # custom port`