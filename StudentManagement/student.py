class Student:
    def __init__(self, student_id, name, group, gpa):
        self.student_id = student_id
        self.name = name
        self.group = group
        self.gpa = gpa

    def display(self):
        return (
            f"ID: {self.student_id}, "
            f"Name: {self.name}, "
            f"Group: {self.group}, "
            f"GPA: {self.gpa}"
        )
    
