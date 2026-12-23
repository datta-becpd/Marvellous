
def square(num):
    result = None
    result = num * num
    return result

def main():
    num = int(input("Enter the number: "))
    result = square(num)
    print(f"Square of the given number is {result}")

if __name__ == "__main__":
    main()
