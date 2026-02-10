class Student:
    
    # Constructor
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    
    # Method
    def display(self):
        print("Student Name:", self.name)
        print("Student Marks:", self.marks)


# Creating Object
s1 = Student("Fathima", 85)

# Calling Method
s1.display()
