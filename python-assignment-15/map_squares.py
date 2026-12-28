def mapX(task, elements):
    result = []
    for num in elements:
        ret = task(num)
        result.append(ret)
    return result

def main():
    data = [1, 2, 3, 4, 5, 6]
    print(f"Input data: {data}")

    mdata = list(mapX((lambda num : (num * num)), data))
    print(f"Squares of data: {mdata}")
    
if __name__ == "__main__":
    main()
