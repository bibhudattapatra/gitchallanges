# def fast_api():
#     print("This is my first api")

# fast_api()
from fastapi import FastAPI

app = FastAPI()
@app.get("/")

def home():
    return ("this is fastapi")
name = "bibhu"


