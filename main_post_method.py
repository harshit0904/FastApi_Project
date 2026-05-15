from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name : str
    age : int
    roll : int

@app.post("/create_student")
def create_student(student : Student):
    return {
        "name" : student.name,
        "age" : student.age
    }    