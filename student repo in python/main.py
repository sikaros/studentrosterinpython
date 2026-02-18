# main.py
# =======
# This is the ENTRY POINT of the program -- the file you run to start everything.
#
# WHY THIS FILE EXISTS:
# In C++, your program always starts at the main() function inside main.cpp.
# In Python, the program starts at whatever .py file you run directly.
# We use the `if __name__ == "__main__"` guard (explained below) to make
# sure our main() only runs when this file is executed directly, not when
# it's imported by another file.
#
# C++ EQUIVALENT:
#   // main.cpp
#   #include "roster.h"
#   int main() {
#       // ... all the logic below ...
#       return 0;
#   }
#
# WHAT THIS FILE DOES (in order):
#   1. Prints your course and personal info.
#   2. Defines the hardcoded studentData strings.
#   3. Parses each string and adds students to the Roster.
#   4. Executes each required operation from the C867 rubric.


from roster import Roster
from degree import DegreeProgram
# Import Roster (which internally imports Student) and DegreeProgram.
#
# C++ EQUIVALENT:
#   #include "roster.h"  // roster.h already #includes student.h and degree.h
#
# PYTHON IMPORT CHAIN:
#   main.py imports Roster --> roster.py imports Student --> student.py imports DegreeProgram
#   So everything is connected. But we also import DegreeProgram directly here
#   because we use it in step 7 (print_by_degree_program).


# =============================================================================
# STEP 1: STUDENT DATA TABLE
# =============================================================================
# The C867 rubric provides this data as hardcoded comma-separated strings.
# Each string contains: ID, firstName, lastName, email, age, d1, d2, d3, degreeProgram
#
# IMPORTANT: Student A5 must contain YOUR personal information.
#            Replace the placeholder below with your real name, WGU email, etc.
#
# C++ EQUIVALENT:
#   const string studentData[] = {
#       "A1,John,Smith,John1989@gmail.com,20,30,35,40,SECURITY",
#       "A2,Suzan,Erickson,Erickson_1990@gmailcom,19,50,30,40,NETWORK",
#       ...
#   };
#
# PYTHON DIFFERENCE:
#   In C++, this is a fixed-size array of strings. In Python, it's a list
#   of strings. Functionally identical for our purposes.

student_data = [
    "A1,John,Smith,John1989@gmail.com,20,30,35,40,SECURITY",
    "A2,Suzan,Erickson,Erickson_1990@gmailcom,19,50,30,40,NETWORK",
    "A3,Jack,Napoli,The_lawyer99yahoo.com,19,20,40,33,SOFTWARE",
    "A4,Erin,Black,Erin.black@comcast.net,22,50,58,40,SECURITY",
    # -----------------------------------------------------------------------
    # TODO: Replace the line below with YOUR information for student A5.
    #       Format: "A5,YourFirstName,YourLastName,YourEmail,YourAge,d1,d2,d3,SOFTWARE"
    # -----------------------------------------------------------------------
    "A5,MANUAL,TESTER,sikaros@wgu.edu,36,10,20,30,SOFTWARE",
]
# NOTE ON INVALID EMAILS:
#   A2's email "Erickson_1990@gmailcom" is missing the dot before "com".
#   A3's email "The_lawyer99yahoo.com" is missing the @ symbol entirely.
#   These are INTENTIONAL -- they test whether print_invalid_emails() works.


# =============================================================================
# STEP 2: PARSE DATA AND BUILD THE ROSTER
# =============================================================================
def parse_and_populate(roster):
    """
    Takes each comma-separated string from student_data, splits it into
    individual fields, and calls roster.add() to create Student objects.

    HOW IT WORKS:
        1. Loop through each string in student_data.
        2. Call .split(",") to break the string at every comma.
           Example: "A1,John,Smith,..." becomes ["A1", "John", "Smith", ...]
        3. Extract each field by its position (index) in the resulting list.
        4. Convert types as needed:
           - age, d1, d2, d3 are strings after split, so we cast to int().
           - degree is a string like "SECURITY", so we convert it to the
             DegreeProgram enum using DegreeProgram(value).
        5. Pass everything to roster.add().

    C++ EQUIVALENT:
        In C++, you'd use string parsing with find() and substr():
            size_t pos = studentData[i].find(",");
            string id = studentData[i].substr(0, pos);
            // ... repeat for each field, moving pos forward each time ...

        Or you might use stringstream:
            stringstream ss(studentData[i]);
            string token;
            getline(ss, token, ',');  // reads up to the next comma

        Python's .split(",") does ALL of this in one line. It's one of the
        reasons Python is considered a "scripting" language -- common tasks
        like string parsing are built in and take minimal code.

    WHAT IS `int()`?
        split() returns a list of STRINGS. Even "20" is the string "20",
        not the number 20. int("20") converts the string to an integer.
        C++ equivalent: stoi("20")  (string-to-int).

    WHAT IS `DegreeProgram(parts[8])`?
        parts[8] will be something like "SECURITY". Passing it to
        DegreeProgram() looks up the matching enum member.
        C++ equivalent: a custom stringToDegree() function with if/else.
    """
    for record in student_data:
        parts = record.split(",")
        # parts[0] = ID          e.g., "A1"
        # parts[1] = first name  e.g., "John"
        # parts[2] = last name   e.g., "Smith"
        # parts[3] = email       e.g., "John1989@gmail.com"
        # parts[4] = age         e.g., "20"  (string -- needs int())
        # parts[5] = days 1      e.g., "30"  (string -- needs int())
        # parts[6] = days 2      e.g., "35"  (string -- needs int())
        # parts[7] = days 3      e.g., "40"  (string -- needs int())
        # parts[8] = degree      e.g., "SECURITY" (string -- needs DegreeProgram())

        roster.add(
            parts[0],                   # student_id
            parts[1],                   # first_name
            parts[2],                   # last_name
            parts[3],                   # email
            int(parts[4]),              # age (cast string to int)
            int(parts[5]),              # days_in_course_1
            int(parts[6]),              # days_in_course_2
            int(parts[7]),              # days_in_course_3
            DegreeProgram(parts[8])     # degree_program (cast string to enum)
        )


