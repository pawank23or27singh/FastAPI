from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field, field_validator
from typing import Literal, Annotated
from schema import user_input
from schema.user_input import UserInput
from schema.prediction_response import PredictionResponse

from model.predict import predict_output

app = FastAPI()


@app.get('/')
def home():
    return "message: Welcome to the Insurance Premium Prediction API. Use the /predict endpoint to get predictions."

@app.get('/health')
def health():
    return {
        "status": "OK"
    }

@app.post('/predict', response_model=PredictionResponse)
def predict_premium(data: UserInput):

    user_input ={
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }

    prediction=predict_output(user_input)

    return JSONResponse(status_code=200, content={'response': prediction})




