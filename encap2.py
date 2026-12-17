class Student:

    def __init__(self,name):
        self.name = name
        self.__marks = []
        self.total = 0

    def get_marks(self):
        for i in range(4):
            mark = int(input("Enter mark: "))
            if mark >= 0 and mark <= 100:
                self.__marks.append(mark)
            else:
                print("Invalid mark")
                return

    def calculate_total(self):
        for mark in self.__marks:
            self.total += mark

        print("Total Mark:", self.total)


s = Student()
s.__get_marks()
s.calculate_total()