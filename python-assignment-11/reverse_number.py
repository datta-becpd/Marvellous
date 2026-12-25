
def rev_number(num):
    rev_num = 0
    while num > 0:
        digit = num % 10
        rev_num = (rev_num * 10) + digit
        num = num // 10
    return rev_num    

def main():
    num = int(input("Enter the numer: "))
    rev_num = rev_number(num)    
    print(f"The reverse number is {rev_num} for the given number {num}")

if __name__ == "__main__":
    main()
