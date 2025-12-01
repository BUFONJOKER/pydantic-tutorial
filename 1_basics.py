from pydantic import BaseModel, EmailStr, Field
from typing import List, Dict, Optional
from typing_extensions import Annotated  

# create a class of Group that inherits from Pydantic BaseModel
class Group(BaseModel):
    name: str
    email: EmailStr
    age: int = Field(gt=0, lt=101)
    weight: float = Field(gt=0)
    married: Optional[bool] = False
    allergies: Optional[Annotated[List[str], Field(default=None, max_items=5)]] = None
    contacts: Dict[str, str]


def insert_data(member: Group):
    print(f"name = {member.name}")
    print(f"Email = {member.email}")
    print(f"age = {member.age}")
    print(f"weight = {member.weight}")
    print(f"married = {member.married}")
    print(f"allergies = {member.allergies}")
    print(f"contacts = {member.contacts}")


member_data = {
    'name': "MANI",
    "email": "mani@example.com",
    'age': 100,
    "weight": 70.5,
    "married": True,
    "allergies": ['pollen', 'nuts'],
    'contacts': {
        "phone": "123-456-7890"
    }
}

member_1 = Group(**member_data)
insert_data(member_1)
