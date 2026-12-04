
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
    
    
