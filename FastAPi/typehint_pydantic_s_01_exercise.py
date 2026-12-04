
# ============================================================
# 1. EMPLOYEE ONBOARDING
# ============================================================
# An HR application receives new employee details.
#
# Create a data model for an employee with:
# - employee_id
# - full_name
# - age
# - email
# - department
# - annual_salary
# - is_active
#
# Requirements:
# - Validate incoming employee data.
# - Reject invalid data.
# - Create and print an employee record for a valid payload.
# - Test with multiple employee payloads, including invalid values.

from pydantic import BaseModel,ValidationError
from typing import Literal
from enum import Enum

class Role(Enum):
    INTERN='Intern'
    DEVELOPER='Developer'
    MANAGER='Manager'
    HR='Hr'
    
    

class Employee(BaseModel):
    
    employee_id:int | str
    full_name:str
    age:int
    email:str
    department:Literal['IT','FINANCE','ADMIN']
    role:Role
    annual_salary:int
    is_activae:bool

raw_data1={
    'employee_id':123,
    'full_name':'rushikesh A bandekar',
    'age':28,
    'email':'rb@gmail.com',
    'department':'IT',
    'role':'Intern',
    'annual_salary':5_00_000,
    'is_activae':True
}

raw_data2={    
    'full_name':'rushikesh A bandekar',
    'age':28,
    'email':'rb@gmail.com',
    'department':'security',
    'role':Role.INTERN,
    'annual_salary':5_00_000,
    'is_activae':True
    }
    

try:
    e1=Employee(**raw_data1)
except ValidationError as e:
    
    for err in e.errors():
        print(f"type:-{err['type']},  filed:- {err['loc']}, Message:-{err['msg']}, input_parameter:-{err['input']}")

else:
    print(e1)
    print(e1.role)
    print(e1.role.name)
    print(e1.role.value)


finally:
    print('thank you for your visit')

    
    

    
    
# ============================================================
# 2. USER REGISTRATION API
# ============================================================
# A web application receives user registration requests.
#
# Create a model with:
# - username
# - email
# - password
# - age
# - phone_number
#
# Requirements:
# - Define appropriate types for every field.
# - Make phone_number optional.
# - Validate registration payloads.
# - Test missing fields, null values and incorrect data types.
# - Display validation errors when a request is invalid.

from pydantic import BaseModel,ValidationError

class Registration(BaseModel):
    username:str
    email:str
    password:str
    age:int
    phonenumber:str|None =None

raw_data1={'username':'hrishi',
          'email':'rb@gmail.com',
          'password':'asd654',
          'age':28,
        
          }  

raw_data2={
          'email':'rb@gmail.com',
          'password':'asd654',
          'age':28,
          'phonenumber':7448259022
          }  
try:
    u1=Registration(**raw_data2)
except ValidationError as  e:
    for error in e.errors():
        print(f"type:-{error['type']}, filed :- {error['loc']} , Message : {error['msg']}, input_passed :- {error['input']}")
        
else:
    print(u1)



# ============================================================
# 3. PRODUCT CATALOG API
# ============================================================
# An e-commerce application stores product information.
#
# Create a Product model with:
# - product_id
# - product_name
# - category
# - price
# - stock_quantity
# - tags
# - is_available
#
# Requirements:
# - Validate a list of incoming product records.
# - Accept multiple tags for a product.
# - Calculate the total inventory value of all valid products.
# - Handle invalid product records without crashing the entire process.


from pydantic import BaseModel,ValidationError,Field
from typing import Literal
from enum import Enum


class Product_Name(Enum):
    
    Laptop='Laptop'
    Office_Chair='Office Chair'
    Wireless_Mouse="Wireless Mouse"
    USB_Cable="USB Cable"
    Bluetooth_Speaker="Bluetooth Speaker"
    Keyboard='Keyboard'
    Gaming_Monitor='Gaming Monitor'
    Smartphone='Smartphone'
    Tablet='Tablet'
    Headphones='Headphones'
    Webcam='Webcam'
    
    
    
class Product(BaseModel):
    
    product_id:int
    product_name:Product_Name
    category:Literal['Electronics','Accessories','Furniture']
    price:int = Field(gt=0)
    stock_quantity:int = Field(ge=0)  
    tags:list[str]
    is_available:bool
    
