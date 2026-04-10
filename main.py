import json

from fastapi import FastAPI, Query, HTTPException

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

@app.get('/view_patient/{patient_id}')
def view_patient(patient_id: int):
    data = load_data()
    for patient in data:
        if patient['id'] == patient_id:
            return patient
    return {"message": "Patient not found"}

@app.get('/sort')
def sort_patients(sort_by:str=Query(..., description="The field to sort on basis of the height or weight or bmi"),order:str=Query('asc', description="The order to sort the patients, either 'asc' for ascending or 'desc' for descending")):
    valid_sort_fields = ['height', 'weight', 'bmi']
    if sort_by not in valid_sort_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort field. Please use one of the following: {', '.join(valid_sort_fields)}")
    
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail="Invalid order. Please use 'asc' or 'desc'")
    
    data = load_data()
    sorted_data = sorted(data.values() , key=lambda x: x[sort_by], reverse=(order == 'desc'))
    return sorted_data