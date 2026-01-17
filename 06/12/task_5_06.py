class Student:

    def __init__(self, name):
        self.name = name
        self.grades = {}

    def add_grade(self, subject, grade):
        if subject not in self.grades:
            self.grades[subject] = []
        self.grades[subject].append(grade)

    def get_average_grade(self, subject):
        if subject not in self.grades or len(self.grades[subject]) == 0:
            return 0
        return sum(self.grades[subject]) / len(self.grades[subject])
    
    def get_overall_average_grade(self):
        all_grades = []
        for subject_grades in self.grades.values():
            all_grades.extend(subject_grades)
        if not all_grades:
            return 0
        return sum(all_grades) / len(all_grades)
