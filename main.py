from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from settings import settings

from models import User  
from database import engine, SessionLocal
from schemas import TokenResponse, UserCreate, UserUpdate, UserResponse
from security import hash_password, verify_password, create_access_token
from dependencies import get_db, get_current_user


import crud
import models
models.Base.metadata.create_all(bind=engine)


app = FastAPI(title=settings.app_name)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        

@app.get("/health_check")
async def ping():
    return{"result":"healthy"}

        
@app.get("/read_app_name")
def read_root():
    return{
        "app": settings.app_name,
        "debug": settings.debug
    }


@app.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = User(
        email=user.email,
        hashed_password=hash_password(user.password),
        name =user.name
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "User created"}



@app.post("/users", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)


@app.get("/users", response_model=list[UserResponse])
def read_users(db: Session = Depends(get_db)):
    return crud.get_users(db)


@app.get("/users/{user_id}", response_model=UserResponse)
def read_user(user_id: int, db: Session = Depends(get_db)):
    user = crud.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@app.put("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserUpdate, db: Session = Depends(get_db)):
    updated = crud.update_user(db, user_id, user)
    if not updated:
        raise HTTPException(status_code=404, detail="User not found")
    return updated


@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_user(db, user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted"}



@app.post("/login", response_model=TokenResponse)
def login(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user or not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": db_user.email})
    return {"access_token": token, "token_type": "bearer"}



@app.get("/protected")
def protected_route(current_user: User = Depends(get_current_user)):
    return {
        "message": "You are authenticated",
        "email": current_user.email
    }







@app.get("/hello/{name}")
def say_hello(name: str):
    return {"greeting": f"Hello {name}"}



@app.get("/enterprizeteam")
async def office (
    Appsupport: int,
    finaclesupport: int,
    Dbsupport: int,
    Devops: int,
    offtheshelf: int,
    AppDev: int    
) -> dict :
  return{
      
      "Appsupport": Appsupport,
        "FinacleSupport": finaclesupport,
        "DBSupport": Dbsupport,
        "DevOps": Devops,
        "OffTheShelf": offtheshelf,
        "AppDev": AppDev
  }
  #-> list:
  #return [Appsupport, finaclesupport, Dbsupport, Devops, offtheshelf, AppDev]
  #-> Tuple[int, int, int, int, int, int]:
  #return (Appsupport, finaclesupport, Dbsupport, Devops, offtheshelf, AppDev)
    