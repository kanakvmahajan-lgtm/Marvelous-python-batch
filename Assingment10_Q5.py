def odd(no):
    for i in range(1, no+1, 2):
        print(i, end=" ")

def main():
    var = int(input("Enter the number: "))
    odd(var)

if __name__ == "__main__":
    main()