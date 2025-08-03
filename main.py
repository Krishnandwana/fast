from fastapi import FastAPI

app = FastAPI()      # creating instance of fastapi

@app.get("/")               # /  means base i.e. localhost:8000
def index():
    return {'data':{'name':'Krish'}}

@app.get("/about")
def about():
    return {'data':'about page'}