# Класс для хранения информации о студенте
class Student:
    def __init__(self, name, group):
        self.name = name
        self.group = group
        self.grades = []  # Список оценок студента

    # Добавление новой оценки
    def add_grade(self, grade):
        self.grades.append(grade)

    # Вычисление среднего балла
    def average_grade(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)


# Функция для вывода информации о студенте
def print_student(student):
    print("Имя:", student.name)
    print("Группа:", student.group)
    print("Оценки:", student.grades)
    print("Средний балл:", student.average_grade())


# Создаём объект студента
student1 = Student("Таня", "1 курс")

# Добавляем оценки
student1.add_grade(5)
student1.add_grade(4)
student1.add_grade(5)

# Выводим информацию
print_student(student1)