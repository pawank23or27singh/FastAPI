# import the ml model

import pickle
import pandas as pd
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import UserInput

with open('model/model.pkl', 'rb') as f:
    model = pickle.load(f)

MODEL_VERSION = "1.0.0"

class_lables=model.classes_.tolist()

def  predict_output(user_input:dict):


    input_df = pd.DataFrame([user_input])
    
    prediction = model.predict(input_df)[0]

    probabilities = model.predict_proba(input_df)[0]
    confidence = max(probabilities)

    class_probs = dict(zip(class_lables, map(lambda p: round(float(p), 4), probabilities)))
    return {
        "predicted_category":prediction,
        "confidence": round(confidence, 4),
        "class_probs": class_probs
    }