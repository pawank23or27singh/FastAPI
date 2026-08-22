from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated
class Patient(BaseModel):
    name: str=Field(min_length=1,max_length=50)
    age: int=Field(gt=0)
    weight: float=Field(gt=0)
    email: EmailStr
    linked_in_url: AnyUrl
    married: Optional[bool]=None #Optional[bool]
    allergies: List[str]
    contact_details:Dict[str,str]
def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print("updated successfully")
    print(patient.married)
    print(patient.linked_in_url)
patient_info={"name":"Ananya","age":28,"weight":65,"married":True,"linked_in_url":"https://www.linkedin.com/in/username  ","allergies":["peanuts","eggs"],"contact_details":{"phone":"1234567890","email":"Qa2J9@example.com"} }

patient1=Patient(**patient_info)
insert_patient_data(patient1)