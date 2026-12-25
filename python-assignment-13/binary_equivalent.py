
def find_binary(num):
    binary = ""
    while num > 0:
        binary = str(num % 2) + binary
        num = num // 2
    print(binary)

def main():
    num = int(input("Enter the number: "))    
    find_binary(num)   
    
if __name__ == "__main__":
    main()
