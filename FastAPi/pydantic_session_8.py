

# what value=handler(value) returns ?

# Handler	                            Returns
# model_validator(mode='wrap')	Validated model instance
# field_validator(mode='wrap')	Validated field value
# model_serializer(mode='wrap')	Serialized model data, usually dict
# field_serializer(mode='wrap')	Serialized field value



# ValidationInfo
# ValidationInfo is class, who provides additional info during custom validation
# mainly we use it with field_validator



# Attribute	        Data Type	    Purpose

# info.data	        dict or None	Access previously validated fields( dict format)
# info.context	    Any	            Access custom context passed during validation
# info.field_name	str or None	    Get the current field name
# info.mode	        str	            validation mode (python or json)



from pydantic import BaseModel,ValidationError,Field,ValidationInfo,field_validator


class PriceValidate(BaseModel):
    min_price : float =Field(ge=0)
    max_price : float
    
    @field_validator('max_price')
    @classmethod
    def check_max_price(cls, v : float , info : ValidationInfo)->float:
        
        if 'min_price' in info.data and v < info.data['min_price'] :
            raise ValueError(f"{info.field_name} should be greater than min_price")
        
        return v
    

print(PriceValidate(min_price='100', max_price='150'))

try:
    PriceValidate(min_price='1500', max_price='100')
    
except ValidationError as e:
    
    print(e.errors()[0]['msg'])




# @model_validator
# MODE is mandatory in @model_validator
# we use @classmethod for mode='before'
# we dont use @classmethod for mode='after', as @model_validator receives instance of pydantic model
# Note:- for only @model_validator(mode='after') we use self, 
# for rest of modes of @field_validator & @model_validator we use cls

# when we want to validate multiple field then use @model_validator



# for @model_validator (mode='before)
# always check isinastance(data,dict)
#  it means you dont change incoming orignal value
# guard with insinastnce and return dictionary
# check example 2


# example-1
# mode='after'
from pydantic import BaseModel,model_validator,ValidationError
from datetime import date
from typing import Self

class VacationDates(BaseModel):
    start : date 
    end : date
    
    @model_validator(mode='after')
    def check_dates(self)->Self:
        
        if self.start > self.end:
            raise ValueError("start date should not greater than end date")
        
        return self
    
# positive scenario   
V1=VacationDates(start='2025-02-03',end='2025-03-03')
print(V1)


try:
    VacationDates(start='2026-02-03',end='2025-03-03')

except ValidationError as e:
    
    print(e.errors()[0]['msg'])




#example:-2
# @model_validator(mode='before')

# for return how it worked 
#  **data → Unpacking the dictionary into individual key-value pairs.
# {...} → Packing those key-value pairs into a new dictionary.
# why we not seeing "question":"how can i code !!"?
# because pydantic ignores extra fields, which are not defined in model

from pydantic import BaseModel,model_validator
from typing import Any
class LLMJob(BaseModel):
    prompt : str
    
    @model_validator(mode='before')
    @classmethod
    def map_values(cls, data :Any)-> Any:
        if isinstance(data,dict) and "question" in data and "prompt" not in data:
            
            return {**data, "prompt":data["question"]}
        return data
        
     
print(LLMJob(question="how can i code !!")) 





# Resuable function validator( used with Annotated)


# BeforeValidator, AfterValidator, and WrapValidator, 
# this  are Pydantic classes that accept reusable custom validation functions.

# 1. BeforeValidator:
# - Executes a reusable custom function before Pydantic internal validation.

# 2. AfterValidator:
# - Executes a reusable custom function after Pydantic internal validation.

# 3. WrapValidator:
# - Executes a reusable custom function that controls Pydantic internal validation with the help of a handler.

# BeforeValidator vs AfterValidator
# both are used with Annotated
# order of execution for below example

# BeforeValidator :- gives clean string "12345.8846"
# float :- str converted to float
# AfterValidator :- rounded to 2 decimal points

from pydantic import BaseModel,BeforeValidator,AfterValidator
from typing import Annotated,Any

def parse_currency( v : Any)->Any:
    
    return v.replace("$","").replace(",","").strip() if isinstance(v,str) else v

RupeeValidator= Annotated[
    float,
    BeforeValidator(parse_currency),
    AfterValidator( lambda x : round(x,2))
                         ]


