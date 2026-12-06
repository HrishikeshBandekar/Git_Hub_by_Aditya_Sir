from pydantic import BaseModel,Field,ValidationError
from uuid import UUID,uuid4

class ExperimentRun(BaseModel):
    
    experiment_name: str
    parent_run_id : str | None
    learning_rate:float=0.001
    run_id:UUID =Field(default_factory=uuid4)
    metrics:dict[str,float] = Field(default_factory=dict)
    
try:
    e1=ExperimentRun(experiment_name='test',parent_run_id='A56')
    e2=ExperimentRun(experiment_name='test2',parent_run_id='A65')
except ValidationError as e:
    print(e.errors())
else:
    print(e1.run_id != e2.run_id)