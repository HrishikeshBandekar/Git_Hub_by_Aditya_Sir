from pydantic import BaseModel,field_serializer

class PredictionLog(BaseModel):
    label : str
    confidence : float | None = None
    
    @field_serializer("confidence", when_used="json-unless-none")
    def serialize_Confidence(self, v : float )-> float:
        
        return round(v,3)
    
u1=PredictionLog(label="gpt", confidence="2.3654987")

print(u1.model_dump())
print(u1.model_dump(mode="json"))
print(u1.model_dump_json())