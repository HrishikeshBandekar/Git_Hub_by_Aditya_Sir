

# nested model --> one pydantic model use another pydantic model as filed
# pros:- 
# 1. better organization of data
# 2. reusability
# 3. better redability


from pydantic import BaseModel,ValidationError

class Address(BaseModel):
    state:str
    city:str
    pin:int
    
class Pateint(BaseModel):
    name:str
    age:int
    address:Address   # Address Model
    


##### Advanced way

adress_data={
    'state':'maharashtra',
    'city':'pune',
    'pin':411015
    }

patient_data={
    'name':'hrishi',
    'age':28,
    'address':adress_data
}
    
try:
    p1=Pateint.model_validate(patient_data)
except ValidationError as e:
    print(e)
else:
    print(p1)
    print(p1.address.state)

############ normal usual way
print('*'*50)


adress_data={
    'state':'maharashtra',
    'city':'pune',
    'pin':411015
    }

adress_object=Address(**adress_data)

patient_data={
    'name':'hrishi',
    'age':28,
    'address':adress_object
}
    
try:
    p1=Pateint.model_validate(patient_data)
except ValidationError as e:
    print(e)
else:
    print(p1)
    print(p1.address.state)

    
