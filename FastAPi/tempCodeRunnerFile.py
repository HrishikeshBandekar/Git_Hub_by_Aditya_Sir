from pydantic import BaseModel,field_validator,ValidationError

class SafeStudent(BaseModel):
    age:int
    
    @field_validator('age',mode='wrap')
    @classmethod
    def safe_age(cls, v : Any, handler)->int:
        print(" 1. before handler/pydantic validation:-", repr(v))
        
        try:
            result=handler(v)
        except ValidationError :
            print(f"handler failed !!, now return fallback 18 ")
            return 18
        else:
            print(" 2. after handler/pydantic validation :-", repr(result))    
            return result 
        
s1=SafeStudent(age='21')
print(s1)

s2=SafeStudent(age="unknown_value")
print(s2)