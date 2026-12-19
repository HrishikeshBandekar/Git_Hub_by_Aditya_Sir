# seralization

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

#model_dump(mode="json") still returns a Python dict, not a JSON string—the mode="json"  tells Pydantic to convert the values inside that dict into JSON-compatibles, like True->true,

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

# type adapter:- used for  validation, serialization, and JSON schema generation without needing to create a BaseModel
# validate , seralize list[int], TypedDict, dataclasses, unions, or Annotated fields—without wrapping them in a BaseModel.( becuase they are not worth to write basemodel class)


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


# created adater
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
    [
    {"name": "Rahul", "age": "25"},
    {"name": "ram", "age": "26"},
    {"name": "sham", "age": "28"},
    {"name": "vinayak", "age": "26"}
]
]


# 1. VALIDATION: JSON STRING -> PYTHON MODEL
result1 = adapter.validate_json(customer_json)
print(result1)


# 2. VALIDATION: PYTHON DICT -> PYTHON MODEL
result2 = adapter.validate_python(customer_dict)
print(result2)


# 3. SERIALIZATION: PYTHON MODEL -> JSON BYTES
json_output1 = adapter.dump_json(result1)
print(json_output1)

json_output2 = adapter.dump_json(result2)
print(json_output2)


# 4. SERIALIZATION: PYTHON MODEL -> PYTHON DICT
python_output1 = adapter.dump_python(result1)
print(python_output1)

python_output2 = adapter.dump_python(result2)
print(python_output2)








# reading json file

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


# nested Model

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






