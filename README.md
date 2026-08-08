<div align="center">🟣 OOP Wrapper

🚀 Employee Management System

A Python OOP Based Employee Management Application

<img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&style=for-the-badge"/>
<img src="https://img.shields.io/badge/OOP-Concepts-purple?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Project-OOP%20Wrapper-success?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge"/>
<img src="https://img.shields.io/badge/BCA-Final%20Year-orange?style=for-the-badge"/>

👩‍💻 Designed & Developed By

Chand Khimani

🎓 Bachelor of Computer Applications (BCA) – Final Year

📚 Currently Learning Data Analysis

👨‍🏫 Project Guide

Mr. Girish Gondaliya

---

"Learning OOP is not just about creating classes — it's about designing real-world systems through structured programming."

</div>----------------------------------------------------------------------------------------------------------------------------------------------

📖 Project Overview

OOP Wrapper is a console-based Employee Management System developed using Python Object-Oriented Programming (OOP) concepts.

The project demonstrates the practical implementation of important OOP concepts such as Classes, Objects, Inheritance, Multilevel Inheritance, Encapsulation, Method Overriding, Constructors, Destructors, Getters, Setters, "super()" and "issubclass()".

The application provides a simple menu-driven interface where users can create and display details of different types of people and employees.

The project was developed as part of BCA practical work to strengthen Python programming and Object-Oriented Programming skills.

---

🎯 Project Objectives

The main objective of OOP Wrapper is to understand and implement Python OOP concepts through a practical Employee Management System.

The project allows users to:

- 👤 Create Person objects
- 👨‍💼 Create Employee objects
- 👨‍💼 Create Manager objects
- 👨‍💻 Create Developer objects
- 🌳 Implement inheritance
- 🔐 Demonstrate encapsulation
- 🔄 Implement method overriding
- ⚙️ Use constructors and destructors
- 🔑 Implement getter and setter methods
- 🔗 Use "super()" for parent constructor calling
- 🔍 Verify inheritance using "issubclass()"
- 🖥️ Build a menu-driven console application

---

✨ Key Features

Feature| Description
👤 Person Management| Create and display Person details
👨‍💼 Employee Management| Store employee information
👨‍💼 Manager| Manage department-specific employee details
👨‍💻 Developer| Manage programming-language details
🌳 Inheritance| Reuse properties and methods from parent classes
🔐 Encapsulation| Protect Employee ID and Salary using private attributes
🔄 Method Overriding| Customize "display()" for child classes
⚙️ Constructor| Initialize object attributes
🗑️ Destructor| Demonstrate object destruction
🔑 Getter & Setter| Controlled access to private data
🔗 "super()"| Call parent class constructor
🔍 "issubclass()"| Verify class inheritance
🖥️ Menu Driven| Interactive console-based interface

---

🧠 OOP Concepts Implemented

Python OOP
│
├── 🏗️ Classes & Objects
│
├── 🌳 Inheritance
│      ├── Person → Employee
│      └── Employee → Manager / Developer
│
├── 🔗 Multilevel Inheritance
│
├── 🔐 Encapsulation
│      ├── __employee_id
│      └── __salary
│
├── 🔄 Method Overriding
│      └── display()
│
├── ⚙️ Constructor
│      └── __init__()
│
├── 🗑️ Destructor
│      └── __del__()
│
├── 🔑 Getter Methods
│
├── ✏️ Setter Methods
│
├── 🔗 super()
│
├── 🔍 issubclass()
│
└── 🖥️ Menu-Driven Programming

---

🔄 Project Workflow

                         START
                           │
                           ▼
                    Welcome Screen
                           │
                           ▼
                     Main Menu
                           │
          ┌────────────────┼────────────────┐
          ▼                ▼                ▼
      Create Person    Create Employee   Create Manager
          │                │                │
          │                ▼                │
          │          Employee Class         │
          │                │                │
          │                ▼                ▼
          │          Employee Data      Manager Data
          │
          └────────────────┬────────────────┘
                           │
                           ▼
                    Create Developer
                           │
                           ▼
                     Show Details
                           │
                           ▼
                  Inheritance Checking
                           │
                           ▼
                          Exit

---

🏗️ Class Structure

                         PERSON
                           │
                           ▼
                       EMPLOYEE
                       /       \
                      /         \
                     ▼           ▼
                 MANAGER     DEVELOPER

Class Relationship

Person
  │
  └── Employee
       │
       ├── Manager
       │
       └── Developer

Class Overview

Class| Inherits From| Main Purpose
"Person"| —| Stores basic person details
"Employee"| "Person"| Adds employee-specific information
"Manager"| "Employee"| Adds department information
"Developer"| "Employee"| Adds programming language information

---

📚 Project Parts

🔹 PART 1 — Person & Employee

The first part implements the basic Person and Employee classes.

👤 Person

Attributes:

- "name"
- "age"

Methods:

- "__init__()"
- "display()"
- "__del__()"

👨‍💼 Employee

"Employee" inherits from "Person".

Additional Attributes:

- "__employee_id"
- "__salary"

These private attributes demonstrate Encapsulation.

Methods:

set_employee_id()
get_employee_id()

