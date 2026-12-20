# seralization
# model_dump(mode="json") still returns a Python dict, not a JSON string—the mode="json"  tells Pydantic to convert the values inside that dict into JSON-compatibles, like True->true,

from datetime import date
from pydantic import BaseModel
from uuid import UUID

class Student(BaseModel):
    name: str
    id:UUID
    dob:date
    gpa:float
    
# input dictionary
raw_Data1={
    "name":"ram",
    "id":"550e8400-e29b-41d4-a716-446655440000",
    "dob":"1900-11-06",
    "gpa":9.9
    
}

#input json string

raw_Data2='''{
    "name":"ram",
    "id":"550e8400-e29b-41d4-a716-446655440000",
    "dob":"1900-11-06",
    "gpa":9.9
    
}'''

# seralization of dictionary
s1=Student.model_validate(raw_Data1)
print(s1) 

print("*"*25)
 
# deseralization of dictionary
expo=s1.model_dump()
print(expo)
print(type(expo))
print(type(expo['id']))   # uuid
print(type(expo['dob']))  # date

print("*"*25)


# json compatible dictiobary 
json_safe_dict=s1.model_dump(mode="json")
print(json_safe_dict)
print(type(json_safe_dict))         # dict
print(type(json_safe_dict['id']))   # string
print(type(json_safe_dict['dob'])) # string


print("*"*25)

#seralization of json string
s2=Student.model_validate_json(raw_Data2)
print(s2)

print("*"*25)

#de-seralization of json string
expo=s2.model_dump_json()
print(expo)
print(type(expo))






# Enum vs StrEnum vs model_dump(mode="json")
'''
# role is stored as a normal Enum object, so json.dumps(Model.model_dump()) cannot convert it into JSON.
# subject is stored as a StrEnum object, which behaves like a string, so it dont create problem

Model.model_dump(mode="json") : create json compatible dictionary so json.dumps(Model.model_dump()) convert it into JSON.


'''


from pydantic import BaseModel,ValidationError
from enum import Enum,StrEnum
import json

class RoleEnum(Enum):
    STUDENT="student"
    TEACHER="teacher"
    

class SubjectStrEnum(StrEnum):
    ALL="all"
    MATHS="maths"
    SCIENCE="science"
    
class School(BaseModel):
    name:str
    role:RoleEnum
    subject:SubjectStrEnum
    
raw_data1={
    "name":"ram",
    "role":"student",
    "subject":"all"
}

s1=School.model_validate(raw_data1)






# problem comes here while working with standard Python operations

# bad example
d = s1.model_dump()
print(d)
# Output:{'name': 'ram', 'role': <RoleEnum.STUDENT: 'student'>,'subject': <SubjectStrEnum.ALL: 'all'>}

# j1 = json.dumps(d)  # Fails because RoleEnum is not JSON serializable.


# good example

safe_json_dict = s1.model_dump(mode="json")
print(safe_json_dict)

# Output:
# {'name': 'ram', 'role': 'student', 'subject': 'all'}

# Converts both Enum and StrEnum values into normal strings.
# Now all values inside the dictionary are JSON-compatible.

j2 = json.dumps(safe_json_dict)  # Works because the dictionary contains JSON-compatible values.

# best use

j3=s1.model_dump_json()
print(j3)

    
    
    
    




print("*"*25)

# filtering exports

from pydantic import BaseModel, EmailStr

class UserProfile(BaseModel):
    username:str
    email:EmailStr
    role: str ="student"
    bio: str | None = None
    phone : str | None =None


u1=UserProfile(
    username="ram",
    email="demo@gmail.com",
    phone=None
               )

print(u1.model_dump())
print(u1.model_dump(include=['username','role']))
print(u1.model_dump(exclude=['email']))
print(u1.model_dump(exclude_none=True))
print(u1.model_dump(exclude_defaults=True))
print(u1.model_dump(exclude_unset=True))



print("*"*25)

# type adapter:- used for  validation, serialization, and generating JSON schema  without using  a BaseModel
# validate , seralize list[int], TypedDict, dataclasses, unions, or Annotated fields—without wrapping them in a BaseModel.( becuase they are not worth to write basemodel class)

# syntsx :- TypeAdapter()

