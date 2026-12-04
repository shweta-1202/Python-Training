class Course_info:
    college_name = "Saraswati Education Society's Saraswati College of Engineering"

    def __init__(self,course_name,duration):
        self.course_name = course_name
        self.duration = duration

    def ShowInfo(self):
        print(f'My course name is {self.course_name} and is of {self.duration} hours and i belong to college {self.college_name}')


Shweta = Course_info("Data Science", 30)
Shweta.ShowInfo()                                                