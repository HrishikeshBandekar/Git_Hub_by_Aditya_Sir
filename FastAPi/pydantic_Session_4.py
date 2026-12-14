# Literal and StrEnum

# Enum
# - Generic enumeration type.
# - Values can be string, int, float, etc.


# StrEnum
# - Special Enum for string values.
# - Behaves exactly like a string.
# - Preferred when API/JSON data contains fixed string choices.

from pydantic import BaseModel,ValidationError
from typing import Literal
from enum import StrEnum

class Fee_Status(StrEnum):
    PENDING='pending'
    PAID='paid'
    FAILED='failed'

class Student(BaseModel):
    name:str
    mode:Literal['offline','online']

class BrainWorks(BaseModel):
    name_student_info:Student
    fee_status:Fee_Status
    
s1=Student(name="hrishi",mode="online")
print(s1)
b1=BrainWorks(name_student_info=s1, fee_status=Fee_Status.FAILED)
b2=BrainWorks(name_student_info={"name":"shubham", "mode":'offline'}
              ,fee_status='pending' )

print(b1.name_student_info.name)
print(b1.name_student_info.mode)
print(b1.fee_status)
print(b1.fee_status.name)
print(b1.fee_status.value)


try:
    BrainWorks(name_student_info={"name":"ram", "mode":'hybrid'}
              ,fee_status='waiting' )
except ValidationError as e:
    for error in e.errors():
        print(f"{error['loc']} -- > {error['msg']}")

# UUID Validation

from pydantic import BaseModel,ValidationError
from uuid import UUID

class User(BaseModel):
    id:UUID
    name:str

# valid
   
u1=User(id="550e8400-e29b-41d4-a716-446655440000" , name='ram')

print(u1)

#invalid scenario

try: 
    User(id="550e8400-e29b-41d4-716-446655123456", name='Sham')
except ValidationError as e:
    for error in e.errors():
        print(f'filed:-{error['loc']} , Message:-{error['msg']}')
        
        

# industry standard date format yyyy-mm-dd

# explore date from our side

# pastdate
# futuredate
#timestamp(datetime)

# pastdate :-


from datetime import date, datetime, time, timedelta

from pydantic import BaseModel


class Model(BaseModel):
    d: date = None
    dt: datetime = None
    t: time = None
    td: timedelta = None


m = Model(
    d=1679616000.0,
    dt='2032-04-23T10:20:30.400+02:30',
    t=time(4, 8, 16),
    td='P3DT12H30M5S',
)

print(m.model_dump())
"""
{'d': datetime.date(2023, 3, 24), 'dt': datetime.datetime(2032, 4, 23, 10, 20, 30, 400000, tzinfo=TzInfo(+02:30)), 't': datetime.time(4, 8, 16), 'td': datetime.timedelta(days=3, seconds=45005)}
"""




