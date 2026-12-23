def chkGreater(no1,no2):
    if(no1>no2):
        return no1
    else:
        return no2
    

def main():
    var1=int(input("enetr the first number:" ))
    var2=int(input("enetr the second number:"))
    ans=chkGreater(var1,var2)
    print("theat greater number is ",ans)


if __name__=="__main__":
    main()