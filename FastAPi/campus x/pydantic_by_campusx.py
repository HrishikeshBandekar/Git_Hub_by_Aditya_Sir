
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



############################################################################################################################################################################################################


# filed validator--> used to validate single filed
# @field_validator can be used for both data validation and data transformation.
# @field_validator is to write custom validation logic for a particular field when built-in constraints such as gt, lt, min_length, etc. are not sufficient.
# @filed_validator also used to data transformation like converting string into upper case
# @field_validator mode is optional (default is 'after')
# - mode='before': Runs before Pydantic's  validationand receives raw input.
# - mode='after': Runs after Pydantic's  validation and receives the validated value. This is the default.
#



from pydantic import BaseModel, EmailStr, ValidationError,field_validator


class Patient(BaseModel):
    name:str             #  name tranformation by field validator
    surname:str
    email:EmailStr       # email validation  by field validator
    age:int              # age validation by field validator
    weight:float         
    married:bool
    allergies:list[str] 
    contact:dict[str,str]
    
    
    @field_validator('email')
    @classmethod
    def email_validator(cls,value):
        
        domain=value.split('@')[-1]
        
        if domain != 'hdfc.com':
            
            raise ValueError('incoorect domain')
        else:
            return value
        
    @field_validator('name')
    @classmethod
    def data_tranformation(cls,value):
        
        return value.upper()
    
    @field_validator('age',mode='before')
    @classmethod
    def age_validator(cls,value):
        
        if 0 < value < 120:
            return value
        else:
            raise ValueError('Please provide correct value of age')
    

def insert_data(patient_object : Patient) -> None:
    print(patient_object.name)
    print('data inserted in to database')
    
raw_data1={
    'name':'aniket',
    'surname':'gupta',
    'email':'aniket@hdfc.com',
    'age':25,
    'weight':65,
    'married':False,
    'allergies':['dust','rash'],
    'contact':{'phone_number':'7448259022'}
}


try :
    p1=Patient.model_validate(raw_data1) # same as this p1 = Patient(**raw_data1)
    
except ValidationError as e:
    print(e)
else:
    insert_data(p1)
    
    
############################################################################################################################################################


#@modelvalidator
# used to validate the more than one filed, or entire model
# for model_validator, mode is Mandatory (mode='before' or mode='after')

from pydantic import BaseModel,EmailStr,model_validator,ValidationError

class Patient(BaseModel):
    
    name:str
    surname:str
    email:EmailStr
    age:int
    weight:float
    allergies:list[str]
    married:bool
    contact:dict[str,str]
    
    @model_validator(mode='after')
    def age_emegency_contact_validation(self):
        if self.age > 65 and 'emergency contact' not in self.contact:
            raise ValueError('for age above 65 emergeny contact not provided')
        else:
            return self
    


def insert_data(patient_object : Patient) -> None:
    
    print(patient_object.name)
    print('data inserted into DB')
    


raw_data1={
    'name':'aniket',
    'surname':'gupta',
    'email':'aniket@hdfc.com',
    'age':25,
    'weight':65,
    'married':False,
    'allergies':['dust','rash'],
    'contact':{'phone_number':'7448259022'}
}


try :
    p1=Patient.model_validate(raw_data1) # same as this p1 = Patient(**raw_data1)
    
except ValidationError as e:
    print(e)
else:
    insert_data(p1)
    
    
    

######################################################################################

# computed filed value is not provided by user
# computed filed value is calulated from other fileds

from pydantic import BaseModel,ValidationError,computed_field,EmailStr

class Patient(BaseModel):
    
    name:str
    surname:str
    email:EmailStr
    age:int
    weight:float              # kg
    height:float              # meter
    allergies:list[str]
    married:bool
    contact:dict[str,str]
    
    
    @computed_field
    @property
    def bmi(self)->float:                    # method name should be a filed name, which we want to calculate 
        
        return self.weight/(self.height**2)
        
        
    
    


def insert_data(patien_object : Patient)->None:
    print(patien_object.name)
    print(patien_object.bmi)
    

raw_data={
    'name':'aniket',
    'surname':'gupta',
    'email':'aniket@gmail.com',
    'age':27,
    'weight':89,
    'height':2.5,
    'allergies':['dust','rash'],
    'married':True,
    'contact':{'phone_number':'978546321'}
}


try: 
    p1=Patient.model_validate(raw_data)  # same as this p1 = Patient(**raw_data)
except ValidationError as e:
    print(e)
else:
    insert_data(p1)

