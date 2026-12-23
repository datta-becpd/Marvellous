
def check_greater_number(num1, num2):
    result = None
    if (num1 > num2):
        result = num1
    else:
        result = num2
    return result    

def main():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    result = check_greater_number(num1, num2)
    print(f"Greater number is {result}")

if __name__ == "__main__":
    main()
