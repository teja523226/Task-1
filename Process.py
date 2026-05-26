employee_name =input("Enter employee name: ")
year=input("Enter year of joining: ")
Dept=input("Enter department: ")
#logic to generate employee id
name=employee_name[0:3].upper()
year=year[2:4]
Dept=Dept[0:3].upper()
employee_id=name+year+Dept
print("Employee ID:",employee_id)

