def perfect(no):
    sum = 0

    for i in range(1, no):
        if no % i == 0:
            sum = sum + i

    if sum == no:
        return "Perfect Number"
    else:
        return "Not a Perfect Number"


def main():
    var = int(input("Enter a number: "))
    ans = perfect(var)
    print(ans)


if __name__ == "__main__":
    main()