
from fastapi import FastAPI

# Create FastAPI application
app = FastAPI()

# First API endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Employee Management API",
        "developer": "Abhinav",
        "status": "Running successfully"
    }

# About API
@app.get("/about")
def about():
    return {
        "project": "Employee Management System",
        "technology": "Python and FastAPI"
    }
