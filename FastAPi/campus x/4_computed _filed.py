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