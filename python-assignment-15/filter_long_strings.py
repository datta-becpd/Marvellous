
def filterX(task, elements):
    result = []
    for text in elements:
        ret = task(text)
        if(ret):
            result.append(text)
    return result

def main():
    data = ["Marvellous", "Pune", "Python", "Mumbai", "Java", "ABC"]
    print(f"Input data: {data}")

    fdata = list(filterX((lambda text : (len(text) > 5)), data))
    print(f"Strings with length greater than 5: {fdata}")   

if __name__ == "__main__":
    main()
