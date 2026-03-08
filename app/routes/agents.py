from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Agent
from ..schemas import AgentCreate, AgentResponse
from ..auth import generate_api_key, hash_key

router = APIRouter(prefix="/agents", tags=["Agents"])


@router.post("/register", response_model=AgentResponse)
def register_agent(agent: AgentCreate, db: Session = Depends(get_db)):

    api_key = generate_api_key()

    db_agent = Agent(
        agent_name=agent.agent_name,
        owner_email=agent.owner_email,
        api_key_hash=hash_key(api_key)
    )

    db.add(db_agent)
    db.commit()
    db.refresh(db_agent)

    return {
        "agent_id": db_agent.id,
        "api_key": api_key
    }