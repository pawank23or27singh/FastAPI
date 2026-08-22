from pydantic import BaseModel, Field
from typing import Dict

class PredictionResponse(BaseModel):
    predicted_category: str = Field(..., description='The predicted category of the insurance premium', example='High')
    confidence: float = Field(..., description='The confidence level of the prediction', example=0.8)
    class_probs: Dict[str, float] = Field(..., description='The probabilities of each class', example={'High': 0.8, 'Medium': 0.1, 'Low': 0.1})
