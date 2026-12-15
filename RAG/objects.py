from pydantic import BaseModel, Field


class Answer(BaseModel):
    
    answer: str = Field(description="the answer that is needed for the user's question")
    context: str = Field(description="the context that the agent used to reply to the user's question")