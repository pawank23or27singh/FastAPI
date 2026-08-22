from pydantic import BaseModel
class Patient(BaseModel):
    name: str
    age: int
    email: str
def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print("updated successfully")
patient_info={"name":"Ananya","age":28,"email":"8Q2J9@example.com"}

patient1=Patient(**patient_info)
insert_patient_data(patient1)