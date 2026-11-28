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

raw_data={
    'name':'rushikesh',
    'age':28,
    'gpa':8.9,
    'status':True
}

s3=Student(**raw_data)
print(s3)