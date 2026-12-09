
from fastapi import FastAPI
from pydantic import BaseModel, Field

# Create FastAPI application
app = FastAPI()

# create empty list for post(create new employee)
employee_data = []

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

@app.get("/contact")
def contact():
    return{
        "name": "Abhinav",
        "email": "abhinav@gmail.com",
        "city": "Rohtak"
    }

@app.get("/skills")
def skills():
    return{
        "skills": ["python", "fastapi", "database"]
    }

@app.get("/employees")
def employees():
    return{
        "employees":[
            {
                "id": 1,
                "name": "Abhinav",
                "department": "IT",
                "salary": 55000
            },
            {
                "id": 2,
                "name": "Rahul",
                "department": "HR",
                "salary": 40000
            },
            {
                "id": 3,
                "name": "Amit",
                "department": "Finance",
                "salary": 45000
            }
        ]
    }


class EmployeeCreate(BaseModel):
    name: str = Field(min_length=2, max_length=15)
    department: str
    salary: float = Field(gt=0)

@app.post("/employee", status_code=201)
def create_employee(employee: EmployeeCreate):
    new_employee = {
        "id":len(employee_data) + 1,
        "name":employee.name,
        "department":employee.department,
        "salary":employee.salary
    }

    employee_data.append(employee)

    return{
        "message" : "Employee created successfully",
        'employee' : new_employee
    }

