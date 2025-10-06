'''Создайте класс «Библиотека».Класс предназначен для хранения информации
о библиотеке(название, адрес, количество книг и т.д.).Используя перегрузку
операторов реализуйте следующие арифметические операции:
+ добавляет к количеству книг указанное значение;
- вычитает из количества книг указанное значение;
+= добавляет к количеству книг указанное значение;
-= вычитает из количества книг указанное значение;
Используя перегрузку операторов (255cтр) реализуйте(сравнение по количеству книг):
<; >; <=; >=; ==; !=
Написать в отдельном файле тесты для реализованных методов, используя assert.'''

class Library:
    def __init__(self, name, address, count_book=0):
        self.name = name
        self.address = address
        self.count_book = count_book

    # def get_count_book(self):
    #     return self.__count_book

    def __add__(self, other):
        return self.count_book + other

    def __sub__(self, other):
        return self.count_book - other

    def __iadd__(self, other):
        self.count_book += other
        return self

    def __isub__(self, other):
        self.count_book -= other
        return self

    def __eq__(self, other):
        return self.count_book == other

    def __ne__(self, other):
        return self.count_book != other

    def __lt__(self, other):
        return self.count_book < other

    def __le__(self, other):
        return self.count_book <= other

    def __gt__(self, other):
        return self.count_book > other

    def __ge__(self, other):
        return self.count_book >= other

# library1 = Library("Школьная", "Шафиева 15", 500)
# library1.__add__(20)
# print(library1.count_book)