class Invoice(BaseModel):
    Total:RupeeValidator
    item:str
    
print(Invoice(Total="$123,45.8846", item='laptop'))



# WrapValidator 
# same as mode='wrap'
# WrapValidator → Reusable wrap-validation function which controls pydantic internal validation.


#datetime.strptime(date_string,format)->datetime_object
# In Python's strptime():
# %y (lowercase) → 2-digit year, e.g. 26
# %Y (uppercase) → 4-digit year, e.g. 2026

from pydantic import BaseModel,ValidationError,WrapValidator
from datetime import date,datetime
from typing import Any,Annotated


def parse_date(v : Any, handler)-> date:
    
    try:
        return handler(v)   # Standard ISO
    except ValidationError:
        if isinstance(v,str):
            return datetime.strptime(v.strip(),"%d/%m/%Y").date()  # SAFE FALLBACK,indian style converted to ISO format (DD-MM-YYYY)
        else:
            raise
    
flexible_date=Annotated[date,WrapValidator(parse_date)]

class student_exam(BaseModel):
    name:str
    exam_date: flexible_date
    

print(student_exam(name="ram",exam_date="2026-12-06")) # Standard ISO "yyyy-mm-dd"
print(student_exam(name="sham",exam_date="06/12/2026")) # indian style , for this example we going via safe fallback value

# name='ram' exam_date=datetime.date(2026, 12, 6)
# name='sham' exam_date=datetime.date(2026, 12, 6)


# Validators vs Serializers

# Validators:
# - Control how incoming data is validated and transformed.


# Serializers:
# - Control how validated model data is converted into a particular output format.
# 1.  @field_serializer	:- customize serialization of a particular field
# 2.  @model_serializer	:-Customize serialization of the entire model


# @field_serializer

# Options for when_used
# always	        Executes during Python and JSON serialization
# unless-none	    Executes during Python and JSON serialization if the value is not None
# json	            Executes only during JSON serialization
# json-unless-none	Executes only during JSON serialization if the value is not None




# SerializationInfo provides additional information during serialization.

# Attribute	    Data Type	        Purpose
# info.mode	    str	                Identify serialization mode (python or json)
# info.context	Any	                Access custom context passed during serialization
# info.include	set, dict, or None	Get fields/items selected for inclusion
# info.exclude	set, dict, or None	Get fields/items selected for exclusio

from pydantic import BaseModel,field_serializer

class ExamScore(BaseModel):
    student: str
    marks : float
    
    @field_serializer('marks',when_used="json")
    def valid_json(self,v :float)-> float:
        return round(v,2)
    
s1=ExamScore(student="ram",marks="154.65987")

print(s1.model_dump())
print(s1.model_dump(mode="json"))
print(s1.model_dump_json())

# {'student': 'ram', 'marks': 154.65987}
# {'student': 'ram', 'marks': 154.66}
# {"student":"ram","marks":154.66}


# PlainSerializer:- is class of pydantic who execute custom function to seralize field values

# PlainSerializer vs @field_serializer
# Main difference is how we define and reuse them.

# 1. PlainSerializer:
# - Defined using Annotated.
# - Can be reused for multiple fields or across multiple models.

# 2. @field_serializer:
# - Defined inside a Pydantic model.
# - Can be used for a particular field or multiple fields within the same model.


from pydantic import BaseModel,field_serializer,PlainSerializer,BeforeValidator,AfterValidator
from typing import Annotated,Any


def parse_fees(v:str)->str:
    return v.replace("$","").replace(",","").strip()

RupeeValidator=Annotated[
    float,
    BeforeValidator(parse_fees),
    AfterValidator( lambda v : round(v,2))
    
]

fess_validation_Serialization=Annotated[
    RupeeValidator,
    PlainSerializer(lambda v : f"${v :.2f}", when_used="json")
]
class StudentMarks(BaseModel):
    name:str
    fees: fess_validation_Serialization
    
s1=StudentMarks(name="ram",fees="$100,45.4552")

print(s1.model_dump(mode="json"))
print(s1.model_dump_json())
    
    
    
# @model_serializer
# always use with wrap mode( its recommened), so we can exclude None or  SecrteStr value before handling to Another Model
# if we dont use wrap mode, then values wll not get excluded, eve by using exclude option :- example 2   
    
