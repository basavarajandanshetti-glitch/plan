def employee_details(name,empid,department,salary):
    result = (
        f"Employee Name: {name}\n"
        f"Employee ID: {empid}\n"
        f"Department: {department}\n"
        f"Salary: {salary}\n"
    )
    return result

if __name__ == "__main__" :
    name = "Alice"
    empid = "E003"
    department = "HR"
    salary = 60000
    print(employee_details(name, empid, department, salary)) 
