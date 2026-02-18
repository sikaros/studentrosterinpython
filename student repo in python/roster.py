# roster.py
# =========
# This file defines the Roster class -- the container that manages ALL students.
#
# WHY THIS FILE EXISTS:
# Think of Student as a single index card with one person's info on it.
# Roster is the filing cabinet that holds all the cards. It knows how to:
#   - Add a new card (add)
#   - Pull a card out and throw it away (remove)
#   - Flip through every card and read it aloud (print_all)
#   - Look up one card and calculate an average (print_average_days)
#   - Check every card for bad email addresses (print_invalid_emails)
#   - Pull out only cards that match a specific degree (print_by_degree_program)
#
# C++ EQUIVALENT STRUCTURE:
#   // roster.h
#   class Roster {
#   private:
#       Student** classRosterArray;  // array of POINTERS to Student objects
#       int lastIndex;
#       int capacity;
#   public:
#       Roster();
#       ~Roster();                              // destructor -- must delete each Student*
#       void add(string id, string fn, ...);
#       void remove(string studentID);
#       void printAll();
#       void printAverageDaysInCourse(string studentID);
#       void printInvalidEmails();
#       void printByDegreeProgram(DegreeProgram dp);
#   };
#
#   KEY C++ DETAIL -- POINTERS:
#       In C++, classRosterArray is a Student** (pointer to pointer).
#       That means each slot holds a POINTER to a Student object on the heap.
#       You must manually `new` each Student and `delete` it when done.
#       In Python, our list just holds object references -- Python handles
#       all the memory behind the scenes.


from student import Student
from degree import DegreeProgram
# Import both classes we've built so far.
#
# C++ EQUIVALENT:
#   #include "student.h"
#   #include "degree.h"


