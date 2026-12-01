from src.operands import *
from src.gui import *
from sys import exit

import math



def init() -> None:
    show_menu()



class loop:
    def __init__(self, num1: float, num2: float, choice: int) -> None:
        self.choice = str(choice)
        self.num1 = num1
        self.num2 = num2


    def basic(self) -> float:
        if self.choice == "1": result = base.addition(self.num1, self.num2)
        elif self.choice == "2": result = base.subtraction(self.num1, self.num2)
        elif self.choice == "3": result = base.multiplication(self.num1, self.num2)
        elif self.choice == "4": result = base.division(self.num1, self.num2)
        elif self.choice == "5": result = base.power(self.num1, self.num2)
        elif self.choice == "7": result = complex.percentage(self.num1, self.num2)
        else:
            print(f"Unknown op: {self.choice}")
            return -1

        return float(result)


    def advanced(self) -> float:
        if self.choice == "6": result = complex.square_root(self.num1)
        elif self.choice == "8": result = complex.factorial(self.num1)
        elif self.choice == "9": result = complex.logarithm(self.num1)
        else:
            print(f"Unknown op: {self.choice}")
            return -1

        return result



def main() -> None:
    choice = input("Select your operation: ").strip()
    if choice == "0":
        print("Thank you for using the calculator!")
        exit(0)

    result = -1

    try:
        if choice in ["1", "2", "3", "4", "5", "7"]:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            num1, num2, choice = float(num1), float(num2), str(choice)
            result = loop(num1, num2, choice).basic()

        elif choice in ["6", "8", "9"]:
            num1 = float(input("Enter a number: "))
            num1, choice = float(num1), str(choice)
            result = loop(num1, 0.0, choice).advanced()

        else:
            print("Invalid choice! Select between 0 and 9.")

        if result != -1:
            print("\nResult:", result)

    except KeyboardInterrupt:
        print("Type '0' to exit")

    except Exception as error:
        print("Error:", error)
        exit(1)



if __name__ == "__main__":
    init()
    while True:
        main()