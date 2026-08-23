from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from app.dependencies import get_current_user
from app.model_service import predict

router = APIRouter()

class CarFeatures(BaseModel):
    year: int = Field(..., ge=1990, le=2035)
    mileage: float = Field(..., ge=0)
    engine_size: float = Field(..., ge=0)
    horsepower: float = Field(..., ge=0)
    owners: int = Field(..., ge=0)
    age: int = Field(..., ge=0)
    brand: str
    model: str
    fuel_type: str
    transmission: str
    body_type: str
    city: str
    condition: str
    color: str
    seller_type: str
    service_history: str

@router.post("/predict")
def car_price_prediction(data: CarFeatures, user=Depends(get_current_user)):
    result, cached = predict(data.model_dump())
    result["cached"] = cached
    return result
