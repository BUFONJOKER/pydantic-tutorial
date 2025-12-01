from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import List, Dict


class Group(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contacts: Dict[str, str]

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['gmail.com', 'yahoo.com']
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError("Invalid domian")
        
        return value

    @field_validator('name')
    @classmethod
    def name_format(cls, value):
        return value.upper()

    @field_validator('age', mode='after')
    @classmethod
    def age_valid(cls, value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError("Age should be in between 0 and 100")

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
    'age': '10',
    "weight": 70.5,
    "married": True,
    "allergies": ['pollen', 'nuts'],
    'contacts': {
        "phone": "123-456-7890"
    }
}

member_1 = Group(**member_data)
insert_data(member_1)
