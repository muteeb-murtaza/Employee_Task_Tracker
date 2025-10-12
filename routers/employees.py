from fastapi import APIRouter, HTTPException, Depends
from schemas.employee_schema import Employee, EmployeeCreate, EmployeeUpdate
from utils.auth import verify_token

router = APIRouter(
    prefix="/employees",
    tags=["Employees"],
    dependencies=[Depends(verify_token)]
)

employees = []
id_counter = 1

@router.post("/", response_model=Employee, summary="Add a new employee")
def add_employee(emp: EmployeeCreate):
    global id_counter
    new_emp = emp.dict()
    new_emp["id"] = id_counter
    employees.append(new_emp)
    id_counter += 1
    return new_emp

@router.get("/", response_model=list[Employee], summary="Get all employees")
def get_employees():
    return employees

@router.get("/{emp_id}", response_model=Employee, summary="Get employee by ID")
def get_employee(emp_id: int):
    for e in employees:
        if e["id"] == emp_id:
            return e
    raise HTTPException(status_code=404, detail="Employee not found")

@router.put("/{emp_id}", response_model=Employee, summary="Update employee details")
def update_employee(emp_id: int, emp: EmployeeUpdate):
    for e in employees:
        if e["id"] == emp_id:
            e.update(emp.dict(exclude_unset=True))
            return e
    raise HTTPException(status_code=404, detail="Employee not found")

@router.delete("/{emp_id}", summary="Delete an employee")
def delete_employee(emp_id: int):
    for e in employees:
        if e["id"] == emp_id:
            employees.remove(e)
            return {"message": "Employee deleted successfully"}
    raise HTTPException(status_code=404, detail="Employee not found")
