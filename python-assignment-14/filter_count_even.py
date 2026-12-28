
def filter_numbers():
    data = [1, 2, 3, 4, 5, 6]
    print(f"Input data: {data}")

    fdata = list(filter(lambda num : (num % 2 == 0), data))
    count_even = len(fdata)
    print(f"Count of even numbers is: {count_even}")

def main():
    filter_numbers()

if __name__ == "__main__":
    main()