products = [
    # Valid records
    {
        "product_id": 101,
        "product_name": "Laptop",
        "category": "Electronics",
        "price": 75000.00,
        "stock_quantity": 10,
        "tags": ["computer", "technology", "office"],
        "is_available": True
    },
    {
        "product_id": 102,
        "product_name": "Wireless Mouse",
        "category": "Accessories",
        "price": 899.50,
        "stock_quantity": 50,
        "tags": ["wireless", "computer", "peripheral"],
        "is_available": True
    },
    {
        "product_id": 103,
        "product_name": "Office Chair",
        "category": "Furniture",
        "price": 5500.00,
        "stock_quantity": 15,
        "tags": ["office", "furniture", "ergonomic"],
        "is_available": True
    },
    {
        "product_id": 104,
        "product_name": "USB Cable",
        "category": "Accessories",
        "price": 299.00,
        "stock_quantity": 100,
        "tags": ["usb", "charging"],
        "is_available": True
    },
    {
        "product_id": 105,
        "product_name": "Bluetooth Speaker",
        "category": "Electronics",
        "price": 2499.00,
        "stock_quantity": 0,
        "tags": ["audio", "bluetooth", "music"],
        "is_available": False
    },

    # Invalid records
    {
        "product_id": "ABC",
        "product_name": "Keyboard",
        "category": "Accessories",
        "price": 1500.00,
        "stock_quantity": 20,
        "tags": ["computer", "typing"],
        "is_available": True
    },
    {
        "product_id": 107,
        "product_name": "Gaming Monitor",
        "category": "Electronics",
        "price": -12000.00,
        "stock_quantity": 5,
        "tags": ["gaming", "display"],
        "is_available": True
    },
    {
        "product_id": 108,
        "product_name": "Smartphone",
        "category": "Electronics",
        "price": 25000.00,
        "stock_quantity": -5,
        "tags": ["mobile", "android"],
        "is_available": True
    },
    {
        "product_id": 109,
        "product_name": "Tablet",
        "category": "Electronics",
        "price": 18000.00,
        "stock_quantity": 10,
        "tags": "electronics",
        "is_available": True
    },
    {
        "product_id": 110,
        "product_name": "",
        "category": "Electronics",
        "price": 15000.00,
        "stock_quantity": 8,
        "tags": ["tablet"],
        "is_available": True
    },
    {
        "product_id": 111,
        "product_name": "Headphones",
        "category": "Electronics",
        "price": "expensive",
        "stock_quantity": 12,
        "tags": ["audio"],
        "is_available": True
    },
    {
        "product_id": 112,
        "product_name": "Webcam",
        "category": "Accessories",
        "price": 3200.00,
        "stock_quantity": 10,
        "tags": ["camera", "streaming"],
        "is_available": "yes"
    }
]


valid_data : list =[]

for product in products:
    
    try :
        
            p1=Product(**product)
            
    except ValidationError as e:
        
        print("*"*50)
        print(e.error_count())
        
        for i in e.errors():
            print(f'type:-{i['type']},  Message:-{i['msg']} ')
        print("*"*50)

    else:
        print("*"*50)
        print(p1)
        valid_data.append(p1)
        print("*"*50)
        
tota_inventory_value=sum(list(map(lambda x : (x.price * x.stock_quantity),valid_data)))
    
print(tota_inventory_value)

# ============================================================
# 4. ORDER CREATION SERVICE
# ============================================================
# An online store receives order requests from its checkout service.
#
# Create an Order model with:
# - order_id
# - customer_id
# - product_ids
# - quantities
# - total_amount
# - payment_status
# - delivery_address
#
# Requirements:
# - payment_status must be one of: "pending", "paid", "failed".
# - Validate incoming order data.
# - Make sure product_ids and quantities are represented with
#   suitable types.
# - Test valid orders, invalid statuses and missing fields.




# ============================================================
# 5. PAYMENT GATEWAY RESPONSE
# ============================================================
# Your application receives responses from an external payment gateway.
#
# Create a model with:
# - transaction_id
# - order_id
# - amount
# - currency
# - payment_status
# - payment_method
# - gateway_message
#
# Requirements:
# - payment_status must support: "success", "pending", "failed".
# - gateway_message may be absent or null.
# - Validate gateway responses before processing them.
# - Process successful and failed payment responses differently.
# - Test malformed and incomplete responses.


# ============================================================
# 6. API PAGINATION PARAMETERS
# ============================================================
# A REST API accepts pagination parameters from clients.
#
# Create a model for:
# - page
# - page_size
# - sort_by
# - sort_order
# - search
#
# Requirements:
# - page and page_size must be integers.
# - sort_order must be "asc" or "desc".
# - search may be absent or null.
# - Validate incoming query parameters.
# - Test numeric strings, invalid values and omitted parameters.


# ============================================================
# 7. APPLICATION CONFIGURATION
# ============================================================
# A backend service loads its configuration from environment-style data.
#
# Create a configuration model with:
# - app_name
# - environment
# - debug
# - port
# - database_url
# - allowed_hosts
#
# Requirements:
# - environment must be "development", "testing" or "production".
# - Validate the configuration before the application starts.
# - Test valid configuration and invalid configuration values.
# - Compare normal validation with strict validation.