set_salary()
get_salary()

display()

---

🔹 PART 2 — Manager & Developer

The second part extends the "Employee" class.

👨‍💼 Manager

Manager(Employee)

Additional Attribute:

- "department"

The "display()" method is overridden to display Manager-specific information.

👨‍💻 Developer

Developer(Employee)

Additional Attribute:

- "programming_language"

The "display()" method is overridden to display Developer-specific information.

---

🔹 PART 3 — Menu-Driven Program

The third part combines all classes into a complete Employee Management System.

📋 Main Menu

===================================
     Employee Management System
===================================

1. Create Person
2. Create Employee
3. Create Manager
4. Create Developer
5. Show Details
6. Exit

---

⚡ Application Features

Option| Function
1️⃣| Create Person
2️⃣| Create Employee
3️⃣| Create Manager
4️⃣| Create Developer
5️⃣| Show Details
6️⃣| Exit Application

---

🔐 Encapsulation

The "Employee" class uses private attributes:

self.__employee_id
self.__salary

These values are accessed using Getter and Setter methods.

Getter

employee.get_employee_id()
employee.get_salary()

Setter

employee.set_employee_id("EMP101")
employee.set_salary(50000)

This provides controlled access to employee data.

---

🔄 Method Overriding

The "display()" method is defined in parent classes and overridden in child classes.

Person
  └── display()

Employee
  └── display()

Manager
  └── display()

Developer
  └── display()

Each class displays information according to its own requirements.

---

🔍 Inheritance Checking

The project uses Python's built-in "issubclass()" function to verify inheritance relationships.

issubclass(Manager, Employee)
issubclass(Developer, Employee)

Expected Output

Subclass Checking
---------------------------
Manager is subclass of Employee : True
Developer is subclass of Employee : True

---

🖥️ Sample Output

👤 Person Details

----- Person Details -----

Name : Rahul
Age  : 22

👨‍💼 Employee Details

----- Employee Details -----

Name         : Rahul
Age          : 25
Employee ID  : EMP101
Salary       : 45000.0

👨‍💼 Manager Details

----- Manager Details -----

Name         : Priya
Age          : 32
Employee ID  : MGR101
Salary       : 75000.0
Department   : HR

👨‍💻 Developer Details

----- Developer Details -----

Name                  : Aarav
Age                   : 26
Employee ID           : DEV101
Salary                : 60000.0
Programming Language  : Python

---

📸 Project Demonstration

The following screenshots demonstrate the working of the OOP Wrapper – Employee Management System application.

---

🖼️ Screenshot Gallery

🖥️ 1. Main Menu

<p align="center">
  <img width="254" height="110" alt="start" src="https://github.com/user-attachments/assets/2e6e7474-b622-4700-bc46-dc293e158661" />

</p>Description:
Displays the main menu through which users can access different Employee Management operations.

---

👤 2. Person Output

<p align="center">
  <img width="212" height="71" alt="1" src="https://github.com/user-attachments/assets/fd5b95bf-39ff-4a3f-91e2-274f87295412" />

</p>Description:
Demonstrates the creation and display of a "Person" object.

---

👨‍💼 3. Employee Output

<p align="center">
  <img width="227" height="88" alt="2" src="https://github.com/user-attachments/assets/797cf566-05be-4ee6-8548-43b9d95687ee" />

</p>Description:
Demonstrates Employee details along with encapsulated Employee ID and Salary.

---

👨‍💼 4. Manager Output

<p align="center">
  <img width="221" height="100" alt="3" src="https://github.com/user-attachments/assets/62f00251-a85e-4408-b95a-77d8de46e4bc" />

</p>Description:
Demonstrates Manager-specific information and method overriding.

---

👨‍💻 5. Developer Output

<p align="center">
  <img width="314" height="103" alt="4" src="https://github.com/user-attachments/assets/90155add-6a57-409a-acd7-bb89cf3825d8" />

</p>Description:
Demonstrates Developer details including programming language.

---

🔍 6. Inheritance Checking

<p align="center">
  <img width="221" height="143" alt="5 1" src="https://github.com/user-attachments/assets/3be68e63-ed89-42cb-a876-5b04ff396729" />

</p>Description:
Demonstrates inheritance verification using "issubclass()".

---

7. Exit

<p align="center">
   <img width="263" height="53" alt="6" src="https://github.com/user-attachments/assets/d5ccd1e2-90d4-4e13-b5bd-1c060b60dace" />


---

📂 Repository Structure

📦 OOP-Wrapper
│
├── 📄 oop_wrapper.py
├── 📄 README.md
│
└── 📁 Screenshots
    │
    ├── 🖼️ main-menu.png
    ├── 🖼️ person-output.png
    ├── 🖼️ employee-output.png
    ├── 🖼️ manager-output.png
    ├── 🖼️ developer-output.png
    └── 🖼️ inheritance-output.png

---

🛠️ Technologies Used

Technology| Purpose
🐍 Python 3.x| Programming Language
🧱 OOP| Application Architecture
💻 Console| User Interface
📦 Classes| Data & Behavior Organization
🔗 Inheritance| Code Reusability
🔐 Encapsulation| Data Protection

