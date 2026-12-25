
def check_palindrome(num):
    is_palindrome = False
    original = num
    rev_num = 0
    while num > 0:
        digit = num % 10
        rev_num = (rev_num * 10) + digit
        num = num // 10
    if(original == rev_num):
        is_palindrome = True
    return is_palindrome        

def main():
    num = int(input("Enter the numer: "))
    is_palindrome = check_palindrome(num)    
    if(is_palindrome):            
        print(f"The given number {num} is palindrome")
    else:
        print(f"The given number {num} is not palindrome")

if __name__ == "__main__":
    main()
