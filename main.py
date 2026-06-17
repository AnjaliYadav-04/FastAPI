from fastapi import FastAPI
import json

app=FastAPI()


#function to load data from Patients.json
def load_data():
    with open('patients.json','r') as f:
        data = json.load(f)

    return data    

#define route for app
@app.get("/")
def hello():
    return{'msg':'Patient management system APIs !'}

@app.get("/about")
def about():
    return {'message':'Fully fuctional API to manage you patient records.'}

@app.get("/view")
def view():
    data=load_data()

    return data

