"""

# Custom Validatior

1. input Gate - check and clean messy and wrog data..while coming into model

2. output formatter :- format clean data going out

5 stages in lifecycle

1. @model_validator : used for entire model, mode is mandatroy
2. @field_validator :- for particular field, mode is not mandatory, default mode is after
3. core type & Field
"""


# @field_validator(mode='before)
# in field validator its mandatory to return value..other wise it will return None
# modes in @field_validator 
# 1. mode="before"
# Receives the raw input.
# Executes custom logic.
# Returns a value.
# The returned value goes through Pydantic's internal validation.
# The validated result is assigned to that field.

# 2. mode="after" ( by default mode)
# Receives the already validated value.
# Executes custom logic.
# Returns a value.
# The returned value is assigned to that field.



# 3. mode='wrap' :- wrap mode controls the execution of pydantic internal validation with help of handler
# 1.With the help of wrap mode, we can execute custom(eg.-@field_validator/@model_validator) logic both before and after Pydantic's internal validation
# 2. This is possible because wrap mode provides a handler that controls the execution of pydantic internal validation."
# 3. wrap is fail safe mode






# example 1:-mode='before'

from pydantic import BaseModel,field_validator, ValidationError

class SimpleStudent(BaseModel):
    name:str
    
    @field_validator('name',mode='before')
    @classmethod
    def clean_name(cls,value : str)-> str:
        value=value.strip().title()
        if not value:
            raise ValueError("name can not be empty")
        else:
            return value
        
# positive scenario
s1=SimpleStudent(name=" ram  ")
print(s1)

# negative scenario

try:
    SimpleStudent(name=" ")
    
except ValidationError as e:
    print(e.errors())
    
    
# example 2 :- @field_validator on  muliple independ fields

from pydantic import BaseModel,field_validator,ValidationError

class CompanyData(BaseModel):
    name: str
    email : str
    
    
    @field_validator('name', mode='before')
    @classmethod
    def clean_name(cls , value :str)->str:
        value = value.strip().title()
        
        if not value:
            raise ValueError("Name cant be Empty")
        else: 
            return value
        
    @field_validator('email',mode='before')
    @classmethod
    def check_domain(cls, value:str)-> str:
        
        value=value.strip().lower()
        
        if not value.endswith("@google.com"):
            raise ValueError("email must have company Domain")
        else:
            return value

# positive scenario

c1=CompanyData(name=" ram bandekar ", email="Ram_Bandekar@google.com")

print(c1)

# negative scenario

try :
    CompanyData(name=" ", email="Ram@hdfc.com")
    
except ValidationError as e:
    
    print(e.errors())
    
# example 3 :-
# forgot to return Value in @field_Validator, then it returns None
# as mode=after' ,we able to see None Value

from pydantic import BaseModel,field_validator

class student(BaseModel):
    name: str
    
    @field_validator('name',mode='after') 
    @classmethod
    def clean_name(cls,value : str)-> str:
        value=value.strip().title()
        
        if not value:
            raise ValueError("name can not be empty")
        
s1=student(name="ram")
print(s1)
        

# example 4:- make price in float, price:-"$15,200.50"

from pydantic import BaseModel,field_validator
from typing import Any

class Transform(BaseModel):
    price: float

    @field_validator('price',mode="before")
    @classmethod
    def clean_price(cls, value : Any)-> Any:
        
        if isinstance(value, str):
            
            value=value.replace("$","").replace(",","").strip()
            
        return value

t1=Transform(price="$15,200.50")
print(t1)
print(type(t1.price))
    

# mode='wrap'

# Example 1.
# simple example for wrap mode with handler
# 1. before pydantic internal validation value age='21' comes to field_validator 
# 2. handler executed pydantic internal validation..due to coercive mode , string become int
# 3. return result , other wise without return result, age become None

from pydantic import BaseModel,field_validator

class student(BaseModel):
    age:int
    
    @field_validator('age',mode='wrap')
    @classmethod
    def safe_age(cls, v : str ,handler)-> int:
        
        print(f"before hanler age data type {type(v)}")
        
        result=handler(v)
        
        print(f"before hanler age data type {type(result)}")
        
        return result
        

s1=student(age='21')  
print(s1)



# example 2:-
# wrap mode allow us to catch and handle pydantic validation error using try/except around handler()
# so we can catch error and return safe fallback data
# remeber we always return value
      
from pydantic import BaseModel,field_validator,ValidationError

class SafeStudent(BaseModel):
    age:int
    
    @field_validator('age',mode='wrap')
    @classmethod
    def safe_age(cls, v : Any, handler)->int:
        print(" 1. before handler/pydantic validation:-", repr(v))
        
        try:
            result=handler(v)
        except ValidationError :
            print(f"handler failed !!, now return fallback 18 ")
            return 18
        else:
            print(" 2. after handler/pydantic validation :-", repr(result))    
            return result 
        
s1=SafeStudent(age='21')
print(s1)

s2=SafeStudent(age="unknown_value")
print(s2)


        
    


            






