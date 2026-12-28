
def reduceX(task, elements):
    ret = 0
    for num in elements:
        ret= task(ret, num)
    return ret

def main():
    data = [1, 2, 3, 4, 5, 6]
    print(f"Input data: {data}")

    rdata = reduceX((lambda a, b : (a + b)), data)
    print(f"Addition of all elements: {rdata}")  

if __name__ == "__main__":
    main()
