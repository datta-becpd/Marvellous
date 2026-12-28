
def filterX(task, elements):
    result = []
    for num in elements:
        ret = task(num)
        if(ret):
            result.append(num)
    return result

def main():
    data = [10, 15, 20, 30, 33, 45, 50]
    print(f"Input data: {data}")

    fdata = list(filterX((lambda num : (num % 3 == 0 and num % 5 == 0)), data))
    print(f"Numbers divisible by 3 and 5: {fdata}")

if __name__ == "__main__":
    main()
