
def find_factors(num):
    for i in range(1, num + 1, 1):
        if num % i == 0:
            print(i)    

def main():
    num = int(input("Enter the numer: "))
    find_factors(num)    

if __name__ == "__main__":
    main()
