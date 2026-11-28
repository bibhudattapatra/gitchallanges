# def fast_api():
#     print("This is my first api")

# restapi()

from fastapi import restapi

app = FastAPI()
@app.get("/")

def home():
    return ("this is restapi")
name = "bibhu"


