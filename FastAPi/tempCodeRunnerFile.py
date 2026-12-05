from pydantic import BaseModel

class Product(BaseModel):
    
    product_id:int ='abc'
    

p1=Product()
print(p1)