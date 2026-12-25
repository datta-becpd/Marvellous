
def sum_digits(num):
    sum = 0
    while num > 0:        
        digit = num % 10
        sum = sum + digit
        num = num // 10
    return sum    


def main():
    num = int(input("Enter the numer: "))
    sum = sum_digits(num)    
    print(f"Sum of digits is {sum} for the given number {num}")

if __name__ == "__main__":
    main()
