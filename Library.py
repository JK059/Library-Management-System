users = {"admin": "admin123"}
def login(username, password):
    if users.get(username) == password:
        return "Login Successful"
    return "Login Failed"
print(login("admin", "admin123"))
students = []
def add_student(name):
    students.append(name)
add_student("Jai")
add_student("JK")
print(students)

books = ["Python Basics", "Data Structures", "Machine Learning"]
def show_books():
    for book in books:
        print(book)
show_books()
