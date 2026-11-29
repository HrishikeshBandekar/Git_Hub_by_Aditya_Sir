
from pydantic import BaseModel,ValidationError

class Product(BaseModel):
    
    product_id:int               # required + non-nullable
    name: str | None             # required + nullable
    price: float =100.00         # not-required + non-nullable
    in_stock:bool | None =None   # not-required + nullable
    
raw_data5={
    'product_id':105,            # this is positive scenario
    'name':'rushi',
    'price':200,
    'in_stock':True
}

raw_data6={         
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