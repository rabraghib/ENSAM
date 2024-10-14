from gestion.person import Student, Employee

employee = Employee(2, "Khadija", "Rabat", 5000.0, "Software Developer")
student1 = Student(1, "Ahmed", "Casablanca", "Engineering", "API-1")
student2 = Student(2, "Sara", "Rabat", "Computer Science", "API-2")

print(employee.toString())
print("------------------------------------------------")
print(student1.toString())
print(student2.toString())