# ============================================================
# 8. CUSTOMER SUPPORT TICKET
# ============================================================
# A customer support platform receives ticket submissions.
#
# Create a SupportTicket model with:
# - ticket_id
# - customer_id
# - subject
# - description
# - priority
# - status
# - assigned_agent_id
# - attachment_urls
#
# Requirements:
# - priority must be "low", "medium", "high" or "urgent".
# - status must be "open", "in_progress", "resolved" or "closed".
# - assigned_agent_id may be absent or null.
# - Validate incoming tickets.
# - Test tickets with valid and invalid priority/status values.


# ============================================================
# 9. EMPLOYEE PERFORMANCE API
# ============================================================
# An internal HR service receives employee performance reviews.
#
# Create a PerformanceReview model with:
# - employee_id
# - reviewer_id
# - review_period
# - rating
# - strengths
# - improvement_areas
# - promotion_recommended
#
# Requirements:
# - strengths and improvement_areas must support multiple entries.
# - promotion_recommended must be a boolean.
# - Validate incoming review data.
# - Process a collection of reviews and identify employees
#   recommended for promotion.


# ============================================================
# 10. LOG EVENT INGESTION
# ============================================================
# A monitoring service receives application log events.
#
# Create a LogEvent model with:
# - timestamp
# - service_name
# - environment
# - log_level
# - message
# - request_id
# - metadata
#
# Requirements:
# - log_level must be "DEBUG", "INFO", "WARNING", "ERROR" or "CRITICAL".
# - request_id may be absent or null.
# - metadata may contain different kinds of values.
# - Validate incoming log events.
# - Process a batch of events and count events by log level.


# ============================================================
# 11. MACHINE LEARNING PREDICTION REQUEST
# ============================================================
# A model-serving API receives prediction requests.
#
# Create a PredictionRequest model with:
# - request_id
# - model_name
# - features
# - return_probabilities
# - version
#
# Requirements:
# - features must represent feature names and numeric values.
# - version may be an integer or a string.
# - Validate requests before passing them to a prediction function.
# - Test missing features, invalid feature values and both
#   supported version formats.


# ============================================================
# 12. MACHINE LEARNING PREDICTION RESPONSE
# ============================================================
# A model-serving application returns prediction results.
#
# Create a PredictionResponse model with:
# - request_id
# - model_name
# - prediction
# - confidence
# - probabilities
# - processing_time_ms
#
# Requirements:
# - prediction may contain a class label or a numeric result.
# - probabilities must support class labels and numeric scores.
# - Validate the response before returning it to the API client.
# - Test classification-style and regression-style responses.


# ============================================================
# 13. DATA PIPELINE JOB REQUEST
# ============================================================
# A data platform receives requests to run ETL jobs.
#
# Create a PipelineJob model with:
# - job_id
# - source
# - destination
# - job_type
# - schedule
# - parameters
# - notification_emails
#
# Requirements:
# - job_type must be "full_load", "incremental" or "backfill".
# - schedule may be absent or null.
# - parameters may contain different configuration values.
# - Validate job requests before execution.
# - Test valid requests and invalid job types.


# ============================================================
# 14. BATCH DATA IMPORT
# ============================================================
# Your application imports customer records from an external CSV/API source.
#
# Create a Customer model with:
# - customer_id
# - name
# - email
# - age
# - city
# - credit_limit
# - is_verified
#
# Requirements:
# - Validate every incoming record.
# - Separate valid records from invalid records.
# - Keep the validation details for each rejected record.
# - Print the number of received, accepted and rejected records.
# - Test a batch containing both valid and invalid records.


# ============================================================
# 15. E-COMMERCE CHECKOUT REQUEST - MINI PROJECT
# ============================================================
# Build the request-validation layer for an e-commerce checkout API.
#
# Create suitable models for:
#
# Customer:
# - customer_id
# - full_name
# - email
# - phone_number
#
# Address:
# - street
# - city
# - state
# - postal_code
# - country
#
# OrderItem:
# - product_id
# - product_name
# - quantity
# - unit_price
#
# CheckoutRequest:
# - order_id
# - customer
# - shipping_address
# - items
# - payment_method
# - coupon_code
#
# Requirements:
# - payment_method must be "card", "upi" or "net_banking".
# - coupon_code may be absent or null.
# - Validate nested customer, address and item data.
# - Calculate the order total from the validated items.
# - Test a valid checkout request and multiple invalid payloads.
# - Display useful validation details when checkout data is rejected.