from pydantic import BaseModel,SerializationInfo,SecretStr,model_serializer

class SafeProviderConfig(BaseModel):
    provider: str
    api_key: SecretStr
    fallback: str | None =None
    
    @model_serializer(mode='wrap')
    def upper_case_in_json(self, handler, info : SerializationInfo) -> dict:
        data = handler(self)
        if info.mode == "json" and "provider"  in data:
            data['provider'] = data['provider'].upper()
        return data
    
    
cfg=SafeProviderConfig(provider="open-ai",api_key="eqrwf-wef5-wewef")

print("python_mode:-", cfg.model_dump(exclude={"api_key"}, exclude_none=True))
print("json mode :-", cfg.model_dump( mode="json", exclude={"api_key"}, exclude_none=True))




# example:-2
# without wrap mode

from pydantic import BaseModel,SerializationInfo,SecretStr,model_serializer

class ProblemProviderConfig(BaseModel):
    provider: str
    api_key: SecretStr
    fallback: str | None =None
    
    @model_serializer
    def custom_func(self)-> dict:
        return {"provider":self.provider,
                "api_key":self.api_key.get_secret_value(),
                "fallback":self.fallback}
        
ppc=ProblemProviderConfig(provider="gpt", api_key="qwr-qer-q" )

print(ppc.model_dump(exclude_none=True,exclude={'api_key'}))

# {'provider': 'gpt', 'api_key': 'qwr-qer-q', 'fallback': None}


# Serializer	        First Parameter	
# @field_serializer	    self	
# @model_serializer	    self	
# PlainSerializer	    value	
# WrapSerializer	    value, handler	



# exercise

"""
1. Create `UserSignup(username, password, confirm_password)` using
`@field_validator` (password length >= 8 and contains a digit)
and `@model_validator(mode='after')` (matching passwords).
"""


from pydantic import BaseModel,field_validator,model_validator,ValidationError
from typing import Self

class UserSignUp(BaseModel):
    username : str
    password : str
    confirm_password : str
    
    @field_validator("password",mode='before')
    @classmethod
    def pass_validate(cls,v : str )->str:
        
        if  len(v) < 8:
            raise ValueError("please provide password lenght more than 8 ")
        if not any(chr.isdigit() for chr in v):
            raise ValueError("password with no digits")
        
        return v
    
    @model_validator(mode='after')
    def matching_password(self)->Self:
        if self.password == self.confirm_password:
            return self
        else:
            raise ValueError("password is not matching")
        
u1=UserSignUp(username="ram", password="ram123456", confirm_password="ram123456")
print(u1.model_dump(mode='json'))
print(u1.model_dump_json())

try :
    u1=UserSignUp(username="ram", password="ram0123456", confirm_password="ram123456")
except ValidationError as e:
    print(e.errors())
    




"""
2. Build a reusable `CleanTagList = Annotated[list[str],
BeforeValidator(...)]` that splits a comma-separated string into
lowercase, stripped, deduplicated tags.
"""
from pydantic import BaseModel,BeforeValidator
from typing import Annotated

def string_tranformation( s : str)-> list[str]:
    
    seen=[]
    
    for tag in s.split(","):
        tag=tag.strip().lower()
        if tag not in seen:
            seen.append(tag)
    return seen

CleanTagList=Annotated[
    list[str],
    BeforeValidator(string_tranformation)
                       ]

class CleanTag(BaseModel):
    tag:CleanTagList
    
print(CleanTag(tag=" java, python , java "))
            
    
    
    
    
    


"""
3. Create `PredictionLog(label: str, confidence: float | None =
None)` with `@field_serializer('confidence',
when_used='json-unless-none')` rounding to 3 decimals.

"""

from pydantic import BaseModel,field_serializer

class PredictionLog(BaseModel):
    label : str
    confidence : float | None = None
    
    @field_serializer("confidence", when_used="json-unless-none")
    def serialize_Confidence(self, v : float )-> float:
        
        return round(v,3)
    
u1=PredictionLog(label="gpt", confidence="2.3654987")

print(u1.model_dump())
print(u1.model_dump(mode="json"))
print(u1.model_dump_json())
        

