class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
    
    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            return 'Ошибка'
        if course not in self.courses_in_progress or course not in lecturer.courses_attached:
            return 'Ошибка'
        if grade < 1 or grade > 10:
            return 'Ошибка'
            
        if hasattr(lecturer, 'grades'):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            lecturer.grades = {course: [grade]}
        return None
    
    def __str__(self):
        avg_grade = self._calculate_avg_grade()
        courses_in_progress = ', '.join(self.courses_in_progress)
        finished_courses = ', '.join(self.finished_courses)
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за домашние задания: {avg_grade}\nКурсы в процессе изучения: {courses_in_progress}\nЗавершенные курсы: {finished_courses}"
    
    def _calculate_avg_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return round(sum(all_grades) / len(all_grades), 1)
    
    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._calculate_avg_grade() < other._calculate_avg_grade()
    
    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._calculate_avg_grade() <= other._calculate_avg_grade()
    
    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._calculate_avg_grade() == other._calculate_avg_grade()

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
    
    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
    
    def __str__(self):
        avg_grade = self._calculate_avg_grade()
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {avg_grade}"
    
    def _calculate_avg_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return round(sum(all_grades) / len(all_grades), 1)
    
    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._calculate_avg_grade() < other._calculate_avg_grade()
    
    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._calculate_avg_grade() <= other._calculate_avg_grade()
    
    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._calculate_avg_grade() == other._calculate_avg_grade()

class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

# Функции для подсчета средних оценок
def calculate_avg_hw_grade(students, course):
    """Подсчет средней оценки за домашние задания по конкретному курсу"""
    total_grades = []
    for student in students:
        if course in student.grades:
            total_grades.extend(student.grades[course])
    
    if not total_grades:
        return 0
    return round(sum(total_grades) / len(total_grades), 1)

def calculate_avg_lecture_grade(lecturers, course):
    """Подсчет средней оценки за лекции по конкретному курсу"""
    total_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            total_grades.extend(lecturer.grades[course])
    
    if not total_grades:
        return 0
    return round(sum(total_grades) / len(total_grades), 1)

# СОЗДАЕМ ЭКЗЕМПЛЯРЫ
# Студенты
student1 = Student('Ruoy', 'Eman', 'male')
student1.courses_in_progress = ['Python', 'Git']
student1.finished_courses = ['Введение в программирование']

student2 = Student('Anna', 'Smith', 'female')
student2.courses_in_progress = ['Python', 'Java']
student2.finished_courses = ['Основы программирования']

# Лекторы
lecturer1 = Lecturer('Some', 'Buddy')
lecturer1.courses_attached = ['Python', 'Git']

lecturer2 = Lecturer('John', 'Doe')
lecturer2.courses_attached = ['Python', 'Java']

# Ревьюеры
reviewer1 = Reviewer('Mike', 'Johnson')
reviewer1.courses_attached = ['Python', 'Git']

reviewer2 = Reviewer('Sarah', 'Wilson')
reviewer2.courses_attached = ['Python', 'Java']

# ВЫЗЫВАЕМ МЕТОДЫ
print("=== ВЫЗОВ МЕТОДОВ ===")

# Ревьюеры оценивают домашние задания
print("1. Оценка домашних заданий:")
reviewer1.rate_hw(student1, 'Python', 9)
reviewer1.rate_hw(student1, 'Python', 10)
reviewer1.rate_hw(student1, 'Git', 8)

reviewer2.rate_hw(student2, 'Python', 10)
reviewer2.rate_hw(student2, 'Python', 9)
reviewer2.rate_hw(student2, 'Java', 8)

print(f"Оценки student1: {student1.grades}")
print(f"Оценки student2: {student2.grades}")

# Студенты оценивают лекции
print("\n2. Оценка лекций:")
student1.rate_lecture(lecturer1, 'Python', 9)
student1.rate_lecture(lecturer1, 'Python', 10)
student2.rate_lecture(lecturer1, 'Python', 8)

student2.rate_lecture(lecturer2, 'Python', 10)
student2.rate_lecture(lecturer2, 'Java', 9)
student1.rate_lecture(lecturer2, 'Python', 9)

print(f"Оценки lecturer1: {lecturer1.grades}")
print(f"Оценки lecturer2: {lecturer2.grades}")

# ВЫВОД ИНФОРМАЦИИ ОБ ОБЪЕКТАХ
print("\n=== ИНФОРМАЦИЯ ОБ ОБЪЕКТАХ ===")
print("Ревьюеры:")
print(reviewer1)
print()
print(reviewer2)
print("\nЛекторы:")
print(lecturer1)
print()
print(lecturer2)
print("\nСтуденты:")
print(student1)
print()
print(student2)

# СРАВНЕНИЕ ОБЪЕКТОВ
print("\n=== СРАВНЕНИЕ ОБЪЕКТОВ ===")
print(f"student1 < student2: {student1 < student2}")
print(f"student1 == student2: {student1 == student2}")
print(f"student1 > student2: {student1 > student2}")

print(f"lecturer1 < lecturer2: {lecturer1 < lecturer2}")
print(f"lecturer1 == lecturer2: {lecturer1 == lecturer2}")
print(f"lecturer1 > lecturer2: {lecturer1 > lecturer2}")

# ВЫЗОВ ФУНКЦИЙ ДЛЯ ПОДСЧЕТА СРЕДНИХ ОЦЕНОК
print("\n=== СРЕДНИЕ ОЦЕНКИ ПО КУРСАМ ===")
students_list = [student1, student2]
lecturers_list = [lecturer1, lecturer2]

python_avg_hw = calculate_avg_hw_grade(students_list, 'Python')
java_avg_hw = calculate_avg_hw_grade(students_list, 'Java')
git_avg_hw = calculate_avg_hw_grade(students_list, 'Git')

python_avg_lecture = calculate_avg_lecture_grade(lecturers_list, 'Python')
java_avg_lecture = calculate_avg_lecture_grade(lecturers_list, 'Java')

print(f"Средняя оценка за домашние задания по Python: {python_avg_hw}")
print(f"Средняя оценка за домашние задания по Java: {java_avg_hw}")
print(f"Средняя оценка за домашние задания по Git: {git_avg_hw}")

print(f"Средняя оценка за лекции по Python: {python_avg_lecture}")
print(f"Средняя оценка за лекции по Java: {java_avg_lecture}")