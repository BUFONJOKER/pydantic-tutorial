from pydantic import BaseModel

class Address(BaseModel):
    
    city: str
    state: str
    pin: str

class Patients(BaseModel):
    
    name: str
    gender: str = 'Male'
    address: Address

def print_patient_data(model:Patients):
    # add tab space for better readability
    print("Patient Data")
    print(f"Name: {model.name}")
    print(f"Gender: {model.gender}")
    print(f"City: {model.address.city}")
    print(f"State: {model.address.state}")
    print(f"Pin: {model.address.pin}")

address_data = {
    'city':'chishtian',
    'state':'punjab',
    'pin':'62350'
}

address_1 = Address(**address_data)

patient_data = {
    'name':'Mani',
    'address':address_1
}

patient_1 = Patients(**patient_data)
# print_patient_data(patient_1)
#print(patient_1)

# tmp = patient_1.model_dump(exclude_unset=True)
# tmp = patient_1.model_dump(exclude=['name'])
# tmp = patient_1.model_dump(include=['name'])
tmp = patient_1.model_dump(include={'address':'city'})
# print(tmp)
# print(type(tmp))

tmp_json = patient_1.model_dump_json()
print(tmp_json)
print(type(tmp_json))