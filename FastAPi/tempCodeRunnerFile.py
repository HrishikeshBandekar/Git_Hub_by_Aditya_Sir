from pydantic import BaseModel,Field    
class Books(BaseModel):
    title : str
    co_authors :list["Author"]= Field(default_factory=list) 