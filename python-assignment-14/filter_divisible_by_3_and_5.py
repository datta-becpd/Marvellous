
def filter_numbers():
    data = [10, 15, 20, 30, 33, 45, 50]
    print(f"Input data: {data}")
    
    fdata = list(filter(lambda num : (num % 3 == 0 and num % 5 == 0), data))
    print(f"Numbers divisible by 3 and 5: {fdata}")    

def main():
    filter_numbers()    

if __name__ == "__main__":
    main()