---

⚙️ Installation

Step 1 — Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_LINK

Step 2 — Open the Project

Open the project folder in your preferred Python IDE.

Step 3 — Run the Program

python oop_wrapper.py

Step 4 — Select an Option

Follow the menu displayed in the console and select the required operation.

---

▶️ How to Use

1. Run "oop_wrapper.py".
2. View the Employee Management System menu.
3. Select an option from 1 to 6.
4. Enter the required details.
5. View the generated output.
6. Test different classes and OOP concepts.
7. Select Exit to close the application.

---

🧪 Testing

The application was tested by executing different operations and verifying the expected output.

Test Case| Result
Create Person| ✅ Passed
Create Employee| ✅ Passed
Create Manager| ✅ Passed
Create Developer| ✅ Passed
Display Details| ✅ Passed
Encapsulation| ✅ Passed
Getter Methods| ✅ Passed
Setter Methods| ✅ Passed
Method Overriding| ✅ Passed
Inheritance Checking| ✅ Passed
Menu Navigation| ✅ Passed
Exit Application| ✅ Passed

---

🌟 Project Highlights

- ✨ Clean OOP Structure
- 🌳 Inheritance-Based Architecture
- 🔐 Encapsulation
- 🔄 Method Overriding
- 🔑 Getter & Setter Methods
- ⚙️ Constructor & Destructor
- 🔗 "super()" Implementation
- 🔍 "issubclass()" Verification
- 🖥️ Menu-Driven Interface
- 📦 Modular Class Design
- 🎓 Beginner-Friendly Implementation
- 💼 Real-World Employee Management Example

---

📚 Learning Outcomes

Through this project, I strengthened my understanding of:

Classes
   ↓
Objects
   ↓
Constructors
   ↓
Inheritance
   ↓
Multilevel Inheritance
   ↓
Encapsulation
   ↓
Method Overriding
   ↓
Getters & Setters
   ↓
super()
   ↓
issubclass()
   ↓
Menu-Driven Application

This project helped me understand how different Object-Oriented Programming concepts can be combined to build a simple real-world application.

---

🎯 Project Highlights & Requirements

Requirement| Status
Classes & Objects| ✅
Constructor| ✅
Destructor| ✅
Inheritance| ✅
Multilevel Inheritance| ✅
Encapsulation| ✅
Method Overriding| ✅
Getter Methods| ✅
Setter Methods| ✅
"super()"| ✅
"issubclass()"| ✅
Menu-Driven Program| ✅
Employee Management| ✅
Documentation| ✅

---

🚀 Future Scope

The current application can be enhanced with more advanced features such as:

- 🔎 Employee Search
- ✏️ Employee Update
- 🗑️ Employee Delete
- 💾 File Handling
- 🗄️ Database Connectivity
- 🔐 Login Authentication
- 📊 Employee Reports
- 🖥️ Graphical User Interface
- 🌐 Web Application
- 📈 Employee Data Analytics

---

💡 Key Takeaways

This project improved my understanding of:

- 🐍 Python Programming
- 🧱 Object-Oriented Programming
- 🌳 Inheritance
- 🔐 Data Encapsulation
- 🔄 Method Overriding
- 🔑 Getters & Setters
- 🧠 Logical Thinking
- 📦 Code Organization
- 🖥️ Menu-Driven Applications
- 💼 Real-World Problem Solving

---

👩‍💻 Developer

Chand Khimani

🎓 Bachelor of Computer Applications (BCA) – Final Year

📚 Currently Learning: Data Analysis

💻 Project: OOP Wrapper – Employee Management System

---

👨‍🏫 Project Guide

Mr. Girish Gondaliya

I sincerely thank Mr. Girish Gondaliya for his continuous guidance, valuable suggestions, and motivation throughout the development of this project.

His support helped me understand Python OOP concepts and successfully complete this project.

---

🙏 Acknowledgement

I would like to express my heartfelt gratitude to my respected project guide Mr. Girish Gondaliya for his valuable guidance, encouragement, and support.

I also thank my college and faculty members for providing me with the opportunity to strengthen my programming knowledge through this practical project.

Finally, I thank everyone who supported and motivated me during the completion of this project.

---

📌 Project Information

Project Information| Details
🚀 Project Name| OOP Wrapper
💼 Application| Employee Management System
🐍 Language| Python 3.x
🧱 Programming Concept| Object-Oriented Programming
💻 Project Type| Console-Based Application
🎓 Academic Level| BCA Final Year
👩‍💻 Developer| Chand Khimani
👨‍🏫 Project Guide| Mr. Girish Gondaliya

---

⭐ Repository Support

If you found this project useful, please consider giving it a ⭐ Star on GitHub.

Your support motivates me to continue learning, building, and developing more Python projects.

---

<div align="center">🌟 Thank You 🌟

Thank you for visiting my GitHub Repository.

I hope this project helps you understand the practical implementation of Python OOP concepts.

Happy Coding! 🐍💜

---

🟣 OOP WRAPPER

🚀 Employee Management System

Designed & Developed by Chand Khimani

Guided by Mr. Girish Gondaliya

</div>
