from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict


class Group(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    height: float
    married: bool
    allergies: List[str]
    contacts: Dict[str, str]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round((self.weight)/(self.height**2),2)
        return bmi 
    

def insert_data(member: Group):
    print(f"name = {member.name}")
    print(f"Email = {member.email}")
    print(f"age = {member.age}")
    print(f"weight = {member.weight}")
    print(f"height = {member.height}")
    print(f"bmi = {member.bmi}")
    print(f"married = {member.married}")
    print(f"allergies = {member.allergies}")
    print(f"contacts = {member.contacts}")


member_data = {
    'name': "mani jee",
    "email": "mani@gmail.com",
    'age': '90',
    "weight": 70.5,
    "height": 1.2,
    "married": True,
    "allergies": ['pollen', 'nuts'],
    'contacts': {
        "phone": "123-456-7890",
        'emergency':"021-698-987"
    }
}

member_1 = Group(**member_data)
insert_data(member_1)
