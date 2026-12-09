from fastapi import FastAPI
from pydantic import BaseModel, Field

# create fastapi application 
app = FastAPI()

# pydantic model
class EmployeeCreate(BaseModel):
    name : str = Field(min_length=2, max_length=15)
    department : str
    salary : float = Field(gt=0)

# temporary in-memory storage
employee_data = []


# Home API
@app.get("/")
def home():
    return{
        'message':'Welcome to Employee management system',
        'developer':'Abhinav Sharma',
        'status' : 'Running successfuly'
    }

# About Api
@app.get("/about")
def about():
    return{
        'project':"Employee Management System",
        "technologies" : "Python & FastAPI"
    }

# Contect Api
@app.get("/contact")
def contact():
    return{
        "name":"Abhinav Sharma",
        "email":"abhi@gmail.com",
        "location":"India"
    }

# skills Api
@app.get('/skills')
def skill():
    return{
        "skills" : ["python", "FastAPI", "Database"]
    }

# get all employees
@app.get("/employees")
def get_employees():
    return{
        "employees": employee_data
    }

# create employee
@app.post("/employees", status_code=201)
def create_employee(employee:EmployeeCreate):
    new_employee = {
        "id" : len(employee_data) + 1,
        "name" : employee.name,
        "department" : employee.department,
        "salary" : employee.salary
    }

    employee_data.append(new_employee)

    return{
        "message" : "Employee created successfully",
        "employee" : employee
    }


