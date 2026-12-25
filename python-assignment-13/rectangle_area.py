

def area(length, width):
    area = length * width
    return area
    

def main():
    length = int(input("Enter length number: "))
    width = int(input("Enter width number: "))

    ans = area(length, width)
    print(f"Area of rectangle is: {ans}")
    
if __name__ == "__main__":
    main()
