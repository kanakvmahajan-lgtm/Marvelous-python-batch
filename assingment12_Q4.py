
def numbers(no):
    for i in range(1, no+1):
        print(i, end=" ")

def main():
    var = int(input("Enter a number: "))
    numbers(var)

if __name__ == "__main__":
    main()
