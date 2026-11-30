class Employee:
    language = "Py"   #This is an class attribute
    salary = 1200000

harsh = Employee()
harsh.name = "Harsh Narol"   #This is an instance attribute
print(harsh.name, harsh.salary, harsh.language)

vansh = Employee()
vansh.name = "Vansh Thakur"
print(vansh.name, vansh.salary, vansh.language)

# Here name is object attrtibute and salary and language are class
# attributes as they directly belong to the class.