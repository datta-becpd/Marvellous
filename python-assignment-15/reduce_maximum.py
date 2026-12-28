
def reduceX(task, elements):
    ret = elements[0]
    for num in elements:
        ret = task(ret, num)
    return ret

def main():
    data = [1, 2, 3, 4, 5]
    print(f"Input data: {data}")

    rdata = reduceX((lambda a, b : (a if a > b else b)), data)
    print(f"Maximum element: {rdata}")

if __name__ == "__main__":
    main()
