from functools import reduce

def reduce_numbers():
    data = [1, 2, 3, 4, 5, 6]
    print(f"Input data: {data}")
    
    rdata = reduce(lambda a, b : (a + b), data)
    print(f"Addition of all elements: {rdata}")    

def main():
    reduce_numbers()

if __name__ == "__main__":
    main()
