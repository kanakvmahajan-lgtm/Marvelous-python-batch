def sum(no):
    ans=0
    for i in range(1,no+1):
        
        ans=i+ans
    return ans

def main():
    var=int(input("enetr the natural number "))
    final=sum(var)
    print("the sum of 1st N numbers is ",final)
if __name__=="__main__":
    main()