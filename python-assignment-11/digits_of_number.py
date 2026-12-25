
def count_digits(num):
    count = 0
    while num > 0:
        count = count + 1
        num = num // 10   
    return count    

def main():
    num = int(input("Enter the numer: "))
    count = count_digits(num)    
    print(f"Counts of digits is {count} in the given number {num}")

if __name__ == "__main__":
    main()
