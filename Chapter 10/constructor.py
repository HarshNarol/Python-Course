class Employee:
    language = "Py"   #This is an class attribute
    salary = 1200000

    def __init__(self, name, salary, language):
        self.name = name
        self.salary = salary
        self.language = language
        print("I am creating an object")

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

harsh = Employee("Harsh", 1300000, "Java")
# harsh.name = "Harsh"
print(harsh.name, harsh.salary, harsh.language)
# rohan = Employee()