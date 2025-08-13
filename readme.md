

## Installation Guide (Setup)
```
python -m venv venv
source venv/bin/activate
pip install fastapi uvicorn httpx
echo "fastapi\nuvicorn\nhttpx" > requirements.txt
echo "from fastapi import FastAPI\nimport httpx\n\napp = FastAPI()\n\n@app.get('/')\nasync def root():\n    return {'message': 'Hello from middleware'}" > main.py
git init
git remote add origin https://github.com/YOUR_USERNAME/myproject-middleware.git
git add .
git commit -m "Initial commit - middleware"
git push -u origin main

```

## Middleware/ BFF Folder Structure

```
middleware/
├── app/
│   ├── routes/              # Route handlers (API endpoints)
│   │   ├── user.py
│   │   └── auth.py
│   ├── services/            # Logic to call backend or external APIs
│   │   ├── user_service.py
│   │   └── auth_service.py
│   ├── core/                # Configs, constants
│   │   └── settings.py
│   └── __init__.py
├── main.py                   # FastAPI entry point
├── requirements.txt
├── .env                      # BACKEND_URL=http://localhost:8001
└── .gitignore

```