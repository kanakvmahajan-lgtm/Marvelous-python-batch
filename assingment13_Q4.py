def binary(no):
    ans = ""

    while no > 0:
        rem = no % 2
        ans = str(rem) + ans
        no = no // 2

    return ans


def main():
    var = int(input("Enter a number: "))
    ans = binary(var)
    print("Binary equivalent is:", ans)


if __name__ == "__main__":
    main()