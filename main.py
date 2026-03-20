text = input("Enter your question: ")

if "students" in text:
    print("SELECT * FROM students;")
else:
    print("Query not supported")
