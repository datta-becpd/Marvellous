
def check_perfect(num):
    total = 0
    for i in range(1, num):
        if num% i == 0:
            total = total + i
    if (num > 0 and total == num):
        print("Perfect Number")
    else:
        print("Not Perfect Number")

def main():
    num = int(input("Enter the number: "))    
    check_perfect(num)   
    
if __name__ == "__main__":
    main()
