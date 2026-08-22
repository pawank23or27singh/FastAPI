from pydantic import BaseModel, Field, computed_field
import json
from fastapi.responses import JSONResponse
from fastapi import FastAPI, Path, HTTPException, Query
from typing import Annotated, Literal, Optional

app = FastAPI()


class Patient(BaseModel):
    id: Annotated[
        str,
        Field(..., description="ID of the patient in the database", example="P001")
    ]

    name: Annotated[
        str,
        Field(..., description="Name of the patient", example="John Doe")
    ]

    city: Annotated[
        str,
        Field(..., description="City of the patient", example="New York")
    ]

    age: Annotated[
        int,
        Field(..., gt=0, lt=100, description="Age of the patient", example=30)
    ]

    gender: Annotated[
        Literal["male", "female", "other"],
        Field(description="Gender of the patient", example="male")
    ]

    height: Annotated[
        float,
        Field(..., gt=0, description="Height of the patient in meters", example=1.75)
    ]

    weight: Annotated[
        float,
        Field(..., gt=0, description="Weight of the patient in kgs", example=70.0)
    ]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight / (self.height ** 2), 2)
        return bmi

    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return "Underweight"
        elif 18.5 <= self.bmi < 25:
            return "Normal"
        elif 25 <= self.bmi < 30:
            return "Overweight"
        else:
            return "Obese"

class PatientUpdate(BaseModel):
    name:Annotated[Optional[str],Field(default=None)]
    city:Annotated[Optional[str],Field(default=None)]
    age:Annotated[Optional[int],Field(default=None)]
    gender:Annotated[Optional[Literal["male", "female", "other"]],Field(default=None)]
    height:Annotated[Optional[float],Field(default=None)]
    weight:Annotated[Optional[float],Field(default=None)]


def load_data():
    with open("patients.json", "r") as file:
        data = json.load(file)
    return data


def save_data(data):
    with open("patients.json", "w") as file:
        json.dump(data, file)


@app.get("/")
def index():
    return {"message": "Patients Management System"}


@app.get("/about")
def about():
    return {"message": "A fully function API to manage patients data."}


@app.get("/view")
def view():
    data = load_data()
    return data


@app.get("/patients/{patient_id}")
def view_patient(
    patient_id: str = Path(
        ...,
        description="ID of the patient in the database",
        example="P001"
    )
):
    data = load_data()

    if patient_id in data:
        return data[patient_id]
    else:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )


@app.get("/sort")
def sort_patients(
    sort_by: str = Query(
        ...,
        description="sort on the basis of height,weight or bmi"
    ),
    order: str = Query(
        ...,
        description="sort in ascending or descending order"
    )
):
    valid_fields = ["height", "weight", "bmi"]

    if sort_by not in valid_fields:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid sort field. Use one of {valid_fields}"
        )

    if order not in ["asc", "desc"]:
        raise HTTPException(
            status_code=400,
            detail="Invalid order. Use 'asc' or 'desc'"
        )

    data = load_data()

    sort_order = True if order == "desc" else False

    sorted_data = sorted(
        data.values(),
        key=lambda x: x.get(sort_by, 0),
        reverse=sort_order
    )

    return sorted_data


@app.post("/create")
def create_patient(patient: Patient):
    data = load_data()

    if patient.id in data:
        raise HTTPException(
            status_code=400,
            detail="Patient with this ID already exists"
        )

    data[patient.id] = patient.model_dump(exclude=["id"])

    save_data(data)

    return JSONResponse(
        status_code=201,
        content={
            "message": "Patient created successfully",
            "patient": patient.model_dump()
        }
    )

@app.put("/edit/{patient_id}")
def edit_patient(patient_id:str, patient_update: PatientUpdate):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    existing_patient_data = data[patient_id]

    updated_patient_data = patient_update.model_dump(exclude_unset=True)

    for key, value in updated_patient_data.items():
        existing_patient_data[key] = value

    existing_patient_data["id"] = patient_id  # Ensure the ID remains unchanged
    patient_pydantic_object = Patient(**existing_patient_data)  
    existing_patient_data = patient_pydantic_object.model_dump()  # Update with computed fields
    data[patient_id] = existing_patient_data

    save_data(data)

    return JSONResponse(
        status_code=200,
        content={
            "message": "Patient updated successfully",
            "patient": existing_patient_data
        }
    )


@app.delete("/delete/{patient_id}")
def delete_patient(patient_id: str):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    del data[patient_id]

    save_data(data)

    return JSONResponse(
        status_code=200,
        content={
            "message": "Patient deleted successfully"
        }
    )