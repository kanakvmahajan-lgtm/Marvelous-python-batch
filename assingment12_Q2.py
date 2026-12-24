
def factors(no):
    for i in range(1, no+1):
        if no % i == 0:
            print(i, end=" ")

def main():
    var = int(input("Enter a number: "))
    factors(var)

if __name__ == "__main__":
    main()
