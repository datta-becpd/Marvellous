
def check_prime(num):
    is_prime = True
    for i in range(2, num):
        if (num % i == 0):
            is_prime = False
            break
    return is_prime
    

def main():
    num = int(input("Enter the numer: "))
    is_prime = check_prime(num)    
    if is_prime:
        print("Prime Number")
    else:
        print("Not Prime Number") 

if __name__ == "__main__":
    main()
