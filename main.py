import json

from fastapi import FastAPI

app = FastAPI()

def load_data():
    with open("patients.json", "r") as f:
        data= json.load(f)
    return data

@app.get("/")
def read_root():
    return {"message": "Patients management system API🚀"}

@app.get('/about')
def about():
    return {"message": "A fully functional API to manage patients records"}

@app.get ('/view_patients')
def view_patients():
    data = load_data()
    return data