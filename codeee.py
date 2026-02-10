class Student:

    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.present = False

    def mark_present(self):
        self.present = True

    def display_attendance(self):
        status = "Present" if self.present else "Absent"
        print(self.roll_no, "-", self.name, ":", status)


s1 = Student("wafa", 1)
s2 = Student("hasna", 2)
s3 = Student("udaifa", 3)
s4 = Student("Rana", 4)
s5 = Student("sulthana", 5)
s6 = Student("sjaniya", 6)
s7 = Student("saneetha", 7)


s1.mark_present()
s3.mark_present()
s4.mark_present()
s2.mark_present()
s5.mark_present()
s6.mark_present()


print("📋 Attendance List 09/02/2026")
s1.display_attendance()
s2.display_attendance()
s3.display_attendance()
s4.display_attendance()
s5.display_attendance()
s6.display_attendance()
s7.display_attendance()
