class Employee:
    language = "Py"   #This is an class attribute
    salary = 1200000

harsh = Employee()
harsh.language = "Java"   #This is an instance attribute
print(harsh.salary, harsh.language)

