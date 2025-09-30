from fastapi import FastAPI
app = FastAPI()

#Define a root endpoint

@app.get("/")
def read_root():
    return {"message:hello world"}

#Define another endpoint with a parameter

@app.get("helo/{name}")
def say_hello(name:str):
    return {"message:"f"hello{name}!"}

