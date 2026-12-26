# ---- School Class Organiser ----

# step 1 - create a list of classmates 
classmates = ["Aarav","Priya","Rahul","Sneha","Dev"]
print("class list:", classmates)

# step 2 - Access the list 
print("Total students:", len(classmates))
print("first student:",classmates[0])
print("last student:",classmates[-1])
print("First three:",classmates[:3])

# step 3 - modify the list
classmates.append("Meera")
print("\nAfter adding Meera:", classmates)

classmates.remove("Dev")
print("After removing Dev:", classmates)

classmates.sort()
print("Sorted alphabetically:", classmates)

classmates.reverse()
print("Reversed:", classmates)

# step 4 - create a teacher dictionary
teacher = {
    "name": "Mr. sharma",
    "subject": "Python",
    "experience": 5
}

print("\nTeacher profile:", teacher)

# step 5 - Dictionary operations
print("subject:", teacher["subject"])
print("Experience:", teacher.get("experience","not found"))
teacher["experience"] = 6
teacher["email"] = "shama@school.com"
teacher.pop("experience")
print("update teacher profile:",  teacher)