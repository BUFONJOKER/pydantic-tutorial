from pydantic import BaseModel, EmailStr, Field, field_validator, model_validator
from typing import List, Dict


class Group(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contacts: Dict[str, str]

    @model_validator(mode='after')
    def model_validate(self) -> self:
        if self.age >= 60 and 'emergency' not in self.contacts:
            raise ValueError("Patients age greater than or equal to 60 must have an emergency contact")
        return self
    

def insert_data(member: Group):
    print(f"name = {member.name}")
    print(f"Email = {member.email}")
    print(f"age = {member.age}")
    print(f"weight = {member.weight}")
    print(f"married = {member.married}")
    print(f"allergies = {member.allergies}")
    print(f"contacts = {member.contacts}")


member_data = {
    'name': "mani jee",
    "email": "mani@gmail.com",
    'age': '90',
    "weight": 70.5,
    "married": True,
    "allergies": ['pollen', 'nuts'],
    'contacts': {
        "phone": "123-456-7890",
        'emergency':"021-698-987"
    }
}

member_1 = Group(**member_data)
insert_data(member_1)
