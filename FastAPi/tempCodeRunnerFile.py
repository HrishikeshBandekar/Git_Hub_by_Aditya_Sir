from pydantic import BaseModel, TypeAdapter, EmailStr, Field


# STEP 1: Create Customer model

class Customer(BaseModel):
    customer_id: int
    name: str = Field(min_length=3)
    email: EmailStr
    age: int = Field(ge=18, le=100)
    is_active: bool = True
    tags: list[str] = []


# STEP 2: Create TypeAdapter for list of customers

adapter = TypeAdapter(list[Customer])


# Incoming JSON data
customer_json = """
[
    {
        "customer_id": "101",
        "name": "Rahul Sharma",
        "email": "rahul@gmail.com",
        "age": "25",
        "is_active": true,
        "tags": ["premium", "regular"]
    },
    {
        "customer_id": "102",
        "name": "Priya",
        "email": "priya@gmail.com",
        "age": "30",
        "is_active": false,
        "tags": ["new"]
    },
    {
        "customer_id": "103",
        "name": "Amit",
        "email": "amit@gmail.com",
        "age": "28"
    }
]
"""


# STEP 3: Validate JSON string

customers = adapter.validate_json(customer_json)

print("VALIDATED DATA:")
print(customers)

print(type(customers))
# <class 'list'>

print(type(customers[0]))
# <class '__main__.Customer'>


# STEP 4: Validate normal Python data

python_data = [
    {
        "customer_id": "104",
        "name": "Rohan",
        "email": "rohan@gmail.com",
        "age": "35"
    }
]

validated_data = adapter.validate_python(python_data)

print("\nPYTHON VALIDATION:")
print(validated_data)


# STEP 5: Serialize into Python objects

python_output = adapter.dump_python(customers)

print("\nPYTHON SERIALIZATION:")
print(python_output)

print(type(python_output))
# <class 'list'>

print(type(python_output[0]))
# <class 'dict'>


# STEP 6: Serialize into JSON bytes

json_output = adapter.dump_json(customers)

print("\nJSON SERIALIZATION:")
print(json_output)

print(type(json_output))
# <class 'bytes'>


# STEP 7: Generate JSON Schema

schema = adapter.json_schema(indent=4)

print("\nJSON SCHEMA:")
print(schema)