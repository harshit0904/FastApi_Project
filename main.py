from fastapi import FastAPI
from typing import Optional

app = FastAPI()

@app.get("/")
def read_root():
    return {"Message": "Hello World"}

@app.get("/greet")
def greet():
    return {"Message" : "Hi Sam"}

## Path Paramaeter
@app.get("/greet/{name}")
def greet_name(name : str):
    return {"Message": f"Hello {name}"}

## Query Parameter
@app.get("/greet/{name}")
def greet_name(name : str, age : int):
    return {"Message" : f"Hello {name} and your age is {age}"}

## For OPtional Parameter
@app.get("/greet/{name}")
def greet_name(name : str, age : Optional[int] = None):
    return {"Message" : f"Hello {name} and your age is {age}"}