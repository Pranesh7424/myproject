class Calc:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2
    def add(self):
        return self.num1 + self.num2
    def sub(self):
        return self.num1 - self.num2
    def mul(self):
        return self.num1 * self.num2
    def div(self):
        return self.num1 / self.num2
while True:
    try:
        print("\n========== Simple Calculator ==========")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")
        print("=======================================")
        choice = int(input("Select an option (1-5): "))
        if choice == 5:
            print("Thank you for using the Calculator 👋")
            break
        if choice not in [1, 2, 3, 4]:
            raise ValueError("Invalid option selected!")
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        calc = Calc(num1, num2)
        if choice == 1:
            result = calc.add()
        elif choice == 2:
            result = calc.sub()
        elif choice == 3:
            result = calc.mul()
        elif choice == 4:
            result = calc.div()
        print(f"Result: {result}")
        print("Operation completed successfully!")
    except Exception as e:
        print(f"[Error] {e}")