def cube(no):
    ans=no*no*no
    return ans

def main():
    var=int(input("enetrr the number being cubed"))
    final=cube(var)
    print(final,"the cubed ans ")

if __name__=="__main__":
    main()