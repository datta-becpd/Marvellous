
def filter_numbers():
    data = [1, 2, 3, 4, 5, 6]
    print(f"Input data: {data}")
    
    fdata = list(filter(lambda num : (num % 2 == 0), data))
    print(f"Even numbers: {fdata}") 

def main():
    filter_numbers()

if __name__ == "__main__":
    main()
