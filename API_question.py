from fastapi import FastAPI
# ⿡ Root Endpoint ("/")


app = FastAPI()
@app.get("/")
def read_root():
    return ("message:Hi,")

@app.get("/helo/{name}")
def say_hello(name:str):
    return ("message:"f"hello{name}")





# ⿢ Multiplication Endpoint ("/multiply/{number}")

app = FastAPI()
@app.get("/")
def read_root():
    return ("welcome to the math API")

@app.get("/multiply/{number}")
def number(number:int):
    result = number*5
    return ("multiply",number,"result",result)