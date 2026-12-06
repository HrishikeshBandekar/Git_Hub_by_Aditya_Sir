
# typehint does not enforce data type but Pydantic uses those type hints to perform validation

# Pydantic is a Python library used for data validation and  enforcing data types.
# Pydantic ensures that the data your application receives follows the structure and rules you have defined.
# strict mode :- like fail fast mode, dont convert
# flex Mode:- convert the data
# 2. Converts compatible input values into the expected datatype.
# 3. Example: "25" (str) -> 25 (int).
# 4. It is the default mode 



# install pydantic
# in terminal --> uv pip install pydantic

# common conversion which pydantuic do
# int <--'12',True,False,12.0 only zero allowed in decimal not ther values
# float <-- 12,'12.3','12',Trye,False
# bool <-- 'true','false',1,0,'yes','no','1','0'




# before pydantic

class Student:
    
    def __init__(self,name: str , age:int ,gpa :float):
        self.name=name
        self.age=age
        self.gpa=gpa
        
s1=Student(name='hrishi',age='twenty',gpa=True)
print(s1.name,s1.age,s1.gpa, sep='\n')


# after pydantic
# BaseModel Class Provides below methods(student just inherting)
#    __init__()  -> Initializes the model and validates input data.
#    __str__()   -> Provides a readable string representation.
#    __repr__()  -> Provides a developer-friendly representation.


# BaseModel validates only model fields during object creation.

from pydantic import BaseModel

class Student(BaseModel):
    
    name:str
    age:int
    gpa:float
    status:bool
    
s1=Student(name='rushi',age=28,gpa=2.5,status=True)  # positive scenario
print(s1)

s1=Student(name='rushi',age=True,gpa=True,status='true')  # by default lax mode
print(s1)

# s2=Student(name='ram',age='twenty',gpa=True)  # this will not work
# print(s2)



# real world scenario :- in API data will come in Dictionary Format

raw_data1={
    'name':'rushikesh',
    'age':28,
    'gpa':8.9,
    'status':True
}

s3=Student(**raw_data1) # at function call Python unpacks the dictionary  into keyword arguments.
print(s3)


raw_data2={
    'name':'rushikesh',
    'age':28.9,
    'gpa':8.9,
    'status':True
}

# s4=Student(**raw_data2)   #n this not work
# print(s4)

"""
# ValidationError
# ValidationError.errors() :- method retuns list of dictionaries 

# Key	    Meaning
# type	    Type of validation error
# loc  	     field Which caused the error
# msg	     Human-readable error message
# input	     The invalid value provided

# VlidationError.error_count() :- return number of errors

example :-->
[
    {
        'type': 'string_type',
        'loc': ('name',),
        'msg': 'Input should be a valid string',
        'input': 123
    },
    {
        'type': 'int_parsing',
        'loc': ('age',),
        'msg': 'Input should be a valid integer',
        'input': 'abc'
    },
    {
        'type': 'float_parsing',
        'loc': ('gpa',),
        'msg': 'Input should be a valid number',
        'input': 'xyz'
    }
]

"""


from pydantic import ValidationError 

raw_data3={
    'name':123,
    'age':25.3,
    'gpa':None
}

try :
    s5=Student(**raw_data3)
except ValidationError as e:
    print(f' total number of errors {e.error_count()}')
    print(e.errors())
    for d in e.errors():
        print(f'error type :-{d['type']} , error field:-{d['loc']} , error message:-{d['msg']}, error input:-{d['input']}  ')


else:
    print(s5)
    
"""
Try writing a small Product(BaseModel) in your notebook with fields:
product_id: int, name: str, price: float, in_stock: bool,
and test it with:

Valid coerced(lax) inputs (product_id="50", price="199.99", in_stock="1").
A broken input inside try / except ValidationError as e: and print e.error_count().
"""

from pydantic import BaseModel,ValidationError

class Product(BaseModel):
    product_id:int
    name:str
    price:float
    in_stock:bool

row_data4={
    'product_id':50,
    'price':'199.99',
    'in_stock':'1'
}

try:
    p1=Product(**row_data4)
except ValidationError as e:
    print(e.error_count())
    print(e.errors())


"""
Field type annotations

1. Required + Non-Nullable
2. Required + Nullable
3. Optional + Non-Nullable
4. Optional + Nullable

name : str               --> required + Non-Nullable
name : str | None        --> required + Nullable
name : str ='rushi'      --> Non-Required + Non-Nullable
name : str | None = None --> Not-Required + Nullable

"""

from pydantic import BaseModel,ValidationError

class Product(BaseModel):
    
    product_id:int               # required + non-nullable
    name: str | None             # required + nullable
    price: float =100.00         # Optional + non-nullable
    in_stock:bool | None =None   # Optional + nullable
    
raw_data5={
    'product_id':105,            # this is positive scenario
    'name':'rushi',
    'price':200,
    'in_stock':True
}

raw_data6={                     # negative scenario
 #   'product_id':105,           
    'name':None, 
    'price':None,
 #   'in_stock':True
}


p1=Product(**raw_data5)
print(p1)

try:
    p2=Product(**raw_data6)
except ValidationError as e:
    for error in e.errors():
        print(f'type :-{error['type']}, filed :- {error['loc']} ,Message :- {error['msg']} , user_input :-{error['input']}')
        
        


    