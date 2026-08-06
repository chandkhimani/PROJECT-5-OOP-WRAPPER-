# ==========================================
# Project : OOP Wrapper
# Person & Employee Class
# ==========================================

# -------------------------------
# Person Class
# -------------------------------
class Person:

    def __init__(self, name="", age=0):
        self.name = name
        self.age = age

    def display(self):
        print("\n----- Person Details -----")
        print("Name :", self.name)
        print("Age  :", self.age)

    def __del__(self):
        print("Person object deleted.")


# -------------------------------
# Employee Class
# -------------------------------
class Employee(Person):

    # Method Overloading using default arguments
    def __init__(self, name="", age=0, employee_id="", salary=0):

        super().__init__(name, age)

        # Private Attributes (Encapsulation)
        self.__employee_id = employee_id
        self.__salary = salary

    # Setter for Employee ID
    def set_employee_id(self, employee_id):
        self.__employee_id = employee_id

    # Getter for Employee ID
    def get_employee_id(self):
        return self.__employee_id

    # Setter for Salary
    def set_salary(self, salary):
        self.__salary = salary

    # Getter for Salary
    def get_salary(self):
        return self.__salary

    # Display Employee Details
    def display(self):
        print("\n----- Employee Details -----")
        print("Name         :", self.name)
        print("Age          :", self.age)
        print("Employee ID  :", self.__employee_id)
        print("Salary       :", self.__salary)

    # Destructor
    def __del__(self):
        print("Employee object deleted.")

# ==========================================
# Manager & Developer Class
# ==========================================

# -------------------------------
# Manager Class
# -------------------------------
class Manager(Employee):

    def __init__(self, name="", age=0, employee_id="", salary=0, department=""):

        # Calling Parent Class Constructor
        super().__init__(name, age, employee_id, salary)

        self.department = department

    # Method Overriding
    def display(self):
        print("\n----- Manager Details -----")
        print("Name         :", self.name)
        print("Age          :", self.age)
        print("Employee ID  :", self.get_employee_id())
        print("Salary       :", self.get_salary())
        print("Department   :", self.department)


# -------------------------------
# Developer Class
# -------------------------------
class Developer(Employee):

    def __init__(self, name="", age=0, employee_id="", salary=0, programming_language=""):

        # Calling Parent Class Constructor
        super().__init__(name, age, employee_id, salary)

        self.programming_language = programming_language

    # Method Overriding
    def display(self):
        print("\n----- Developer Details -----")
        print("Name                  :", self.name)
        print("Age                   :", self.age)
        print("Employee ID           :", self.get_employee_id())
        print("Salary                :", self.get_salary())
        print("Programming Language  :", self.programming_language)


# -------------------------------
# Checking Inheritance
# -------------------------------
print("\nSubclass Checking")
print("---------------------------")
print("Manager is subclass of Employee :", issubclass(Manager, Employee))
print("Developer is subclass of Employee :", issubclass(Developer, Employee))

# ==========================================

# Menu Driven Program
# ==========================================

person = None
employee = None
manager = None
developer = None

while True:

    print("\n===================================")
    print(" Employee Management System")
    print("===================================")
    print("1. Create Person")
    print("2. Create Employee")
    print("3. Create Manager")
    print("4. Create Developer")
    print("5. Show Details")
    print("6. Exit")

    choice = int(input("\nEnter your choice : "))

    if choice == 1:

        name = input("Enter Name : ")
        age = int(input("Enter Age : "))

        person = Person(name, age)

        print("\nPerson created successfully.")

    elif choice == 2:

        name = input("Enter Name : ")
        age = int(input("Enter Age : "))
        emp_id = input("Enter Employee ID : ")
        salary = float(input("Enter Salary : "))

        employee = Employee(name, age, emp_id, salary)

        print("\nEmployee created successfully.")

    elif choice == 3:

        name = input("Enter Name : ")
        age = int(input("Enter Age : "))
        emp_id = input("Enter Employee ID : ")
        salary = float(input("Enter Salary : "))
        department = input("Enter Department : ")

        manager = Manager(name, age, emp_id, salary, department)

        print("\nManager created successfully.")

    elif choice == 4:

        name = input("Enter Name : ")
        age = int(input("Enter Age : "))
        emp_id = input("Enter Employee ID : ")
        salary = float(input("Enter Salary : "))
        language = input("Enter Programming Language : ")

        developer = Developer(name, age, emp_id, salary, language)

        print("\nDeveloper created successfully.")

    elif choice == 5:

        print("\nShow Details")
        print("1. Person")
        print("2. Employee")
        print("3. Manager")
        print("4. Developer")

        option = int(input("Enter your choice : "))

        if option == 1:
            if person is not None:
                person.display()
            else:
                print("Person not created.")

        elif option == 2:
            if employee is not None:
                employee.display()
            else:
                print("Employee not created.")

        elif option == 3:
            if manager is not None:
                manager.display()
            else:
                print("Manager not created.")

        elif option == 4:
            if developer is not None:
                developer.display()
            else:
                print("Developer not created.")

        else:
            print("Invalid Choice!")

    elif choice == 6:

        print("\nExiting Employee Management System...")
        print("Thank You!")

        del person
        del employee
        del manager
        del developer

        break

    else:
        print("Invalid Choice! Please try again.")
