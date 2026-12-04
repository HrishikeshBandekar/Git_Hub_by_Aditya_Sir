
# AnyUrl accepts below url
# ftp://example.com
# https://example.com
# http://example.com
# postgresql://localhost/db
# redis://localhost

# AnyHttpUrl
# Accepts only HTTP and HTTPS URLs.
# http://example.com
# https://example.com


# Filed () :- 
# used for filed  data validation
# Filed not only used for data validation also used to add metdata

# Type Validation vs field Data Validation

# name : str  <---- type validation
# age : int = Field(gt=0 , lt=100)   <-- field data Validation



# why we use Annoated ?
# The real advantage is reusability.

# example 

# Without Annotated, you repeat Field():
    
#     class Patient(BaseModel):
#     name: str = Field(max_length=10)
#     surname: str = Field(max_length=10)
    
#     class Doctor(BaseModel):
#     name: str = Field(max_length=10)
#     surname: str = Field(max_length=10)

# With Annotated, define the rules once:
    
#     PatientName = Annotated[str, Field(max_length=10)]

#     class Patient(BaseModel):
#     name: PatientName
#     surname: PatientName

#     class Doctor(BaseModel):
#     name: PatientName



from pydantic import BaseModel,EmailStr,AnyUrl,ValidationError,Field
from typing import Optional,Annotated


class Patient(BaseModel):
    
    name: Annotated[str , Field( max_length=10, title='name of patient', description='patient name should be within 10 characters')]   # here str is data type of name
    surname:str =Field(min_length=0, max_length=10)
    gmail:EmailStr
    Linkdin_url:AnyUrl
    age:int = Field(gt=0 , lt=100)
    weight:float =Field(gt=0 , strict=True)  # disabled coercive/lax Mode
    married:Annotated[ bool , Field(default=None , description='person is married or not')]   # here bool is data type of married
    allergies:list[str] | None  = Field( max_length=5, default=None)
    contact:Optional[dict[str,str]]  = None
  
    

def insert_data(patient_object : Patient) -> None:
    print(patient_object.name)

    print('data inserted in to database')
                          
    
raw_data1={
    'name':'aniket',
    'surname':'gupta',
    'gmail':'aniket@gmail.com',
    'Linkdin_url':'https://aniket_linkdin.com',
    'age':25,
    'weight':65,
    'married':False,
    'allergies':['dust','rash'],
    'contact':{'aniket@gmail.com':'7448259022'}
}


try:
    p1=Patient.model_validate(raw_data1) # same as this p1 = Patient(**raw_data1)
except ValidationError as e:
    for error in e.errors():
        print(f'type:-{error['type']} , filed:-{error['loc']},  Message:-{error['msg']},  input:-{error['input']}')
else:
    insert_data(p1)
    print(p1)





