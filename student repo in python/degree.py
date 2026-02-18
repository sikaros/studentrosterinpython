# degree.py
# =========
# This file defines the DegreeProgram enumeration (enum).
#
# WHY THIS FILE EXISTS:
# In the C867 C++ version, you would create a "degree.h" header file with an
# enumerated type (enum) to represent the three degree programs. Enums give us
# a fixed set of named constants -- instead of passing around raw strings like
# "SECURITY" (which are easy to misspell), we use a typed value like
# DegreeProgram.SECURITY that Python (or C++) can validate for us.
#
# C++ EQUIVALENT:
#   // degree.h
#   enum DegreeProgram { SECURITY, NETWORK, SOFTWARE };
#
#   In C++, enums are just integers under the hood (SECURITY=0, NETWORK=1, SOFTWARE=2).
#   You would #include "degree.h" in any file that needs to reference a degree program.
#
# PYTHON APPROACH:
#   Python doesn't have built-in enums like C++. Instead, we import the `Enum`
#   class from Python's standard `enum` module and create a subclass.
#   Each member gets a string value so it prints nicely (e.g., "SECURITY"
#   instead of "DegreeProgram.SECURITY").
#   Other files will do: from degree import DegreeProgram


from enum import Enum
# `from enum import Enum` brings in Python's Enum base class.
#
# C++ COMPARISON:
#   In C++, enums are a built-in language feature -- no #include needed.
#   In Python, Enum is part of the standard library, so we import it.
#   Think of `from enum import Enum` like doing `#include <enum>` if such
#   a header existed in C++.


class DegreeProgram(Enum):
    """
    DegreeProgram defines the three valid degree programs a student can enroll in.

    HOW ENUMS WORK:
        - Each member (SECURITY, NETWORK, SOFTWARE) is a constant.
        - Once defined, you CANNOT add, remove, or change members at runtime.
        - This protects us from typos and invalid values.

    C++ EQUIVALENT:
        enum DegreeProgram { SECURITY, NETWORK, SOFTWARE };

        In C++, SECURITY would equal 0, NETWORK would equal 1, SOFTWARE would equal 2.
        They are integers. If you print them, you get "0", "1", "2" -- not the name.

    PYTHON DIFFERENCE:
        Here we assign string values ("SECURITY", etc.) so that when we print
        a DegreeProgram member, we get a human-readable name. We can also
        look up a member from a string using DegreeProgram("SECURITY").

    USAGE EXAMPLES:
        degree = DegreeProgram.SECURITY      # assign an enum member
        degree = DegreeProgram("SECURITY")   # look up from a string (useful for parsing)
        print(degree.value)                  # prints: SECURITY
        print(degree.name)                   # prints: SECURITY
        degree == DegreeProgram.SECURITY     # True -- comparison works
    """

    SECURITY = "SECURITY"
    NETWORK  = "NETWORK"
    SOFTWARE = "SOFTWARE"

    # Each line above creates one enum member.
    #
    # The left side (SECURITY) is the member NAME -- accessed via DegreeProgram.SECURITY
    # The right side ("SECURITY") is the member VALUE -- accessed via .value
    #
    # We intentionally make name and value the same string so that:
    #   1. Printing is clean:  print(degree.value)  -->  "SECURITY"
    #   2. Parsing from the studentData strings is easy:
    #      DegreeProgram("SECURITY") returns DegreeProgram.SECURITY
    #
    # C++ NOTE:
    #   In C++, you'd often write a separate function like:
    #     DegreeProgram stringToDegree(string s) {
    #         if (s == "SECURITY") return SECURITY;
    #         ...
    #     }
    #   Python's Enum handles this automatically with DegreeProgram("SECURITY").