# TypeAdapter methods:
# validate_python() → Validates and deserializes Python data.
# validate_json()   → Validates and deserializes JSON data.
# dump_python()     → Serializes data into Python-compatible values.
# dump_json()       → Serializes data into JSON bytes.

# When is TypeAdapter useful in production?
# Imagine an API receives a list of customer records:
# we can use TypeAdapter() to validate all records in a single operation(single shot) and convert them into Pydantic model instances.

from typing import Annotated
from pydantic import Field, TypeAdapter

Port = Annotated[int, Field(ge=1, le=65535)]
ports_adapter = TypeAdapter(list[Port])

ports = ports_adapter.validate_python(["80", "443"])  # [80, 443]
raw_json = ports_adapter.dump_json(ports)            # b'[80,443]'
schema = ports_adapter.json_schema()


# When is TypeAdapter useful in production?
# Imagine an API receives a list of customer records:

from pydantic import BaseModel, TypeAdapter


class Customer(BaseModel):
    name: str
    age: int


# created adater , adapter variable is object 
adapter = TypeAdapter(list[Customer])


# INPUT 1: JSON STRING
customer_json = """
[
    {"name": "Rahul", "age": "25"},
    {"name": "ram", "age": "26"},
    {"name": "sham", "age": "28"},
    {"name": "vinayak", "age": "26"}
]
"""

# INPUT 2: PYTHON LIST OF DICTIONARIES
customer_dict = [
    {"name": "Rahul", "age": "25"},
    {"name": "ram", "age": "26"},
    {"name": "sham", "age": "28"},
    {"name": "vinayak", "age": "26"}
]



# 1. validate/deseralization: JSON STRING -> pydantic MODEL
result1 = adapter.validate_json(customer_json)
print(result1)


# 2. validate/deseralization: PYTHON DICT -> pydantic MODEL
result2 = adapter.validate_python(customer_dict)
print(result2)


# 3. SERIALIZATION: pydantic MODEL -> JSON BYTES
json_output1 = adapter.dump_json(result1)
print(json_output1)

json_output2 = adapter.dump_json(result2)
print(json_output2)


# 4. SERIALIZATION: pydantic MODEL -> PYTHON DICT
python_output1 = adapter.dump_python(result1)
print(python_output1)

python_output2 = adapter.dump_python(result2)
print(python_output2)







# Path() → (Creates a Path object):- representing the file location.
# r"" → (Raw string):- which prevents backslashes (\) from being interpreted as escape sequences.
# .read_text():- opens and reads the file.

from pydantic import BaseModel,TypeAdapter
from datetime import date
from uuid import UUID
from pathlib import Path

class StudentRecord(BaseModel):
    id:UUID
    name:str
    date_of_birth:date
    GPA:float
    course:str | None
    department : str
    fees_paid : bool
    
# reading data from file

r_json=Path(r"C:\Users\rushi\Desktop\Brain works AI & ML\Git & GitHub\Aditya Sir learning (git_hub_typehint_pydantic\FastAPi\data\students_v1.json").read_text()

print(type(r_json))

 
# Adapter creation
student_adapter=TypeAdapter(list[StudentRecord])

student=student_adapter.validate_json(r_json)

print(student)

for s in student:
    print(f"{s.name} :- {s.course}")








# Nested Model

from pydantic import BaseModel

class Address(BaseModel):
    city:str
    pincode:int
class Student(BaseModel):
    name:str
    address:Address
    
s1=Student(name="ram",
           address={"city":"karad","pincode":45687}
           )

print(s1)

print(s1.address.city)
print(s1.model_dump(exclude={"address":{"city"}}))


print("*"*50)


# Nested Model
# "__all__" → Excludes quantity and name from every item.
# 1: {"price"} → Additionally excludes price from the item at index 1.

from pydantic import BaseModel

class OrderItem(BaseModel):
    name:str
    price:float
    quantity:int
    
class Order(BaseModel):
    name: str
    items:list[OrderItem]
    
o1=Order(
    name="ram",
    items=[{"name":"book","price":200,"quantity":2},
           {"name":"pen","price":100,"quantity":5
            
           }]
)

print(o1)
print(o1.model_dump(exclude={"items":{"__all__":{"quantity","name"}, 
                                      1:{"price"} 
                                      }
                             }
                    )
      )

print(o1.model_dump(exclude={"items":{0:{"name"},
                                      1:{"quantity"}
                                      }
                             }
                    )
      )






