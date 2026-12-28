from functools import reduce

def reduce_min():
    data = [1, 2, 3, 4, 5]
    print(f"Input data: {data}")
    
    rdata = reduce(lambda a, b : (a if a < b else b), data)
    print(f"Minimum element is: {rdata}")      

def main():
    reduce_min()

if __name__ == "__main__":
    main()
