from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

@app.get("/")
def read_root():
    return {"Message": "Hello World!"}


@app.get("/about")
def greet():
    return {"Message": "This is the about page!"}

@app.get("/about/{name}")
def greet_name(name: str, age: int):
    return {"Message": f"Hello, {name}! You are {age} years old."}


class Student(BaseModel):
    name: str
    age: int
    roll: int

@app.post("/create_student")
def create_student(student: Student):
    return {
        "name": student.name, 
        "age": student.age, 
        "roll": student.roll
        }