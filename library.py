class Library:
    def __init__(self):
        self.books = []
        self.students = {}

    def add_book(self, book_name):
        self.books.append(book_name)
        print(f"Book '{book_name}' added successfully.")

    def view_books(self):
        print("Available Books:")
        for book in self.books:
            print("-", book)

    def register_student(self, student_id, name):
        self.students[student_id] = name
        print(f"Student {name} registered successfully.")

    def view_students(self):
        print("Registered Students:")
        for sid, name in self.students.items():
            print(sid, ":", name)
