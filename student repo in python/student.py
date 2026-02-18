# student.py
# ==========
# This file defines the Student class -- the data model for a single student.
#
# WHY THIS FILE EXISTS:
# In the C867 C++ version, you would create TWO files for the Student:
#   - student.h   (the header file -- declares the class, its attributes, and method signatures)
#   - student.cpp (the implementation file -- contains the actual code for each method)
#
# In Python, we only need ONE file. The class declaration and implementation
# live together in student.py. Other files will import it with:
#   from student import Student
#
# C++ EQUIVALENT STRUCTURE:
#   // student.h
#   class Student {
#   private:
#       string studentID;
#       string firstName;
#       string lastName;
#       ...
#   public:
#       Student();                          // default constructor
#       Student(string id, string fn, ...); // parameterized constructor
#       ~Student();                         // destructor
#       string getStudentID();              // accessor (getter)
#       void setStudentID(string id);       // mutator (setter)
#       void print();
#   };
#
#   // student.cpp
#   #include "student.h"
#   Student::Student() { ... }             // constructor body
#   string Student::getStudentID() { ... } // getter body
#   ...


from degree import DegreeProgram
# We import our DegreeProgram enum so we can type-check the degree_program attribute.
#
# C++ EQUIVALENT:
#   #include "degree.h"


