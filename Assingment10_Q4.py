def even(no):
    for i in range(2, no+1, 2):
        print(i, end=" ")

def main():
    var = int(input("Enter the number: "))
    even(var)

if __name__ == "__main__":
    main()