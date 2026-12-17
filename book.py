
from abc import ABC, abstractmethod

class Booking(ABC):
    @abstractmethod
    def display(self):
        pass
    
    def __init__(self):
            self.name = ["Mahi", "Ravi", "Priya", "Kavi", "Arun"]
            self.__destination = ["Chennai", "Madurai", "Trichy", "Salem", "Coimbatore"]
            self.date = "20-12-2026"
            self.count = 5

    def get_destination(self):
        return self.__destination


class Train(Booking):

    def display(self):
        print("\n--- TRAIN BOOKING ---")
        print("Travel Date:", self.date)
        print("Total Passengers:", self.count)

        for i in range(self.count):
            print("\nPassenger Name:", self.name[i])
            print("Destination:", self.get_destination()[i])


class Bus(Booking):

    def display(self):
        print("\n--- BUS BOOKING ---")
        print("Travel Date:", self.date)
        print("Total Passengers:", self.count)

        for i in range(self.count):
            print("\nPassenger Name:", self.name[i])
            print("Destination:", self.get_destination()[i])


while True:

    print("\n1. Train Booking")
    print("2. Bus Booking")
    print("3. Exit")

    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        t = Train()
        t.display()

    elif choice == 2:
        b = Bus()
        b.display()

    elif choice == 3:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")

