from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Agent
from ..auth import verify_key, create_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login")
def agent_login(api_key: str, db: Session = Depends(get_db)):

    agents = db.query(Agent).all()

    for agent in agents:
        if verify_key(api_key, agent.api_key_hash):
            token = create_access_token({"agent_id": str(agent.id)})

            return {
                "access_token": token,
                "token_type": "bearer"
            }

    raise HTTPException(status_code=401, detail="Invalid API key")