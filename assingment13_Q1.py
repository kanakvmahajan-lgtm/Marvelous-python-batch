def area(length, width):
    ans = length * width
    return ans

def main():
    length = float(input("Enter the length: "))
    width = float(input("Enter the width: "))

    ans = area(length, width)
    print("Area of rectangle is:", ans)

if __name__ == "__main__":
    main()