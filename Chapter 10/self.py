class Employee:
    language = "Py"   #This is an class attribute
    salary = 1200000

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")


harsh = Employee()
harsh.language = "javascript"
harsh.getInfo()
# Employee.getInfo(harsh)

