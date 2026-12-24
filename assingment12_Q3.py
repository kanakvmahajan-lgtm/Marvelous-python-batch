
def calculate(no1, no2):
    add = no1 + no2
    sub = no1 - no2
    mul = no1 * no2

    print("Addition:", add)
    print("Subtraction:", sub)
    print("Multiplication:", mul)

    if no2 != 0:
        print("Division:", no1 / no2)
    else:
        print("Division not possible")


def main():
    var1 = int(input("Enter first number: "))
    var2 = int(input("Enter second number: "))
    calculate(var1, var2)


if __name__ == "__main__":
    main()
