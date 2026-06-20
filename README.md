Python Fundamentals Assignment

Files

q1_result_analyzer.py - Student Result Analyzer - types, if-elif-else, loops, functions
q2_library_system.py - Library Management System - dict, list, set, tuple, functions
q3_shopping_cart.py - Shopping Cart (Mutable Default Bug) - default args, mutability, pass-by-reference

Q1
analyze_result(name, roll, marks) computes total, average, grade (A through Fail), and lists subjects scored below 40.

Q2
Catalog stored as a dict (id maps to title, author, year). Borrowed books stored as a list since order matters. Members stored as a set so there are no duplicates. 
Functions: add_book, borrow_book, return_book, register_member, show_available.

Q3
Part A: spot the cart=[] mutable-default bug.
Part B: fix it using cart=None.
Part C: full cart system with create_cart, add_to_cart, update_price, calculate_total, showing two carts stay independent and tuple edits raise TypeError. 
Discussion answers included as comments at the bottom of the file.

Run

python q1_result_analyzer.py
python q2_library_system.py
python q3_shopping_cart.py
