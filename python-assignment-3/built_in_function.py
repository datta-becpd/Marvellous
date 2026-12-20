from sys import getsizeof

def main():
    num = int(input("Enter the number: "))
   
    print("Memory address is: ", id(num))
    print("Data type is: ", type(num))
    print("Size in bytes: ", getsizeof(num))

if __name__ == "__main__":
    main()
