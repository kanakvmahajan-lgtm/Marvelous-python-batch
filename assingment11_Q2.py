
def separate(no):
    while no > 0:
        digit = no % 10
        print(digit)
        no = no // 10

def main():
    var = int(input("Enter a number: "))
    separate(var)

if __name__ == "__main__":
    main()
