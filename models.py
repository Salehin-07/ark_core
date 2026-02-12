from pydantic import BaseModel, Field 

class Response(BaseModel):
    ToolUsed : str = Field(description='Return the name of tools used')
    MainResponse : str = Field(description='The Full and Main Response by the Agent')
    ShortResponse : str = Field(description='Tge Short response by the Agent')
    Token : int = Field(description='How many tokens were used for this response')


