# debug.py -- A scratch file for testing individual pieces of the project.
#
# WHY YOUR ORIGINAL CODE DIDN'T WORK:
#   You called class_roster.print_invalid_emails(), but class_roster was never
#   defined in THIS file. That variable only exists inside main.py's main()
#   function. Each Python file has its own separate namespace (scope).
#
# C++ EQUIVALENT OF THIS MISTAKE:
#   Imagine writing a new .cpp file and trying to use a local variable
#   from main.cpp without declaring it. The compiler would say:
#       error: 'classRoster' was not declared in this scope
#   Python gives you a similar error:
#       NameError: name 'class_roster' is not defined
#
# THE FIX:
#   You must import Roster, create an instance, and add students to it
#   before you can call any of its methods.

from roster import Roster
from degree import DegreeProgram

# Step 1: Create a Roster (empty filing cabinet)
class_roster = Roster()

# Step 2: Add a few students to test with (including intentionally bad emails)
class_roster.add("A1", "John", "Smith", "John1989@gmail.com", 20, 30, 35, 40, DegreeProgram.SECURITY)
class_roster.add("A2", "Suzan", "Erickson", "Erickson_1990@gmailcom", 19, 50, 30, 40, DegreeProgram.NETWORK)
class_roster.add("A3", "Jack", "Napoli", "The_lawyer99yahoo.com", 19, 20, 40, 33, DegreeProgram.SOFTWARE)

# Step 3: NOW you can call the method -- class_roster exists and has data
print("\n--- Invalid Emails ---")
class_roster.print_invalid_emails()
