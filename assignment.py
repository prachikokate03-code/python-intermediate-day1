class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll
        self.grades = {}

    def add_grade(self, subject, marks):
        self.grades[subject] = marks

    def display_report(self):
        print("\n------ Report Card ------")
        print("Name :", self.name)
        print("Roll :", self.roll)

        total = 0

        for subject, marks in self.grades.items():
            print(subject, ":", marks)
            total += marks

        if len(self.grades) > 0:
            average = total / len(self.grades)
            print("Average :", average)
        else:
            print("No grades available")


student = Student("Prachi", 101)

student.add_grade("Python", 95)
student.add_grade("Math", 88)
student.add_grade("English", 91)

student.display_report() 