from ed import employee_details
def test_employee_details():
    expected_output = (
        "Employee Name: Alice\n"
        "Employee ID: E003\n"
        "Department: HR\n"
        "salary: 60000\n"
    )
    assert employee_details("Alice", "E003", "HR", 60000) == expected_output