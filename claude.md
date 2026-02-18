To build this project in Python while meeting the specific logic and data requirements of the C867 task, we must adapt C++ concepts like **pointers**, **manual memory management**, and **arrays** to Python’s native behaviors.

### **Python vs. C++: Requirement Mapping**

| C++ Requirement | Python Equivalent | Logic Adjustment |
| --- | --- | --- |
| <br>**Pointers & Memory** 

 | Object References | Python handles memory automatically via garbage collection; "pointers" are simply object references. 

 |
| <br>**Arrays** 

 | Lists | Python `lists` are dynamic, unlike C++ arrays which often require a fixed size or manual management. 

 |
| <br>**Enumerated Types** 

 | `Enum` Class | Python uses the `enum` module to define set constants like `SECURITY` or `SOFTWARE`. 

 |
| <br>**Header/Source Files** 

 | Multiple `.py` Modules | Instead of `.h` and `.cpp`, we use single `.py` files for `student.py`, `roster.py`, etc. 

 |

---

### **Claude.md: Python Student Repository Instructions**

This document outlines the requirements for migrating the C867 Student Roster project into a Python-based repository.

#### **1. Project Structure**

Create the following files to mirror the original architecture:

* 
`degree.py`: Contains the `DegreeProgram` Enum.


* 
`student.py`: The `Student` class definition.


* 
`roster.py`: The `Roster` class and data manipulation logic.


* 
`main.py`: Entry point for the application.



#### **2. Data Handling & Parsing**

* 
**The Dataset:** Use the provided `studentData` string list, ensuring item `A5` contains your personal details.


* 
**Parsing:** Implement a method to split these comma-separated strings into individual attributes (ID, Name, Email, Age, Days, Degree).



#### **3. The Student Class**

Must include:

* 
**Attributes:** ID, first name, last name, email, age, a list of three "days in course" values, and degree program.


* 
**Accessors/Mutators:** While Python typically uses properties, for this task, implement explicit `get_` and `set_` methods to satisfy the "all external changes must use these functions" requirement.


* 
**Print Method:** A specific format for outputting data: `A1 [tab] First Name: John [tab] Last Name: Smith ...`.



#### **4. The Roster Class**

* 
**Storage:** Use a list called `class_roster_array`.


* **Functions to Implement:**
* 
`add()`: Creates a new `Student` object and adds it to the list.


* 
`remove(studentID)`: Finds and deletes a student; prints an error if the ID is missing.


* 
`print_all()`: Iterates through the list and calls each student's `print()` method.


* 
`print_average_days(studentID)`: Calculates the average of the three "days in course" values.


* 
`print_invalid_emails()`: Validates for a '@', a '.', and no spaces.


* 
`print_by_degree_program(degree)`: Filters and prints students matching the Enum value.





#### **5. Technical Execution Notes (Python vs. C++)**

* 
**Destructors:** C++ requires a destructor to release memory (Part F5). In Python, we will implement a `__del__` method or simply a cleanup function, noting that Python’s garbage collector handles the actual memory release.


* 
**Input Formatting:** Ensure that the final `main()` execution follows the exact order of operations requested in the pseudo-code provided in the instructions (print all, print invalid emails, print averages, remove A3, etc.).
