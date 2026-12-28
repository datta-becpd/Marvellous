
def filter_strs():
    data = ["Marvellous", "Pune", "Python", "Mumbai", "Kolhapur", "ABC"]
    print(f"Input data: {data}")
    
    fdata = list(filter(lambda s : (len(s) > 5), data))
    print(f"Strings with length greater than 5: {fdata}")

def main():
    filter_strs()

if __name__ == "__main__":
    main()
