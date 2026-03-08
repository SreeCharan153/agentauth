from pydantic import BaseModel
from uuid import UUID


class AgentCreate(BaseModel):
    agent_name: str
    owner_email: str


class AgentResponse(BaseModel):
    agent_id: UUID
    api_key: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str