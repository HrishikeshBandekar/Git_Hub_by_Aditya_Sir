from pydantic import BaseModel
from typing import TypeVar,Generic

InputT=TypeVar("InputT")
OutputT=TypeVar("OutputT")

class EvalRecord(BaseModel, Generic[OutputT,InputT]):
    input_data:InputT
    output_data:OutputT
    
class Prompt(BaseModel):
    text: str

class Answer(BaseModel):
    response: str
    confidence: float
    
ev=EvalRecord[Prompt,Answer](             # here position of data type is matters
    input_data={"text":"hi !!!"},
    output_data= {"response":"hello", "confidence":0.98}  
)

print(ev)