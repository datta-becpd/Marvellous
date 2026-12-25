
def area(radius):
    PI = 3.14
    area = PI * radius * radius
    return area

def main():
    radius = int(input("Enter radius: "))
    
    ans = area(radius)
    print(f"Area of circle is: {ans}")
  
if __name__ == "__main__":
    main()
