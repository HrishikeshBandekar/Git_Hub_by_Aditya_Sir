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
        



        
# datetime in pydantic

# industry standard date format yyyy-mm-dd

# from datetime import date, datetime, time, timedelta
# pydantic accepts below datetime types
# datetime.date
# datetime.time
# datetime.datetime
# datetime.timedelta

# 1. datetime.date
#  - Stores only a date.
#  - Format:
#    YYYY-MM-DD
#  - Example:
#    2026-12-14


# 2. datetime.time
#  - Stores only a time.
#  - Format:
#    HH:MM:SS
#  - Example:
#    10:30:45


# 3. datetime.datetime
#  - Stores both date and time.
#  - Format:
#    YYYY-MM-DD HH:MM:SS
#    YYYY-MM-DDTHH:MM:SS   (ISO format)
#  - Examples:
#    2026-12-14 22:30:45
#    2026-12-14T22:30:45

#    YYYY-MM-DD T HH:MM:SS
#        Date     |   Time


# 4. datetime.timedelta
#  - Stores a duration (time difference).
#  - Format:
#    P[nD]T[nH][nM][nS]

#    P  -> Period
#    D  -> Days
#    T  -> Time part starts
#    H  -> Hours
#    M  -> Minutes
#    S  -> Seconds

#  - Examples:
#    PT30M          -> 30 Minutes
#    PT2H           -> 2 Hours
#    PT2H30M        -> 2 Hours 30 Minutes
#    P5D            -> 5 Days
#    P3DT12H30M5S   -> 3 Days 12 Hours 30 Minutes 5 Seconds


# Pydantic date types

# PastDate :  value must be in the past( less than current date)

# FutureDate : value must be in the future ( greater than current date)

# PastDatetime : like PastDate, but for datetime

# FutureDatetime : like FutureDate, but for datetime

# AwareDatetime : like datetime, with  timezone info

# NaiveDatetime : like datetime,without timezone info



# SecretStr:
# - used to mask the sensative string data
# - Actual value can be accessed using get_secret_value().
# - Commonly used for passwords, API keys, and tokens.



# Url Validation
# AnyUrl     -> Any valid URL scheme.
# AnyHttpUrl -> Only http/https URLs.
# HttpUrl    -> Only http/https URLs with a valid public domain (TLD). like '.com' , '.in' ..this are top level domain or public domain

# AnyUrl
# ✅ http://example.com
# ✅ https://example.com
# ✅ ftp://example.com
# ✅ postgresql://localhost/db

# AnyHttpUrl
# ✅ http://example.com
# ✅ https://example.com
# ✅ http://localhost
# ❌ ftp://example.com

# HttpUrl
# ✅ http://example.com
# ✅ https://google.com
# ❌ http://localhost
# ❌ ftp://example.com







# EmailStr
# - Validates email addresses.
# - Rejects invalid email formats.
# - Internally stores the value as a string.
# - Requires the email-validator package.

# FilePath
# - Path must exist.
# - path Must point to a file.
# - example  :- C:\Users\rushi\Projects\test.txt

# DirectoryPath
# - Path must exist.
# - Must point to a directory/folder.
# - example :- C:\Users\rushi\Projects

# ByteSize:-
# Converts values like "10 MB", "5 GB"(human readable size format) into bytes.
# so later we can use it for validation, like more than 100000 (10 MB) bytes not allowed , so for that file size needs to be in bytes
# human_redable() :- from bytes to  human readable size format( out put comes in binary units)

# 1. Decimal Units (Base = 1000)
	
	# Unit	Full Form	Value
	# KB	Kilobyte	1,000 Bytes
	# MB	Megabyte	1,000 KB
	# GB	Gigabyte	1,000 MB

	
	
# 2. Binary Units (Base = 1024)
	
	
	# Unit	Full Form	Value
	
	# KiB	Kibibyte	1,024 Bytes
	# MiB	Mebibyte	1,024 KiB
	# GiB	Gibibyte	1,024 MiB



from datetime import date, datetime, time, timedelta

from pydantic import BaseModel,PastDate,FutureDate,AwareDatetime,SecretStr,HttpUrl,EmailStr,FilePath,ByteSize


class Model(BaseModel):
   
    d: date 
    dt: datetime 
    t: time 
    td: timedelta
    pd:PastDate
    fd:FutureDate
    adt:AwareDatetime
    Password:SecretStr
    url:HttpUrl
    email:EmailStr
    path:FilePath
    size:ByteSize


m = Model(
    
    d='2024-02-02',
    dt='2026-12-14T22:21:41.592796+05:30',
    t="04:08:16",
    td='P3DT12H30M5S',
    pd='2026-12-01',
    fd="2031-12-01",
    adt="2026-12-14T22:45:55+05:30",
    Password="edjh654321",
    url='https://localhost',
    email='rushikesh@gmail.com',
    path=r"C:\Users\rushi\Desktop\Brain works AI & ML\Git & GitHub\Aditya Sir learning (git_hub_typehint_pydantic\FastAPi\pydantic_Session_4.py",
    size='10 MB'
)

print(m.model_dump())
print(m.Password.get_secret_value())  # accessing secretstr
print(m.size.human_readable())



# json
# converts the json string into dictionary

from pydantic import BaseModel,Json

class Model(BaseModel):
    data1:Json
    data2:Json[dict[str,int]]
    

m1=Model(data1='{"name":"ram","age":25}',
         data2='{"class":12,"age":27}')

print(m1)
print(type(m1.data1))  #<class 'dict'>




