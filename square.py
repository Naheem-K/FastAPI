from fastapi import FastAPI
ap=FastAPI()

@ap.get("/")
def read_root():
    return  {"message": "Welcome to the Math API!"}

@ap.get("/square/{number}")
def square(number:int):
    result=number**2
    return {"number":number,"result":result}