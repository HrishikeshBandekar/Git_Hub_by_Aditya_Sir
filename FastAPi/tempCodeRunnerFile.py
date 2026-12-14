from pydantic import BaseModel,Json

class Model(BaseModel):
    data1:Json
    data2:Json[dict[str,int]]
    

m1=Model(data1='{"name":"ram","age":25}',
         data2='{"class":12,"age":27}')

print(m1)
print(type(m1.data1))  #<class 'dict'>