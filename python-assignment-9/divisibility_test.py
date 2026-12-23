
def divisibility_test(num):
    result = False   
    if ((num % 3 == 0) and (num % 5 == 0)):        
        result = True
    return result    

def main():
    num = int(input("Enter the number: "))
    result = divisibility_test(num)    
    if (result == True):
        print(f"The given number {num} is divisible by 3 and 5.")
    else:
        print(f"The given number {num} is not divisible by 3 and 5.")            


if __name__ == "__main__":
    main()
