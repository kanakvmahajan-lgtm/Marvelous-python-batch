def mul(no1,no2):
    mul=0
    mul=no1*no2
    return mul
def main():
    value1=int(input("enetr 1 number"))
    value2=int(input("enetr 2 number"))
    ans=mul(value1,value2)
    print("multiplication is ",ans)
if __name__=="__main__":
    main()