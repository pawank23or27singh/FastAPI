def insert_patient_data(name:str,age:int):
    if isinstance(name,str) and isinstance(age,int):
        return name, age
    else:
        raise TypeError("Invalid input types")

def update_patient_data(name:str,age:int):
    if type(name) == str and type(age) == int:
        print(name)
        print(age)
        print("Patient data updated successfully")
    else:
        raise TypeError("Invalid input types")
insert_patient_data("Ananya",28)