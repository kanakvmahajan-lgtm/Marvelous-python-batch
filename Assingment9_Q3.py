def square(no):
    ans=no*no
    return ans

def main():
    var=int(input("enetrr the number being squared"))
    final=square(var)
    print("output:",final)

if __name__=="__main__":
    main()