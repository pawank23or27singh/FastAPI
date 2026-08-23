from fastapi import FastAPI
from app.routes import router
from app.routes_auth import router as auth_router

app = FastAPI(title="Car Price Prediction API", version="1.0.0")
app.include_router(auth_router, prefix="/api/auth", tags=["Authentication"])
app.include_router(router, prefix="/api", tags=["Prediction"])

@app.get("/")
def root():
    return {"message": "Car Price Prediction API is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}
