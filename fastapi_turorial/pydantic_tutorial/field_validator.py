from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
    name:str
    email:EmailStr
    age:int
    weight:float
    married:bool
    allergies:List[str]
    contact_details:Dict[str,str]

    @field_validator("Email")
    @classmethod
    def email_validator(cls,value):
        valid_domain=["hdfc.com","icici.com"]
        domain_name=value.split("@")[-1]

        if domain_name not in valid_domain:
            raise ValueError("Not a valid domain")
        return value
    @field_validator("age")
    @classmethod
    def field_validator(cls,value):
        if value<18:
            raise ValueError("Age should be greater than 18")
        return value
def update_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print(patient.married)
    print("updated")
    patient_info={"name":"Ananya","email":"abc@icici.com","age":28,"weight":65,"married":True,"linked_in_url":"https://www.linkedin.com/in/username  ","allergies":["peanuts","eggs"],"contact_details":{"phone":"1234567890","email":"Qa2J9@example.com"} }
    
    patient1=Patient(**patient_info)
    update_patient_data(patient1)
