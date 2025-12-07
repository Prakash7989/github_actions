"""
Simple Calculator Application
A basic calculator with arithmetic operations
"""

 
class Calculator:
    """Simple calculator class with basic operations"""
    
    def add(self, a: float, b: float) -> float:
        """Add two numbers"""
        return a + b
    
    def subtract(self, a: float, b: float) -> float:
        """Subtract two numbers"""
        return a - b
    
    def multiply(self, a: float, b: float) -> float:
        """Multiply two numbers"""
        return a * b
    
    def divide(self, a: float, b: float) -> float:
        """Divide two numbers"""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

    def power(self, a: float, b: float) -> float:
        """Raise a to the power of b"""
        return a ** b

def main():
    """Main function to demonstrate calculator usage"""
    calc = Calculator()
    
    print("Calculator Demo")
    print("=" * 30)
    print(f"10 + 5 = {calc.add(10, 5)}")
    print(f"10 - 5 = {calc.subtract(10, 5)}")
    print(f"10 * 5 = {calc.multiply(10, 5)}")
    print(f"10 / 5 = {calc.divide(10, 5)}")
    print(f"10 ^ 5 = {calc.power(10, 5)}")


if __name__ == "__main__":
    main()

