import bcrypt
from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine(
    "sqlite:///./tickets.db", connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    password_hash = Column(String, nullable=False)


Base.metadata.create_all(engine)

app = FastAPI()


class RegisterRequest(BaseModel):
    name: str
    email: str
    password: str


@app.post("/api/auth/register", status_code=201)
def register(data: RegisterRequest):
    hashed = bcrypt.hashpw(data.password.encode(), bcrypt.gensalt()).decode()
    with SessionLocal() as db:
        user = User(name=data.name, email=data.email, password_hash=hashed)
        db.add(user)
        db.commit()
        db.refresh(user)
        return {"id": user.id, "name": user.name, "email": user.email}