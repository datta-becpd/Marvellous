
def factorial(num):
    fact = 1
    for i in range(1, (num + 1), 1):
        fact = fact * i
    return fact    

def main():
    num = int(input("Enter the numer:"))
    result = factorial(num)
    print(f"Factorial of the given number is {result}")

if __name__ == "__main__":
    main()
