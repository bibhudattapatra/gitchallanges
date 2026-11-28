# def fast_api():
#     print("This is my first api")

# restapi()
from fastapi import panda

app = FastAPI()
@app.get("/")

def home():
    return ("this is restapi")
name = "bibhu"


