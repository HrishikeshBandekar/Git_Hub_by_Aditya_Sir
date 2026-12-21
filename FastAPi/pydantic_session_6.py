
# pydantic model in-heritance, same as standard python class in-heritance

# child models are in-herting the fields of parent model, also if fields have same name then overrides

from pydantic import BaseModel,Field
from uuid import UUID,uuid4
from datetime import datetime,UTC
from typing import Literal

class BaseRecord(BaseModel):
    id:UUID = Field(default_factory=uuid4)
    created_at : datetime = Field(default_factory=lambda : datetime.now(UTC))
    status:str= "active"
    confidence:Literal[1,2,3,4,5,"HELLO"]
    
    
class DataSet(BaseRecord):
    name:str
    rows:int
    status:str ="ready"  # child overrides parent 

class TrainedModel(BaseRecord):
    
    model_name:str
    accuracy:float

d1=DataSet(name="training_data.csv",rows=3,confidence=6)  # this will throw validation error ( check confidence)
t1=TrainedModel(model_name="gpt",accuracy=0.90,confidence=2)
    
print(d1)
print(t1)





# TypeVar:- placeholder for a differnt data types , which can be decided later.
# Syntax :- T = TypeVar("T")
#         same"T"--->same T
        
# here variable T is place holder for different data types
#  user defined custom class is also data type

# TypeVar is used with Generic[T] Model, to create Re-usable Model which supports different data types which also does the  Validation







# imagine we want to build api reponse model
# different api may return diffferent DataSet
    # one api return int
    # one api return student data 
    # one api return name and salary

# so instead of creating differnt Pydantic model, will create single Generic re-usable model, who does validation for all



# for below example , T become place holder for int,Student,Employee      

# APIResponseModel[int] → data expects an integer.
# APIResponseModel[Student] → data expects a Student model.
# APIResponseModel[Employee] → data expects an Employee model.


from pydantic import BaseModel, ValidationError
from typing import TypeVar,Generic

T=TypeVar("T")

class Employee(BaseModel):
    name: str
    salary: float

class Student(BaseModel):
    
    name: str
    standard : int

# here we made re-usable model which supports different data types
class APIResponseModel(BaseModel,Generic[T]):
    
    status : str
    data :T # T become place holder for int,Student,Employee
            # like T= Employee , T=Student, T=Employee
    
# positive scenario
# integer response

r1=APIResponseModel[int](
    status="success",
    data= 200
)

# student response
r2=APIResponseModel[Student](
    status="success",
    data={"name":"ram","standard":10}
)

# employee response
r3=APIResponseModel[Employee](
    status="success",
    data={"name":"sham", "salary":25649.56}
)

print(r3.data.name)
print(r3)


# negative scenario

try:
    r5=APIResponseModel[Employee](
        status="success",
        data={"name":"ram", "salary":"asdf"}
    )

except ValidationError as e:
    for err in e.errors():
        print(f"location:-{err['loc']}, Message:-{err['msg']}, input:- {err['input']}")




# Complex scenario( list of values)

from pydantic import BaseModel
from typing import TypeVar,Generic

T= TypeVar("T")

class BatchResult(BaseModel,Generic[T]):
    total:int
    items:list[T]
    
class Predict(BaseModel):
    label: str
    score : float
    
batch=BatchResult[Predict](    
        total=2,
        items=[{"label":"junk", "score":0.90},
               {"label":"Spam", "score":0.98}
               ]   
)

print(batch)     # total=2 items=[Predict(label='junk', score=0.9), Predict(label='Spam', score=0.98
print(batch.items[0].label)  # junk




# model evaluation
# one model is input model
# another model is output model

# postion mattters
# Generic[InputT, OutputT]
#            ↓       ↓
# EvalRecord[Prompt, Answer]

from pydantic import BaseModel
from typing import TypeVar,Generic

InputT=TypeVar("InputT")
OutputT=TypeVar("OutputT")

class EvalRecord(BaseModel, Generic[InputT,OutputT]):  # position matters
    input_data:InputT
    output_data:OutputT
    
class Prompt(BaseModel):
    text: str

class Answer(BaseModel):
    response: str
    confidence: float
    
ev=EvalRecord[Prompt,Answer](             # here position of data type is matters
    input_data={"text":"hi !!!"},
    output_data= {"response":"hello", "confidence":0.98}  
)

print(ev)


# pydantic model recurssion
# data has a hierarchical or tree-like structure where the same structure repeats at multiple levels.

from pydantic import BaseModel

class Employee(BaseModel):
    name: str
    manager: "Employee | None" = None


emp = Employee(
    name="Rahul",
    manager={
        "name": "Amit",
        "manager": {
            "name": "Raj",
            "manager": {
                "name": "CEO",
                "manager": None
            }
        }
    }
)

print(emp)


# type of recurssion
# 1. self referencing Model ( same model referencing himself)
#2. mutal recurssion (Two Models Referencing Each Other)

# 1. Computers → Finds subcategories, so it validates Laptops and Desktops.
# 2. Laptops → No subcategories provided, so assigns []. This branch stops.
# 3. Desktops → No subcategories provided, so assigns []. This branch stops.
# 4. Mobiles → No subcategories provided, so assigns []. This branch stops.
# 5. Cameras → No subcategories provided, so assigns []. This branch stops.
# The important distinction:
# - Recursion stops at Laptops, but Pydantic still processes Desktops.
# - After finishing Computers, it moves to Mobiles and Cameras.
# Think of recursion as processing a tree: when one branch ends, it moves to the next branch.

from pydantic import BaseModel,Field


class Category(BaseModel):
    name: str
    subcategories : list["Category"] = Field(default_factory=list)
    

data={
    "name":"electronic",
    "subcategories":[ {"name":"computers", 
                     "subcategories":[{"name":"laptop"}, 
                                      {"name":"desktop"}
                                      ]
                     },
                   {"name":"Mobiles"},
                   {"name":"Cameras"}
        
    ]
}

tree=Category.model_validate(data)
print(tree)
print(tree.subcategories[0].subcategories[1].name)

'''    
name='electronic' subcategories=[
                                Category(name='computers', subcategories=[Category(name='laptop', subcategories=[]), Category(name='desktop', subcategories=[])]), 
                                Category(name='Mobiles', subcategories=[]),
                                Category(name='Cameras', subcategories=[])]
'''
# "model_rebuild():- is used to rebuild a Pydantic model's schema and resolve previously unresolved forward references.
# the best example to use model_rebuild() is mutal recurssion

# 2. mutal recurssion (Two Models Referencing Each Other)
# When the Author model is defined, the Books model does not exist yet. Therefore, Pydantic initially has an unresolved forward reference.
# Author.model_rebuild() ensures that the reference to Books is resolved.
# Books.model_rebuild() ensures that its schema is complete, including the reference to Author.


from pydantic import BaseModel,Field

class Author(BaseModel):
    name: str
    books:list["Books"]= Field(default_factory=list) 

    
class Books(BaseModel):
    title : str
    co_authors :list["Author"]= Field(default_factory=list) 
    

Author.model_rebuild()
Books.model_rebuild()
    
author=Author(
    name="sham",
    books=[{"title":"AI", 
            "co_authors":[{"name":"ram patil"}]}]
)

print(author)