# =============================================================================
# STEP 3: MAIN FUNCTION -- RUNS ALL REQUIRED OPERATIONS
# =============================================================================
def main():
    """
    Executes every operation required by the C867 rubric, in order.

    The rubric specifies a precise sequence of function calls that must
    appear in main(). We follow that exact order below.

    C++ EQUIVALENT:
        int main() {
            // ... same sequence of calls ...
            return 0;
        }
    """

    # ---- RUBRIC ITEM: Print course title, language, student ID, and name ----
    # This is your program header. The rubric wants to see your course info
    # and the programming language used (Python in our case, not C++).
    print("Course Title: Scripting and Programming - Applications - C867")
    print("Programming Language: Python")
    print("Student Name: MANUAL TESTER")           # TODO: Replace with your full name
    print("Student ID: 007")            # TODO: Replace with your WGU student ID
    print()

    # ---- Create the Roster and populate it from studentData ----
    # This is where we create the "filing cabinet" and fill it with student cards.
    #
    # C++ EQUIVALENT:
    #   Roster classRoster;
    #   for (int i = 0; i < 5; i++) {
    #       // parse studentData[i] and call classRoster.add(...)
    #   }
    class_roster = Roster()
    parse_and_populate(class_roster)

    # ---- RUBRIC F.1: print_all() ----
    # Display all students currently in the roster.
    print("\n--- Displaying All Students ---")
    class_roster.print_all()

    # ---- RUBRIC F.2: print_invalid_emails() ----
    # Show any emails that fail validation (missing @, missing ., or has spaces).
    # Expected output: A2 and A3's emails should appear here.
    print("\n--- Invalid Emails ---")
    class_roster.print_invalid_emails()

    # ---- RUBRIC F.3: print_average_days() for each student ----
    # Loop through each student and print their average days in course.
    #
    # WHY WE LOOP WITH get_student_id():
    #   We access each student's ID through the getter -- even here in main.
    #   This follows the rubric rule: "all external changes/access must use
    #   accessor and mutator functions."
    #
    # C++ EQUIVALENT:
    #   for (int i = 0; i <= classRoster.getLastIndex(); i++) {
    #       classRoster.printAverageDaysInCourse(
    #           classRoster.classRosterArray[i]->getStudentID()
    #       );
    #   }
    print("\n--- Average Days in Course ---")
    for student in class_roster.class_roster_array:
        class_roster.print_average_days(student.get_student_id())

    # ---- RUBRIC F.4: print_by_degree_program(SOFTWARE) ----
    # Show only students in the SOFTWARE degree program.
    print("\n--- Students in SOFTWARE Program ---")
    class_roster.print_by_degree_program(DegreeProgram.SOFTWARE)

    # ---- RUBRIC F.5: remove student A3 ----
    # Remove A3, then print all to confirm, then try removing A3 again
    # to verify the "not found" error message works.
    #
    # This sequence specifically tests:
    #   1. That remove() works for a valid ID.
    #   2. That remove() prints an error for an invalid/already-removed ID.
    #   3. That the roster is actually smaller after removal.
    print("\n--- Removing Student A3 ---")
    class_roster.remove("A3")

    print("\n--- Displaying All Students After Removal ---")
    class_roster.print_all()

    print("\n--- Attempting to Remove A3 Again ---")
    class_roster.remove("A3")

    # ---- CLEANUP / DESTRUCTOR NOTE ----
    # In C++, you would explicitly call:
    #   classRoster.~Roster();
    # or let it happen automatically when classRoster goes out of scope at
    # the end of main(). The destructor would then delete each Student pointer.
    #
    # In Python, when main() finishes, class_roster goes out of scope.
    # The garbage collector will eventually clean up the Roster and all its
    # Student objects. Our __del__ methods will be called, but we don't need
    # to do anything in them -- it's all automatic.


# =============================================================================
# ENTRY POINT GUARD
# =============================================================================
if __name__ == "__main__":
    main()
# WHAT IS `if __name__ == "__main__"`?
#
#   Every Python file has a built-in variable called __name__.
#   - If you RUN this file directly (python main.py), __name__ is set to "__main__".
#   - If another file IMPORTS this file, __name__ is set to "main" (the module name).
#
#   This guard ensures main() only runs when you execute this file directly.
#   Without it, importing main.py from another file would trigger all the
#   print statements -- which you don't want.
#
# C++ EQUIVALENT:
#   C++ doesn't need this guard. The main() function in C++ is special --
#   the compiler knows it's the entry point and only calls it once.
#   Python doesn't have a "special" function, so we use this pattern instead.
