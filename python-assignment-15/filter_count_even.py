
def filterX(task, elements):
    result = []
    for num in elements:
        ret = task(num)
        if(ret):
            result.append(num)
    return result

def main():
    data = [1, 2, 3, 4, 5, 6]
    print(f"Input data: {data}")

    fdata = list(filterX((lambda num : (num % 2 == 0)), data))
    print(f"Count of even numbers: {len(fdata)}") 

if __name__ == "__main__":
    main()
