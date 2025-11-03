class Student:
    def __init__(self, name, age, grade, average_score):
        # Инициализация основных атрибутов учащегося
        self.name = name
        self.age = age
        self.grade = grade
        self.average_score = average_score 
    
    def update_score(self, new_score):
        # Обновляет средний балл учащегося
        self.average_score = new_score
        print(f"Оцiнка {self.name} оновлена до {self.average_score}")

    def promote(self):
        # Повышает класс ученика на 1
        self.grade += 1
        print(f"{self.name} переведено до {self.grade} класу")

    def get_info(self):
        # Возвращает краткую характеристику учащегося
        return (f"Учень: {self.name}, {self.age} років, "
                f"{self.grade} клас, середній бал: {self.average_score}")


# Создание нескольких учащихся
student1 = Student("Олег", 15, 9, 10.5)
student2 = Student("Макс", 14, 10, 11.2)
student3 = Student("Юля", 13, 8, 9.8)



# Демонстрация работы методов
print(student1.get_info())
print(student2.get_info())
print(student3.get_info())

student1.update_score(11.0)
student3.promote()

print("\nПісля оновлення:")

print(student1.get_info())
print(student3.get_info())