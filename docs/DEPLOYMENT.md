# Deployment

## Local Development

1. Install backend dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

2. Start backend:

```bash
uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
```

3. Start frontend:

```bash
npm --prefix frontend install
npm --prefix frontend run dev
```

## Docker Compose

```bash
docker compose up --build
```

Exposed endpoints:

1. Frontend: `http://localhost:8080`
2. Backend: `http://localhost:8000`

## Production Notes

1. Set `API_KEY` and enforce secret management through your deployment platform.
2. Restrict `CORS_ORIGINS` and `ALLOWED_HOSTS` to trusted domains.
3. Adjust `RATE_LIMIT_PER_MINUTE` based on expected traffic profile.
