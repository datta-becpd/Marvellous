
def addition(num1, num2):
    result = num1 + num2
    return result;

def substraction(num1, num2):
    result = num1 - num2
    return result;

def multiplication(num1, num2):
    result = num1 * num2
    return result;

def divison(num1, num2):
    result = num1 / num2
    return result;


def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    ans = addition(num1, num2)
    print(f"Addition is {ans}")

    ans = substraction(num1, num2)
    print(f"Substraction is {ans}")

    ans = multiplication(num1, num2)
    print(f"Multiplication is {ans}")
    
    ans = divison(num1, num2)
    print(f"Division is {ans} ")
    
if __name__ == "__main__":
    main()
