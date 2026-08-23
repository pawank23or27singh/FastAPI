# Car Price Prediction API

End-to-end FastAPI + ML + Redis + Docker project.

## Local setup

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python training/train_model.py
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs

## Login

POST `/api/auth/login`

```json
{"username":"admin","password":"admin123"}
```

Copy the JWT token and click **Authorize** in Swagger.

## Prediction

POST `/api/predict` with the 16 model features.

## Docker

```powershell
docker compose up --build
```

## Render

Push the repository to GitHub and connect it to Render. `render.yaml` provides the web-service configuration.
