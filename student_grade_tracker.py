# Student Subject & Grade Tracker (Lists & Tuples Practice)

# A tuple of fixed core subjects (cannot be changed)
core_subjects = ("Math", "Science", "English")
print("Core Subjects:", core_subjects)

# A list to store marks entered by the user
marks = []
marks.append(int(input("Enter Math marks: ")))
marks.append(int(input("Enter Science marks: ")))
marks.append(int(input("Enter English marks: ")))

# Sorting a copy of the list without changing the original order
sorted_marks = marks.copy()
sorted_marks.sort()

print("\nYour Marks in order:", marks)
print("Highest Mark:", sorted_marks[-1])
print("Lowest Mark:", sorted_marks[0])