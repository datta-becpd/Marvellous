
def odd_numbers(num):
    for i in range(1, (num + 1), 1):
        if (i % 2 != 0):
            print(i)   

def main():
    num = int(input("Enter the numer:"))
    odd_numbers(num)    

if __name__ == "__main__":
    main()
