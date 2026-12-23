
def sum_natural_numbers(num):
    sum = 0
    for i in range(1, (num + 1), 1):
        sum = sum + i
    return sum
    

def main():
    num = int(input("Enter the numer:"))
    result = sum_natural_numbers(num)
    print(f"Sum of natural numbers is {result}")

if __name__ == "__main__":
    main()
