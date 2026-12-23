def table(no):
    for i in range(1,11):
        ans=i*no
        print(ans,end=" ")
        
def main():
    val=int(input("enetr the number"))
    table(val)
    

if __name__=="__main__":
    main()