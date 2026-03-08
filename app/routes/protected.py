from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from jose import jwt

from ..database import get_db
from ..models import Permission
from ..auth import SECRET_KEY, ALGORITHM

router = APIRouter(prefix="/data", tags=["Protected"])

security = HTTPBearer()


def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):

    token = credentials.credentials

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except:
        raise HTTPException(status_code=401, detail="Invalid or expired token")


def check_permission(permission: str):

    def permission_checker(payload=Depends(verify_token), db: Session = Depends(get_db)):

        agent_id = payload["agent_id"]

        perm = db.query(Permission).filter(
            Permission.agent_id == agent_id,
            Permission.permission == permission
        ).first()

        if not perm:
            raise HTTPException(status_code=403, detail="Permission denied")

        return payload

    return permission_checker


@router.get("/weather")
def get_weather(payload=Depends(check_permission("read_weather"))):

    return {
        "message": "Protected weather data",
        "agent_id": payload["agent_id"]
    }