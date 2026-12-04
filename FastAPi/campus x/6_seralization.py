


# json module methods are for python like json.loads(),json.dumps()
# and below methods are for "Pydantic model instance"



######################################
######################################

# Deserialization: feeding data to model
#  data type ----> pydantic model instance 
#
#     class.model_validate(dictionary)     -> Dict → Model Instance
#     class.model_validate_json(json_string) -> JSON String → Model Instance


# Serialization:- taking data from model
# pydantic model instance --- > data type
#
#     model_instance.model_dump()         -> Model Instance → Dict
#     model_instance.model_dump_json()    -> Model Instance → JSON String




from pydantic import BaseModel,ValidationError

class Address(BaseModel):
    state:str
    city:str
    pin:int
    
    
class Patient(BaseModel):
    
    name:str ='rushikesh'
    surname:str
    age:int = 28
    address:Address
    
# dictionary
add_data={
    'state':'maharshtra',
    'city':'pune',
    'pin':415111
    
}
patient_data1={
    'name':'rushikesh',
    'surname':'bandekar',
  #  'age':28,
    'address':add_data
    }

# json string:- single Quotes are not allowed in json data 

patient_data2 = '''
{
    "name":"aniket",
    "surname":"gupta",
    "age":28,
    "address":{
        "state":"maharshtra",
        "city":"pune",
        "pin":415111
    }
}
'''

try:
    p1=Patient.model_validate(patient_data1)   # Deseralization
    p2=Patient.model_validate_json(patient_data2)
    
except ValidationError as e:
    print(e.errors())

else:

    print(type(p1.model_dump()))                        # dictionary
    print(f'model p1 dictionary :-{p1.model_dump()}')
    
    print(type(p1.model_dump_json()))                           # json string
    print(f'model p1  json_string:- {p1.model_dump_json()}')
    

    print(type(p2.model_dump()))                        # dictionary
    print(f'model p1 dictionary :-{p1.model_dump()}')
    
    print(type(p2.model_dump_json()))                           # json string
    print(f'model p1  json_string:- {p1.model_dump_json()}')
 
   
   

    # indent -> model_dump() dont support
    # include
    # exclude
    # exclude_none
    # exclude_unset :-Removes fields that were not explicitly provided by the user.
    # exclude_defaults:- Removes fields whose value is equal to their default value, regardless of whether the user provided them or not.
    
    print(p1.model_dump_json(indent=4))
    
    print(p1.model_dump(include=['name','age']))
    print(p1.model_dump(exclude=['name','age']))
    print(p1.model_dump(exclude={'address':['state']}))
    print(p1.model_dump(exclude_unset=True))     # age
    print(p1.model_dump(exclude_defaults=True))  # see name & age will be removed

    
    
    
    
     
    
    

    
