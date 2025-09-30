from fastapi import FastAPI 
app=FastAPI()

@app.get("/")
def read_root():
    return  {"message": "Welcome to the Math API!"}

@app.get("/multiply/{number}")
def multiply(number:int):
    result=number*5
    return {"number":number,"result":result}



ap=FastAPI()

@ap.get("/")
def read_root():
    return  {"message": "Welcome to the Math API!"}

@ap.get("/square/{number}")
def square(number:int):
    result=number**2
    return {"number":number,"result":result}