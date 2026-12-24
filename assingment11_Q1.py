def prime(no):
    if no <= 1:
        return "Not Prime"

    for i in range(2, no):
        if no % i == 0:
            return "Not Prime"

    return "Prime"


def main():
    var = int(input("Enter the number: "))
    ans = prime(var)
    print(ans)

if __name__=="__main__":
    main()