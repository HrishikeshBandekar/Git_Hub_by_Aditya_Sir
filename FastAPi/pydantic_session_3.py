

from pydantic import BaseModel,Field,ValidationError
from decimal import Decimal

class PydanticModel(BaseModel):
    id: int = Field( gt=0 , le=100)
    batch_size : int =Field(gt=0 , multiple_of=8)
    learning_rate : float = Field (gt=0.0 , le=1.0 , allow_inf_nan=False)
    budget : Decimal = Field (gt=0, max_digits=6 , decimal_places=2)
    
# valid
p1=PydanticModel(id=1 , batch_size=24 , learning_rate=0.005 , budget=152.64)
print(p1)

#invalid
try :
    PydanticModel(id=1 , batch_size=15 , learning_rate=0.6 , budget=654.312)
except ValidationError as e:
    
    for error in e.errors():
        print(f" filed:-{error['loc']} ,  Message:- {error['msg']}")
        
        
        
# string Constriants and Annotated,Regex
#

# Annotated
# Synatx:-Annotated[DataType, constraint/Metadata/others]
# main purpose is reuability of valiadtion rules/constriants
# 1. used to Attach validation rules/constraints, reuse it accorss multiple fileds
# 2. also used to attach metadata


# StringConstraints

# StringConstraints:- used for  string-specific data validation and data transformation
# StringConstriants only used with Annoted ,not stand alone
# order of execution of Options in StringConstraints
# coercion & strictness (strict)
# Whitespace stripping (strip_whitespace):
# Length validation (min_length, max_length)
# Regex matching (pattern)
# Case conversion (to_upper, to_lower)

# +------------------+-------------------------------------+------------------------------------------------------------------+
# | Parameter        | Meaning                             | Example                                                          |
# +------------------+-------------------------------------+------------------------------------------------------------------+
# | strict           | Prevents type conversion            | Annotated[str, StringConstraints(strict=True)]                   |
# | strip_whitespace | Removes leading/trailing spaces     | Annotated[str, StringConstraints(strip_whitespace=True)]         |
# | min_length       | Minimum string length               | Annotated[str, StringConstraints(min_length=3)]                  |
# | max_length       | Maximum string length               | Annotated[str, StringConstraints(max_length=20)]                 |
# | pattern          | Regex pattern validation            | Annotated[str, StringConstraints(pattern=r'^[A-Z]+$')]           |
# | to_upper         | Converts string to uppercase        | Annotated[str, StringConstraints(to_upper=True)]                 |
# | to_lower         | Converts string to lowercase        | Annotated[str, StringConstraints(to_lower=True)]                 |
# +------------------+-------------------------------------+------------------------------------------------------------------+
# 
# 


# regex:regular expression
# used for pattern matching

# r  -> raw string (Python feature)
# ^ :- Beginning of the string
# $ :- End of the string
# [abc] :- only a  or b or c
# [^abc] : any thing except abc
# [A-Z] :-A to Z
# [a-z] : a to z
# [0-9]:- 0 to 9
# [a-zA-Z]:- a to z ,A to Z

# Quntifiers:- repetation of charater or Count

# []? :- 0 or one 
# []+ :- 1 or more
# []* :- 0 or more
# []{n}: n times
# []{n1,n2} :- from n1 times to n2 times anything(its like between(1 and 10))
# []{n1,} : from n1 to onwards


# # meta character

# \d : any digits
# \D : except digits
# \w : :-Letters, digits, and underscore
# \W :  :-Anything except letters, digits, and underscore



from pydantic import BaseModel,ValidationError,Field,StringConstraints
from typing import Annotated

cleanStringConstraint = Annotated[str , StringConstraints(
    strip_whitespace=True ,min_length=1
)]

roll_number_val=Annotated[str , StringConstraints(
    strip_whitespace=True, to_upper=True , pattern=r"^[a-zA-Z]{2,3}-\d{3}$"
    )]


class BrainWorks(BaseModel):
    name:cleanStringConstraint
    roll_no : roll_number_val
    


# valida scenario

s1=BrainWorks(name=" rushikesh ",roll_no=" AB-123 ")
print(s1)


try:
    BrainWorks(name="  ", roll_no="as-qwfqdqwfg")
except ValidationError as e:
    print(e.error_count())
    for error in e.errors():
       print(f" filed:-{error['loc']}, Message :- {error['msg']} input:-{error['input']}")
        
        

#  example 2

# use of filed and Annotated on list
# PositiveInt :- allow only positive integers
# here Annotated doing data validation of data, which is inside list
# where General Filed validation, doing validation of list itself
# as we gave repr=False now embedding will not be avaible through normal (str/repr)printing
# but while initalizing pydantic model it got initalized 

from pydantic import BaseModel,Field,PositiveInt,ValidationError
from typing import Annotated
 

val=Annotated[float, Field(ge=0.0, le=1.0,allow_inf_nan=False)]

class NewClass(BaseModel):
    id:PositiveInt
    classProb:list[val]=Field(min_length=2, max_length=10)
    embedding:list[val]=Field(min_length=3,max_length=6, repr=False)


# valid
    
n1=NewClass(id=101, classProb=[0.1, 0.6, 1.0] ,embedding=[0.5, 0.6, 0.8, 1.0] )
print(n1)
print(n1.embedding)

# invalid

try :
    NewClass(id=103,classProb=[1.3, 105.5], embedding=[0.6, 0.9])
except ValidationError as e:
    print(e.error_count())
    for error in e.errors():
        print(f"filed:-{error['loc']}, Message:-{error['msg']}")
        


# example
# frozen and strict, deprecated,exclude

#frozen makes filed immutable ( i am not talking about data, it makes filed un-changable itself)
# strict=True means disable coercive Mode
# deprecated :-✅ Marks a field as deprecated.
# ✅ Still works, but users are warned not to use it. in future going to discountinue
# ✅ Useful when migrating APIs or models.
# can also show message but only boolean value  or message at one time

# exclude =True
# Prevents serialization of the field.
# Serialization = converting a model into a dictionary or JSON representation
# exclude=True does NOT hide or remove the attribute.



from pydantic import BaseModel,ValidationError,Field

class User(BaseModel):
    user_name: str = Field(deprecated=True )#,deprecated="from next Month dont need to provide user name")
    user_id: int = Field(strict=True , frozen=True)
    password : str = Field( exclude=True)
    
# valid

u1=User(user_name='Hrishi', user_id=21, password='123@gmail.com')

print(u1)             # password is visible here

print(u1.password)      # password disabled from seralization
print(u1.model_dump())  ## password disabled from seralization

# invalid

# u1.user_id = 654321 # cant update as frozen

# u2=User(user_name='Hrishi',user_id='12', password=132) # cant pass string as disabled coercive

    