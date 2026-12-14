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