class Student:
    """
    The Student class holds all data for a single student and provides
    getter/setter methods to access and modify that data.

    ATTRIBUTES (9 total):
        student_id     : str               - Unique identifier (e.g., "A1")
        first_name     : str               - Student's first name
        last_name      : str               - Student's last name
        email          : str               - Email address
        age            : int               - Student's age
        days_in_course : list[int]          - Three integers representing days
                                              to complete each course
        degree_program : DegreeProgram      - One of SECURITY, NETWORK, SOFTWARE

    C++ NOTE ON PRIVATE vs PUBLIC:
        In C++, attributes go under `private:` so nothing outside the class
        can touch them directly. You MUST use getters/setters.
        In Python, there is no true "private" -- but we prefix attributes
        with an underscore (e.g., self._student_id) as a convention that says
        "please use the getter/setter, don't access this directly."
    """

    # =========================================================================
    # CONSTRUCTOR
    # =========================================================================
    def __init__(
        self,
        student_id="",
        first_name="",
        last_name="",
        email="",
        age=0,
        days_in_course=None,
        degree_program=DegreeProgram.SECURITY
    ):
        """
        The constructor -- called automatically when you create a new Student object.

        HOW IT WORKS:
            student = Student("A1", "John", "Smith", "john@email.com", 20, [30, 35, 40], DegreeProgram.SECURITY)
            This one line triggers __init__, which stores all the values.

        C++ EQUIVALENT:
            // Parameterized constructor in student.cpp
            Student::Student(string id, string fn, string ln, string email,
                             int age, int days[], DegreeProgram dp) {
                studentID = id;
                firstName = fn;
                ...
            }

        WHY DEFAULT VALUES?
            Each parameter has a default (e.g., student_id="", age=0) so you
            CAN create a blank student with just Student() if needed.
            In C++, you'd write a SEPARATE default constructor for this.
            Python lets us combine both constructors into one using defaults.

        WHY `days_in_course=None` INSTEAD OF `days_in_course=[]`?
            This is a classic Python gotcha. If we wrote `days_in_course=[]`,
            ALL Student objects created without specifying days would SHARE
            the same list in memory. Changing one student's days would change
            them all! Using None and then creating a new list inside the
            function avoids this. C++ doesn't have this problem because
            arrays are always separate copies.
        """
        self._student_id = student_id
        self._first_name = first_name
        self._last_name = last_name
        self._email = email
        self._age = age
        self._days_in_course = days_in_course if days_in_course is not None else [0, 0, 0]
        self._degree_program = degree_program
        # Each `self._xxx` line stores the value as an instance attribute.
        #
        # `self` is Python's version of C++'s `this` pointer.
        #   C++: this->studentID = id;
        #   Python: self._student_id = student_id
        #
        # The underscore prefix (_) is a Python convention meaning
        # "this is meant to be private -- use the getter/setter instead."

    # =========================================================================
    # ACCESSORS (GETTERS)
    # =========================================================================
    # Getters return the current value of a private attribute.
    #
    # C++ EQUIVALENT:
    #   string Student::getStudentID() { return studentID; }
    #
    # WHY EXPLICIT get_ METHODS?
    #   Normally in Python, you'd use @property decorators (like you did in
    #   name joiner.py). But the C867 rubric specifically requires explicit
    #   getter/setter functions to mirror the C++ pattern. So we write
    #   get_student_id() instead of using @property.

    def get_student_id(self):
        """Returns the student's ID string (e.g., 'A1')."""
        return self._student_id

    def get_first_name(self):
        """Returns the student's first name."""
        return self._first_name

    def get_last_name(self):
        """Returns the student's last name."""
        return self._last_name

    def get_email(self):
        """Returns the student's email address."""
        return self._email

    def get_age(self):
        """Returns the student's age as an integer."""
        return self._age

    def get_days_in_course(self):
        """
        Returns a COPY of the days_in_course list.

        WHY A COPY?
            If we returned self._days_in_course directly, the caller would
            get a reference to our internal list. They could modify it without
            going through the setter -- breaking encapsulation.

            Returning a copy (via list()) means the caller gets their own
            separate list. Changes to it won't affect the Student object.

        C++ EQUIVALENT:
            In C++, you'd return a pointer to the array or copy values into
            a new array. The concern is the same -- don't let outside code
            modify your private data without going through the setter.

            int* Student::getDaysInCourse() {
                return daysInCourse;  // returns pointer (risky -- no copy)
            }
        """
        return list(self._days_in_course)

    def get_degree_program(self):
        """Returns the DegreeProgram enum value (e.g., DegreeProgram.SECURITY)."""
        return self._degree_program

    # =========================================================================
    # MUTATORS (SETTERS)
    # =========================================================================
    # Setters allow controlled modification of private attributes.
    #
    # C++ EQUIVALENT:
    #   void Student::setStudentID(string id) { studentID = id; }
    #
    # WHY SETTERS MATTER:
    #   Even though Python lets you do student._age = -5 directly, using a
    #   setter gives you a single place to add validation later. For example,
    #   you could check that age > 0 before accepting it.
    #   In C++, private attributes ENFORCE this -- you literally can't access
    #   them without a setter. Python relies on developer discipline instead.

    def set_student_id(self, student_id):
        """Sets the student's ID."""
        self._student_id = student_id

    def set_first_name(self, first_name):
        """Sets the student's first name."""
        self._first_name = first_name

    def set_last_name(self, last_name):
        """Sets the student's last name."""
        self._last_name = last_name

    def set_email(self, email):
        """Sets the student's email address."""
        self._email = email

    def set_age(self, age):
        """Sets the student's age."""
        self._age = age

    def set_days_in_course(self, days_in_course):
        """
        Sets the days_in_course list.

        Stores a COPY of the input list so the caller can't modify our
        internal data after the fact.

        C++ NOTE:
            In C++, you'd typically copy array values one by one:
            void Student::setDaysInCourse(int days[]) {
                for (int i = 0; i < 3; i++)
                    daysInCourse[i] = days[i];
            }
        """
        self._days_in_course = list(days_in_course)

    def set_degree_program(self, degree_program):
        """Sets the degree program (must be a DegreeProgram enum value)."""
        self._degree_program = degree_program

    # =========================================================================
    # PRINT METHOD
    # =========================================================================
    def print_student(self):
        """
        Prints all student data in the tab-separated format required by C867.

        OUTPUT FORMAT:
            A1 [tab] First Name: John [tab] Last Name: Smith [tab] john@email.com
            [tab] Age: 20 [tab] daysInCourse: {30, 35, 40} [tab] Degree Program: SECURITY

        HOW IT WORKS:
            The `\\t` character inserts a tab -- a wide space that aligns columns.
            We use an f-string (formatted string literal) to embed variable
            values directly inside the string with {curly braces}.

        C++ EQUIVALENT:
            void Student::print() {
                cout << studentID << "\\t"
                     << "First Name: " << firstName << "\\t"
                     << ...
                     << endl;
            }

        PYTHON f-STRING vs C++ cout:
            Python:  f"Age: {self._age}"
            C++:     "Age: " << age
            Both insert a variable's value into a string. Python's f-strings
            are generally considered more readable.
        """
        days = self._days_in_course
        print(
            f"{self._student_id}\t"
            f"First Name: {self._first_name}\t"
            f"Last Name: {self._last_name}\t"
            f"{self._email}\t"
            f"Age: {self._age}\t"
            f"daysInCourse: {{{days[0]}, {days[1]}, {days[2]}}}\t"
            f"Degree Program: {self._degree_program.value}"
        )
        # NOTE: The triple braces {{{ and }}} look odd. Here's why:
        #   - In f-strings, { and } are special (they wrap variables).
        #   - To print a LITERAL curly brace, you double it: {{ prints {
        #   - So {{{days[0]}}} means: literal { + value of days[0] + literal }
        #   - Result: {30, 35, 40}

    # =========================================================================
    # DESTRUCTOR
    # =========================================================================
    def __del__(self):
        """
        The destructor -- called when a Student object is about to be destroyed.

        C++ EQUIVALENT:
            Student::~Student() {
                // free dynamically allocated memory here
                // e.g., delete[] daysInCourse;
            }

        WHY THIS EXISTS IN C++:
            In C++, if you used `new` to allocate memory (like for the days
            array), you MUST use `delete` in the destructor or you get a
            MEMORY LEAK -- the memory stays reserved but is no longer usable.
            This is manual memory management.

        WHY IT'S MOSTLY SYMBOLIC IN PYTHON:
            Python has a garbage collector that automatically frees memory
            when an object has no more references. You almost never need to
            write __del__ in real Python code. We include it here to satisfy
            the C867 rubric requirement (Part F5) and to show you WHERE the
            equivalent C++ logic would go.

        IMPORTANT C++ vs PYTHON DIFFERENCE:
            C++:    Destructor runs at a predictable, exact moment (when
                    `delete` is called or the object goes out of scope).
            Python: __del__ runs "sometime" after the last reference is gone.
                    You can't control exactly when. This is why Python devs
                    rarely rely on __del__ for important cleanup.
        """
        pass  # No manual cleanup needed in Python -- garbage collector handles it.
