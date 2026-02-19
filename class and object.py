class student:
    def __init__(self, roll_number, name, marks):
        self.roll_number = roll_number
        self.name = name
        self.marks = marks
    def display(self):
        print("roll number:", self.roll_number)
        print("name:", self.name)
        print("marks:", self.marks)

D1 = student(667, "bhargav", 101)
D1.display()
