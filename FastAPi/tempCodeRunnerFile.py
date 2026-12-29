from pydantic import BaseModel,SerializationInfo,SecretStr,model_serializer

class ProblemProviderConfig(BaseModel):
    provider: str
    api_key: SecretStr
    fallback: str | None =None
    
    @model_serializer
    def custom_func(self)-> dict:
        return {"provider":self.provider,
                "api_key":self.api_key.get_secret_value(),
                "fallback":self.fallback}
        
ppc=ProblemProviderConfig(provider="gpt", api_key="qwr-qer-q" )

print(ppc.model_dump(exclude_none=True,exclude={'api_key'}))