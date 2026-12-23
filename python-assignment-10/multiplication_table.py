
def create_multiplication_table(num):
    for i in range(1, 11):
        print(num * i)

def main():
    num = int(input("Enter the number: "))
    create_multiplication_table(num)

if __name__ == "__main__":
    main()