class Roster:
    """
    The Roster class stores and manages a collection of Student objects.

    STORAGE:
        class_roster_array : list[Student]
            A Python list that holds Student objects. This is the equivalent
            of C++'s `Student** classRosterArray` -- an array of pointers.

    C++ vs PYTHON -- ARRAY vs LIST:
        C++ arrays have a FIXED size. You declare `Student* arr[5]` and
        that's it -- 5 slots, no more, no less. You track how many are
        filled with a separate `lastIndex` variable.

        Python lists are DYNAMIC. They grow and shrink as needed.
        No need to track capacity or last index -- the list does it for us.
        This is one of the biggest quality-of-life differences between
        the two languages.
    """

    # =========================================================================
    # CONSTRUCTOR
    # =========================================================================
    def __init__(self):
        """
        Initializes an empty roster.

        C++ EQUIVALENT:
            Roster::Roster() {
                lastIndex = -1;
                capacity = 5;
                classRosterArray = new Student*[capacity];  // allocate array on the heap
            }

        PYTHON DIFFERENCE:
            We just create an empty list. No need to specify a size,
            no need to use `new`, no need to track lastIndex.
        """
        self.class_roster_array = []

    # =========================================================================
    # ADD
    # =========================================================================
    def add(self, student_id, first_name, last_name, email, age,
            days_in_course_1, days_in_course_2, days_in_course_3,
            degree_program):
        """
        Creates a new Student object from the given parameters and adds it
        to class_roster_array.

        WHY SEPARATE day PARAMETERS?
            The C867 rubric specifies three separate int parameters for the
            days (not a list). This mirrors the C++ version where you'd pass
            three ints and pack them into an array inside the function.

        HOW IT WORKS:
            1. Bundle the three day values into a list.
            2. Create a new Student object with all the data.
            3. Append it to our list.

        C++ EQUIVALENT:
            void Roster::add(string id, string fn, string ln, string email,
                             int age, int d1, int d2, int d3, DegreeProgram dp) {
                lastIndex++;
                classRosterArray[lastIndex] = new Student(id, fn, ln, email,
                                                          age, {d1, d2, d3}, dp);
            }

            Notice C++ uses `new Student(...)` which allocates memory on the
            HEAP and returns a POINTER. You are responsible for deleting it
            later. Python's Student(...) also creates an object on the heap,
            but the garbage collector cleans it up automatically.
        """
        days = [days_in_course_1, days_in_course_2, days_in_course_3]
        student = Student(student_id, first_name, last_name, email,
                          age, days, degree_program)
        self.class_roster_array.append(student)

    # =========================================================================
    # REMOVE
    # =========================================================================
    def remove(self, student_id):
        """
        Finds a student by ID and removes them from the roster.
        If the ID doesn't exist, prints an error message.

        HOW IT WORKS:
            We loop through class_roster_array. If we find a matching ID,
            we remove that Student object and return immediately.
            If we reach the end without finding it, we print an error.

        C++ EQUIVALENT:
            void Roster::remove(string studentID) {
                bool found = false;
                for (int i = 0; i <= lastIndex; i++) {
                    if (classRosterArray[i]->getStudentID() == studentID) {
                        // Swap with last element and decrement lastIndex
                        delete classRosterArray[i];           // free memory!
                        classRosterArray[i] = classRosterArray[lastIndex];
                        classRosterArray[lastIndex] = nullptr;
                        lastIndex--;
                        found = true;
                        break;
                    }
                }
                if (!found) cout << "Student ID not found." << endl;
            }

        C++ vs PYTHON KEY DIFFERENCE:
            In C++, you must `delete` the Student object to free memory,
            then shift or swap elements and update lastIndex.
            In Python, list.remove() handles everything, and the garbage
            collector frees the memory once nothing references the object.

        WHY `return` AFTER REMOVING?
            Once we find and remove the student, there's no reason to keep
            looping. `return` exits the function immediately. This is the
            same as `break` + a boolean flag in C++, but cleaner.
        """
        for student in self.class_roster_array:
            if student.get_student_id() == student_id:
                self.class_roster_array.remove(student)
                print(f"Student {student_id} removed.")
                return
        print(f"Error: Student ID {student_id} not found.")

    # =========================================================================
    # PRINT ALL
    # =========================================================================
    def print_all(self):
        """
        Loops through every student in the roster and calls their
        print_student() method.

        HOW IT WORKS:
            Python's `for...in` loop automatically iterates through each
            element in the list. No index variable needed.

        C++ EQUIVALENT:
            void Roster::printAll() {
                for (int i = 0; i <= lastIndex; i++) {
                    classRosterArray[i]->print();
                }
            }

        C++ vs PYTHON -- LOOP STYLES:
            C++ (traditional):  for (int i = 0; i <= lastIndex; i++)
                                    -- you manage the index yourself
            Python (for-each):  for student in self.class_roster_array:
                                    -- Python hands you each object directly

            Python's style is called a "for-each" loop. C++ has a similar
            version (range-based for): `for (auto& s : classRosterArray)`
            but the C867 project typically uses the index-based version.
        """
        for student in self.class_roster_array:
            student.print_student()

    # =========================================================================
    # PRINT AVERAGE DAYS IN COURSE
    # =========================================================================
    def print_average_days(self, student_id):
        """
        Finds a student by ID and prints the average number of days
        across their three courses.

        HOW IT WORKS:
            1. Find the student with the matching ID.
            2. Get their days_in_course list (e.g., [30, 35, 40]).
            3. Calculate the average: sum of all values / number of values.
            4. Print the result.

        PYTHON TOOLS USED:
            sum(days)  -- built-in function that adds up all items in a list.
                          C++ doesn't have this built in; you'd write a loop.
            len(days)  -- built-in function that returns the list length.
                          C++ arrays don't know their own length; you track it
                          manually or use sizeof(arr)/sizeof(arr[0]).

        C++ EQUIVALENT:
            void Roster::printAverageDaysInCourse(string studentID) {
                for (int i = 0; i <= lastIndex; i++) {
                    if (classRosterArray[i]->getStudentID() == studentID) {
                        int* days = classRosterArray[i]->getDaysInCourse();
                        int avg = (days[0] + days[1] + days[2]) / 3;
                        cout << "Student " << studentID
                             << " average days in course: " << avg << endl;
                    }
                }
            }
        """
        for student in self.class_roster_array:
            if student.get_student_id() == student_id:
                days = student.get_days_in_course()
                average = sum(days) / len(days)
                print(f"Student {student_id} average days in course: {average:.0f}")
                return
        print(f"Error: Student ID {student_id} not found.")

    # =========================================================================
    # PRINT INVALID EMAILS
    # =========================================================================
    def print_invalid_emails(self):
        """
        Checks every student's email and prints any that are INVALID.

        VALIDATION RULES (from the C867 rubric):
            A valid email must have ALL THREE of these:
                1. Contains an '@' symbol
                2. Contains a '.' (period)
                3. Contains NO spaces

            If ANY rule is violated, the email is invalid and gets printed.

        HOW IT WORKS:
            For each student, we get their email string and check the three
            conditions using Python's `in` operator and `not in` operator.

        PYTHON TOOLS USED:
            "x" in string     -- returns True if "x" appears anywhere in string.
            "x" not in string -- returns True if "x" does NOT appear in string.

            This is much more readable than C++'s equivalent:
                string::find("x") != string::npos

        C++ EQUIVALENT:
            void Roster::printInvalidEmails() {
                for (int i = 0; i <= lastIndex; i++) {
                    string email = classRosterArray[i]->getEmail();
                    if (email.find('@') == string::npos ||
                        email.find('.') == string::npos ||
                        email.find(' ') != string::npos) {
                        cout << email << " - is invalid." << endl;
                    }
                }
            }

            string::npos is a special constant meaning "not found."
            The find() method returns npos if the character isn't in the string.
            Python's `in` operator is doing the same check but is far easier to read.
        """
        for student in self.class_roster_array:
            email = student.get_email()
            if "@" not in email or "." not in email or " " in email:
                print(f"{email} - is invalid.")

    # =========================================================================
    # PRINT BY DEGREE PROGRAM
    # =========================================================================
    def print_by_degree_program(self, degree_program):
        """
        Prints only the students enrolled in a specific degree program.

        HOW IT WORKS:
            Loop through every student. If their degree_program matches the
            one we're looking for, call their print method. Skip everyone else.

        WHY ENUM COMPARISON WORKS:
            Because we used DegreeProgram (an Enum), we can compare with ==
            and it's type-safe. DegreeProgram.SECURITY == DegreeProgram.SECURITY
            is True. You can't accidentally compare it against a random string.

        C++ EQUIVALENT:
            void Roster::printByDegreeProgram(DegreeProgram dp) {
                for (int i = 0; i <= lastIndex; i++) {
                    if (classRosterArray[i]->getDegreeProgram() == dp) {
                        classRosterArray[i]->print();
                    }
                }
            }

            In C++, the enum comparison works the same way -- it's comparing
            integer values behind the scenes (SECURITY==0, NETWORK==1, etc.).
            In Python, it's comparing the Enum objects directly.
        """
        for student in self.class_roster_array:
            if student.get_degree_program() == degree_program:
                student.print_student()

    # =========================================================================
    # DESTRUCTOR
    # =========================================================================
    def __del__(self):
        """
        Destructor -- cleans up when the Roster object is destroyed.

        C++ EQUIVALENT:
            Roster::~Roster() {
                for (int i = 0; i <= lastIndex; i++) {
                    delete classRosterArray[i];   // free each Student
                    classRosterArray[i] = nullptr; // avoid dangling pointers
                }
            }

        WHY THIS IS CRITICAL IN C++:
            The Roster owns an array of Student POINTERS. Each pointer was
            created with `new`. If you don't `delete` each one in the
            destructor, that memory is LEAKED -- it stays allocated but
            is no longer accessible. In a long-running program, memory leaks
            add up and can eventually crash the system.

        WHY IT'S A NO-OP IN PYTHON:
            Python's garbage collector tracks every object's reference count.
            When the Roster is destroyed, the list is destroyed, and if no
            other variable references the Student objects, they get cleaned
            up automatically. No manual intervention needed.
        """
        pass
