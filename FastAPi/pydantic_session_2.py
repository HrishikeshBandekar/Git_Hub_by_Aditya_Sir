

# pydantic don't validate default value by it self


from pydantic import BaseModel,Field

class Product(BaseModel):
    
    product_id:int ='abc'
    

p1=Product()
print(p1)
  

# validate_default

from pydantic import BaseModel,Field,ValidationError

class Product(BaseModel):
    
    product_id:int = Field(default='abc' , validate_default=True)
    
try:
    p1=Product()
except ValidationError as e:
    print( e.errors()[0]['loc'])



# from datetime import datetime,UTC
# datetime -> Class
# now()    -> Method of datetime class (datetime.now())
# UTC      -> Timezone object (argument) (datetime.now(UTC))

# UTC:- univeral time stamp
# UTC       = 12:00 PM
# UTC+5:30  = 05:30 PM  (India - IST)
# UTC+0     = 12:00 PM  (London in winter)
# UTC-5     = 07:00 AM  (New York standard time)

# Why is UTC used?
# Common time standard worldwide
# Avoids confusion between different time zones
# Used in programming, databases, servers, APIs, cloud services, aviation, etc.


# from uuid import UUID,uuid4
# UUID :- unique id
# there are multiple version uuid1,uuid2,uuid3,uuid4
# uuid4 is the most commonly used because it is generated random unique id.

# from uuid import UUID, uuid4

# uuid   -> Module
# UUID   -> Class (Type)
# uuid4  -> stand alone Function






# +----------------------------------------------------------------------------------+
# | default value vs default_factory                                                 |
# +----------------------------------------------------------------------------------+

# Bad Example

#     unique_id = uuid4()
#     creation_time = datetime.now(UTC)

# What Happens?

#     • uuid4() is executed once during class creation.
#     • datetime.now(UTC) is executed once during class creation.
#     • The generated UUID is reused by all instances.
#     • The generated timestamp is reused by all instances.
#     • Even after time.sleep(2), p2 gets the same timestamp as p1.
#     • p1 == p2 → True

# ------------------------------------------------------------------------------------

# Good Example

#     unique_id = Field(default_factory=uuid4)

#       creation_time: datetime = Field(default_factory=lambda: datetime.now(UTC))
# 

#     • datetime.now() needs an argument (UTC).
#     • default_factory expects a callable with no arguments.
#     • lambda acts as a wrapper.
#     • Pydantic calls the lambda for every new instance.
#     • The lambda executes datetime.now(UTC).
#     • Each object gets a fresh UTC timestamp.

# ------------------------------------------------------------------------------------

# creation_time2: datetime = Field(
#     default_factory=datetime.now
# )

#     • datetime.now can be passed directly because it is callable.
#     • Pydantic calls datetime.now() for every new instance.
#     • Each object gets a fresh timestamp.
#     • No timezone is supplied.
#     • Produces a naive datetime (timezone-unaware).
    
# bad Example

from pydantic import BaseModel
from uuid import UUID,uuid4
from datetime import datetime,UTC
import time

class BadExample(BaseModel):
    unique_id:UUID =uuid4()
    creattion_time:datetime=datetime.now(UTC)
    

p1=BadExample()
p2=BadExample()

print(p1)
time.sleep(2)
print(p2) 

print( p1 == p2)  # True 

# good example

from pydantic import BaseModel,Field
from uuid import UUID,uuid4
from datetime import datetime,UTC

class GoodExample(BaseModel):
    unique_id:UUID = Field(default_factory=uuid4)
    creation_time:datetime = Field(default_factory=lambda : datetime.now(UTC)) # this way we did to pass arguemnt UTC nad with help of lambda we calling each time while creating instance
    creation_time2:datetime = Field(default_factory=datetime.now)   # this 
    
    
p1=GoodExample()
p2=GoodExample()

print(p1)
print(p2)

print( p1 == p2)  # False

# we going to place this with computed filed ..but this is different
# Dynamic Value Assigning
# pydantic passes the already validated fields as a dictionary
# data={
#     'model_name': 'gpt',
#     'version': 1
# }

# Only fields before model_attributes are available.

from pydantic import BaseModel,Field

class ModelData(BaseModel):
    
    model_name:str
    version:int =1
    model_attributes: str = Field(
        default_factory=lambda Data:f"{Data['model_name']}:{Data['version']}")
    
    
m1=ModelData(model_name='gpt')
print(m1)


# question
"""
Create an ExperimentRun(BaseModel) for an ML training tracker with:

experiment_name: str (required, non-nullable)
parent_run_id: str | None (required key, can be None)
learning_rate: float = 0.001 (optional, non-nullable)
run_id: UUID (auto-generated fresh UUID per instance via default_factory)
metrics: dict[str, float] (defaults to a fresh empty dict {} via default_factory)

Test creating 2 separate runs and verify run1.run_id != run2.run_id!
"""

from pydantic import BaseModel,Field,ValidationError
from uuid import UUID,uuid4

class ExperimentRun(BaseModel):
    
    experiment_name: str
    parent_run_id : str | None
    learning_rate:float=0.001
    run_id:UUID =Field(default_factory=uuid4)
    metrics:dict[str,float] = Field(default_factory=dict)
    
try:
    e1=ExperimentRun(experiment_name='test',parent_run_id='A56')
    e2=ExperimentRun(experiment_name='test2',parent_run_id='A65')
except ValidationError as e:
    print(e.errors())
else:
    print(e1.run_id != e2.run_id)
    