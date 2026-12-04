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
    
    