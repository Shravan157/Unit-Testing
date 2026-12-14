from fastapi import FastAPI,Depends
from pydantic import BaseModel
from uuid import UUID
from app.database import get_db,Base,engine
from sqlalchemy.orm import Session
from app.models import UserORM

app = FastAPI()

Base.metadata.create_all(bind=engine)


class User(BaseModel):
    name : str 
    age : int
    

@app.get("/")
def base():
    return {"message":"welcome to the application"}


@app.post("/user")
def create_user(user:User):
    return {
        "name" : user.name,
        "age" : user.age
    }
    
@app.post('/api/user')
def create_user_data(name:str,age:int,db:Session=Depends(get_db)):
    user = UserORM(name=name,age=age)
    db.add(user)
    db.commit()
    db.refresh(user)
    return {
        "id" : user.id,
        "name" : user.name,
        "age" : user.age
    }
    
@app.put("/update-user/{user_id}")
def update_user(user_id:UUID):
    return {
        "id" : user_id,
        "message" : "user data updated"
    }
    
@app.delete("/delete-user/{user_id}")
def delete_user(user_id:UUID):
    return {
        "id" : user_id,
        "message" : "user data deleted"
    }