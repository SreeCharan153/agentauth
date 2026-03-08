from fastapi import FastAPI

from .database import Base, engine
from .routes import agents, protected , auth

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AgentAuth")

app.include_router(agents.router)
app.include_router(protected.router)
app.include_router(auth.router)