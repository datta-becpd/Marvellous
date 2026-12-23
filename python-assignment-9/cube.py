
def cube(num):
    result = None
    result = (num * num * num)
    return result

def main():
    num = int(input("Enter the number:"))
    result = cube(num)
    print(f"Cube of the given number is {result}")

if __name__ == "__main__":
    main()
