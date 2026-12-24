
def palindrome(no):
    temp = no
    rev = 0

    while no > 0:
        digit = no % 10
        rev = rev * 10 + digit
        no = no // 10

    if temp == rev:
        return "Palindrome"
    else:
        return "Not Palindrome"


def main():
    var = int(input("Enter a number: "))
    ans = palindrome(var)
    print(ans)


if __name__ == "__main__":
    main()
