class Student:

    def __init__(self):
        self.__marks = [77, 88, 99, 66]
        self.total = 0

    def get_marks(self):
        for mark in self.__marks:
            if mark >= 0 and mark <= 100:
                continue
            else:
                print("Invalid Mark")
                return

    def calculate_total(self):
        for mark in self.__marks:
            self.total += mark

        print("Total Mark:", self.total)
s = [66]


s = Student()
s.get_marks()
s.calculate_total()