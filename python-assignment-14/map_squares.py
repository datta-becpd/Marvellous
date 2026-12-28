
def map_squares():
    data = [1, 2, 3, 4, 5, 6]
    print(f"Input data: {data}")
    
    mdata = list(map(lambda num : (num * num), data))
    print(f"Squares of data: {mdata}")

def main():
    map_squares()

if __name__ == "__main__":
    main()
