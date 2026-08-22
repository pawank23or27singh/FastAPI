from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pin: str

class Person(BaseModel):
    name: str
    gender: str
    age: int
    address: Address

person = Person(
    name="John Doe",
    gender="male",
    age=30,
    address=Address(
        city="New York",
        state="NY",
        pin="12345"
    )
)

print(person)


# Output:
# Person(name='John Doe', gender='male', age=30, address=Address(city='New York', state='NY', pin='12345'))