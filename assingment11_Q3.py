
def separate(no):
    sum = 0
    while no > 0:
        digit = no % 10
        print(digit)
        sum = sum + digit
        no = no // 10
    return sum

def main():
    var = int(input("Enter a number: "))
    ans = separate(var)
    print("Sum of digits is:", ans)

if __name__ == "__main__":
    main()
