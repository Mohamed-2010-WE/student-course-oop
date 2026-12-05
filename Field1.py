class Studend:
    def __init__(self,student_name,student_ID,grade):
        self.student_name=student_name
        self.student_ID=student_ID
        self.grade=grade
    def stady(self):
        print(f"student_name: {self.student_name}")
        print(f"student_ID: {self.student_ID}")
        print(f"grade: {self.grade}")
#student1 = Studend("Mohamed",19,2) 
#student1.stady()

class Course:
    def __init__(self,course_name,course_code):
        self.course_name=course_name
        self.course_code=course_code
    def display(self):
        print(f"course_name: {self.course_name}")
        print(f"course_code: {self.course_code}")
#course1 = Course("IBM",33432)
#course1.display()

class ScoreRecord:
    def __init__(self,subject_name,score):
        self.subject_name=subject_name
        self.score=score
    def display(self):
        print(f"subject_name: {self.subject_name}")
        print(f"score: {self.score}")
course1 = Course("AI",200)
course1.display()
