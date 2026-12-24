def area(radius):
    ans = 3.14 * radius * radius
    return ans

def main():
    radius = float(input("Enter the radius: "))

    ans = area(radius)
    print("Area of circle is:", ans)

if __name__ == "__main__":
    main()