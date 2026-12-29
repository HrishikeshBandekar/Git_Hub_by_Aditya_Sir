

# ConfigDict(): manages validation  behavior of the entire model.

# option extra="..."

# Default("ignore")
from pydantic import BaseModel,ConfigDict

class ConfigDict_1(BaseModel):
    temperature:float = 1.2
    

print(ConfigDict_1(emperature=1.5))

# "forbid"

from pydantic import BaseModel,ValidationError,ConfigDict

class ConfigDict_2(BaseModel):
    model_config=ConfigDict(extra="forbid")
    temperature: float = 1.2
    
try :
    ConfigDict_2(emperature=1.5)
    
except ValidationError as e:
    print(e.errors()[0]['msg'])

# "allow"

from pydantic import BaseModel,ConfigDict

class ConfigDict_3(BaseModel):
    
    model_config=ConfigDict(extra='allow')
    temperature : float =1.2
    
print(ConfigDict_3(emperature=1.5))
    

# strict
from pydantic import BaseModel,ValidationError,ConfigDict

class ConfigDict_4(BaseModel):
    model_config=ConfigDict(strict=True)
    temperature : float
    status:bool
    
try:
    ConfigDict_4(temperature="2.5",status=1)
except ValidationError as e:
    for err in e.errors():
        print(f"{err['loc']} --> {err['msg']}")
        
# strict with model_valiadtion(strict=True)   

try:
    ConfigDict_4.model_validate( {"temperature":"2.5",
                                   "status":1},
                                 strict=True)
except ValidationError as e:
    for err in e.errors():
        print(f"{err['loc']} --> {err['msg']}")     
    
# validate_assignment
# example:1

from pydantic import BaseModel
class Student(BaseModel):
    name: str
    age : int
    
ms=Student(name="ram",age=21)
print(ms)
ms.age="no age"
print(ms)

# example :-2

from pydantic import BaseModel,ConfigDict,ValidationError

class Student(BaseModel):
    model_config=ConfigDict(validate_assignment=True)
    name: str
    age : int
    
us=Student(name="ram", age=21)
print(us)

try:
    us.age="no age"  # error

except ValidationError as e:
    for err in e.errors():
        print(f"{err['loc']} --> {err['msg']}")



#frozen=True

from pydantic import BaseModel,ConfigDict,ValidationError
class FrozenStudent(BaseModel):
    model_config=ConfigDict(frozen=True)
    name: str
    age : int
    
fs=FrozenStudent(name="ram", age=21)
print(fs)

try:
    fs.age=22
except ValidationError as e:
    print(e.errors()[0]['loc'],'--->',e.errors()[0]['msg'])


# model_copy
# creates new  model_instance using existing object 

# options
# update	:- to update model fields by using dictionary (issue:- but updated value will not get validated)
# deep  :- to create deep copy of model ,  default mode is shallow



from pydantic import BaseModel,ConfigDict,ValidationError
class FrozenStudent(BaseModel):
    model_config=ConfigDict(frozen=True)
    name: str
    age : int
    
fs=FrozenStudent(name="ram", age=21)
print(fs)

fs1=fs.model_copy(update={"age":22})  # value update using dictionary
print(fs1)

fs2=fs.model_copy(update={"age":"no age"}) #  updated value will not get validated
print(fs2)

# to resolve issue

try:
    fs3=FrozenStudent.model_validate(
        fs.model_copy(update={"age":"no age"}).model_dump()
    )   
#   class.model_validate(
    # model_instance.model_dump()
    #                    )


except ValidationError as e:
    print(f"{e.errors()[0]['loc']} --> {e.errors()[0]['msg']}")



# DeepCopy and shallow copy


from pydantic import BaseModel

class Student(BaseModel):
    name: str
    subjects : list[str]
    
s1=Student(name="ram", subjects=["sql","python"])

s2=s1.model_copy() # shallow copy ( by default)
s2.subjects.append("ml")

print(s1)
print(s2)
# name='ram' subjects=['sql', 'python', 'ml']
# name='ram' subjects=['sql', 'python', 'ml']

s3=s2.model_copy(deep=True)   # deep copy
s3.subjects.append("Ai Engineering")

print(s2)
print(s3)
# name='ram' subjects=['sql', 'python', 'ml']
# name='ram' subjects=['sql', 'python', 'ml', 'Ai Engineering']
