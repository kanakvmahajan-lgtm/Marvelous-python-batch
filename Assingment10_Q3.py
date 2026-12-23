def factorial(no):
    fact=1
    for i in range(no,0,-1):
        fact=fact*i
    return fact
def main():
    var=int(input("enetr the number too have a factorial off "))
    ans=factorial(var)
    print("factorail of the nuber is ",ans)
if __name__=="__main__":
    main()