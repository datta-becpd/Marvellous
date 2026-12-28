
def reduceX(task, elements):
    ret = 1
    for num in elements:
        ret= task(ret, num)
    return ret

def main():
    data = [1, 2, 3, 4, 5]
    print(f"Input data: {data}")

    rdata = reduceX((lambda a, b : (a * b)), data)
    print(f"Product of all elements: {rdata}")

if __name__ == "__main__":
    main()
