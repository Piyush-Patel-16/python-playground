employee = {"name":"Jane Smith",
            "position":"Software Engineer",
            "Department":"IT"}
print(employee)

employee["email"] = "jaanesmith@gmail.com"
employee["employee_id"] = "js_0125"
print(employee)

print(f"{employee['name']} and {employee['Department']}")

print(employee.get('email',"does not exist"))

print(employee.pop("position"))
print(employee)

print(employee.keys())
print(employee.values())
print(employee.items())

last_inserted = employee.popitem()
print(last_inserted)

print(employee.get("salary","does not exists"))

new_data = {"location":"San Franciso"}
employee.update(new_data)

print(employee)