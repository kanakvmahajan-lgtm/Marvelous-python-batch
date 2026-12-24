
def reverse(no):
    rev = 0
    while no > 0:
        digit = no % 10
        rev = rev * 10 + digit
        no = no // 10
    return rev

def main():
    var = int(input("Enter a number: "))
    ans = reverse(var)
    print("Reverse of the number is:", ans)

if __name__ == "__main__":
    main()
