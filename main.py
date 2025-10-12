from fastapi import FastAPI, Depends
from utils.auth import verify_token
from routers import employees, tasks

app = FastAPI()  


app.include_router(employees.router)
app.include_router(tasks.router)



@app.get("/")
def home():
    return {"message": "Welcome to the Employee Task Tracker API"}



@app.get("/secure-info", dependencies=[Depends(verify_token)])
def secure_info():
    return {"message": "You have accessed a secure route!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
